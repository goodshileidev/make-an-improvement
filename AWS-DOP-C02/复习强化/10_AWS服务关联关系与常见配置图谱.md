# AWS DOP-C02 服务关联关系与常见配置图谱（读懂版）

> 这版先给每条链路讲一个“业务故事/要解决的问题”，再看流程图和配置。考试里很多题不是选单个服务，而是选**服务之间怎么连接**；先把链路想明白，再记配置。

## 0. 读图前先记住三句话

1. **账户边界用 Organizations/Control Tower 管**（谁能做什么、账户基线）。
2. **身份边界用 IAM/AssumeRole 管**（谁扮演谁、权限给到哪个角色）。
3. **资源边界用资源策略/KMS/网络控制**（S3/KMS/Lambda/VPC/ECR 各自的门禁）。

---

## 1. Organizations + Control Tower：多账户怎么“开局”

**业务故事**：公司要开几十个 AWS 账户，不可能每个账户手工开 CloudTrail、建 Config、配 IAM Identity Center、建 S3 日志桶。需要一套标准 landing zone，并保证以后新建的账户自动继承基线。

```mermaid
flowchart TD
    Root[Organizations Root<br/>管理账户 Management Account]
    Root --> Sec[Audit / Security Account<br/>GuardDuty/Security Hub 委派管理员]
    Root --> Log[Log Archive Account<br/>S3 日志桶 + KMS]
    Root --> Shared[Service / Shared Services Account<br/>CI/CD 制品 共享网络]
    Root --> Workload[Workload OU]
    Workload --> App[Application Accounts<br/>dev/test/prod]
    Root --> CT[Control Tower Landing Zone]
    CT --> Baseline[基线: CloudTrail/Config/Identity Center/S3/KMS/角色]
    CT --> Controls[Controls 旧称 guardrails]
    Controls --> SCP[预防型 = SCP 拒绝 API]
    Controls --> Config[检测型 = Config 规则]
    Controls --> Hooks[主动型 = CloudFormation Hooks]
    CT --> AF[Account Factory<br/>Service Catalog + CloudFormation]
    Shared -. sts:AssumeRole 部署 .-> App
    Log -. 集中日志 .-> CT
```

**为什么这样设计**：
- **Control Tower 不是替代四件套**：预防型 controls 底层是 SCP，检测型底层是 Config 规则，主动型底层是 CFN Hooks；它负责把它们和 Organizations、CloudTrail、S3、KMS、IAM Identity Center 一起编排成 landing zone。
- **Account Factory** 用 Service Catalog/CloudFormation 创建标准账户，自动放入 OU 并套 controls；CfCT 用 CloudFormation + Service Catalog 做 OU 自定义基线（Q163）；AFT 用 Terraform 管账户工厂（Q19 用 `aft_feature_enterprise_support` feature flag，不是 Control Tower parameter）。
- **它不做 SSM 的节点运维**：给 EC2/on-prem 打补丁仍是 Systems Manager 的事；Config remediation 可以调 SSM Automation。

**常见配置**：
- landing zone 在某个 home region 启动；建立 Log Archive / Audit 账户与 OU 结构；
- 按 OU 启用 controls：预防型 SCP、检测型 Config rule、主动型 CFN Hook；
- 新账户走 Account Factory；自定义基线走 CfCT/AFT；
- 防止 Config recorder 被停用/修改：SCP 保护基线资源（Q52/Q66）；
- 需求只是“现有+新账户统一 IAM 模板”时，用 CloudFormation StackSets service-managed + auto deployment 更直接（Q382/Q63）。

**官方文档**：[Organizations 管理账户](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)、[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)

---

## 2. 管理账户 / 服务账户 / 应用账户与 AssumeRole

**业务故事**：流水线在共享服务账户，代码要部署到应用账户；员工不希望在每个账户都有 IAM 用户。

```mermaid
flowchart LR
    User[员工] -->|Identity Center Permission Set| SSORole[各账户 SSO Role]
    subgraph Shared[Service Account]
      Pipeline[CodePipeline Role]
      Build[CodeBuild Role]
      Artifact[(S3 Artifact Bucket + KMS CMK)]
    end
    subgraph App[Application Account]
      DeployRole[AppDeployRole<br/>trust Pipeline Role]
      Workload[EC2/ECS/EKS/Lambda]
    end
    subgraph Mgmt[Management Account]
      Org[Organizations / SCP root]
      CT[Control Tower]
    end
    Pipeline -->|sts:AssumeRole + RoleArn| DeployRole
    DeployRole --> Workload
    Artifact -->|bucket policy + KMS key policy| DeployRole
    Org -->|OrganizationAccountAccessRole| DeployRole
```

**为什么这样设计**：AWS 账户是强隔离边界，但跨账户又需要临时凭证，不能复制长期 access key。所以用 **角色信任 + AssumeRole**：目标账户角色 trust 调用方角色；调用方身份策略允许 `sts:AssumeRole`；代入后由目标角色权限决定能做什么。

**常见配置**：
- 应用账户部署角色 trust policy principal = 服务账户流水线角色 ARN；调用方 identity policy 允许 `sts:AssumeRole`；
- 跨账户 CodePipeline 还要：制品桶 policy 允许目标角色 `s3:GetObject`、customer managed KMS key policy 允许 `kms:Decrypt`（Q121）；AWS managed `aws/s3` key 的 key policy 不能改，不能跨账户共享；
- 反例：artifact 不能从非 pipeline 账户 B 直接给非 pipeline 账户 C，必须经 A 中转重新发布（Q464）；
- CloudFormation service role + 调用者 `iam:PassRole`（Q61）；管理账户建角色让新账户 Lambda AssumeRole 创建 Organizations 账户（Q247）；
- 跨账户 EKS：应用账户角色信任集中 DevOps 账户角色，并在应用账户配置 EKS access entry/aws-auth（Q125）；
- 第三方访问：角色 + ExternalId 防 confused deputy。

更多细节见 `09_管理账户_服务账户_应用账户与AssumeRole.md`。

---

## 3. 安全检测、合规与自动响应

**业务故事**：安全团队要同时回答四个问题：①有没有人调用敏感 API？②资源配置是否合规？③有没有漏洞/敏感数据/威胁？④发现后能不能自动处理？

```mermaid
flowchart TD
    API[API 调用 / 资源变更] --> CT[CloudTrail 审计]
    API --> Config[AWS Config 配置记录]
    API --> Logs[VPC Flow/DNS/EKS/S3 日志]
    CT --> GD[GuardDuty 威胁检测]
    Logs --> GD
    Config --> Rules[Config Rules/Conformance Packs]
    Rules -->|不合规| EB[EventBridge]
    Rules -->|remediation| SSM[SSM Automation]
    GD --> EB
    Inspector[Inspector 漏洞扫描] --> EB
    Macie[Macie S3 敏感数据] --> EB
    Trusted[Trusted Advisor 配额/最佳实践] --> EB
    EB --> SH[Security Hub 聚合/评分]
    EB --> Lambda[Lambda/Step Functions/SNS/SSM]
    Firewall[Firewall Manager] --> WAF[组织级 WAF/SG/NACL]
```

**为什么这样设计**：不同安全服务看的数据面不同：
- **CloudTrail** = API 调用审计（谁做了什么）；
- **AWS Config** = 资源配置状态/合规历史（事后检测，不阻止创建）；
- **GuardDuty** = 威胁检测（异常行为、挖矿、恶意 IP）；
- **Inspector** = 软件/镜像/函数漏洞；
- **Macie** = S3 敏感内容发现；
- **Trusted Advisor** = 账户最佳实践/服务配额体检；
- **Security Hub** = 聚合 findings 和标准评分（不是检测源）；
- **Firewall Manager** = 组织级下发 WAF/SG/NACL 策略。

**常见配置**：
- Config：所有区域开 recorder → organization rule/conformance pack → remediation 调 SSM Automation；自定义规则 Lambda 要允许 `config.amazonaws.com` invoke；
- CloudTrail：管理账户创建 organization trail → S3/CloudWatch Logs；S3 对象访问要显式启用 data events（额外计费）；root 登录告警用 Logs metric filter + alarm + SNS；
- GuardDuty：启用 finding → EventBridge 规则 → Lambda 自动终止/隔离（Q480）；
- Security Hub/GuardDuty/Config 常把安全账户注册为 **delegated administrator**；
- Macie 成本优化：排除 CloudTrail 日志桶、缩小扫描范围/标签过滤（Q169）。

**官方文档**：[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[Config remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)

---

## 4. Systems Manager 节点运维链路

**业务故事**：机器可能在私网、本地机房或边缘，不能开放入站端口；还需要统一打补丁、跑脚本、维持状态、查当前安装清单。

```mermaid
flowchart LR
    Node[EC2 / On-prem / IoT Greengrass<br/>SSM Agent 主动出站]
    Node --> Run[Run Command 一次性执行]
    Node --> State[State Manager 持续 Association]
    Node --> Patch[Patch Manager<br/>Baseline + Maintenance Window]
    Node --> Auto[Automation Runbook]
    Node --> Inv[Inventory 当前清单]
    Patch --> ConfigC[CloudWatch/Config 合规]
    Inv --> ConfigH[AWS Config 记录历史/7年]
    ConfigH -->|remediation| Auto
    Secrets[Secrets Manager 轮换] -->|Parameter Store 保留路径| Param[Parameter Store]
```

**为什么这样设计**：SSM Agent 主动出站拉取任务，避免给每台机器开入站端口；身份用 EC2 instance profile 或 Hybrid Activation + IAM service role，不用长期 access key。补丁会中断业务，所以 **Patch Baseline（打什么）** 与 **Maintenance Window（何时打）** 分开；一个自定义 baseline 可以同时含默认 OS 仓库 + 自定义仓库，运行时用 `BaselineOverride` 指定（Q333）。

**常见配置**：
- EC2：instance profile 附 `AmazonSSMManagedInstanceCore`；私网需能访问 SSM endpoint（VPC interface endpoint/代理）；
- on-prem：Hybrid Activation 注册 + IAM service role；IoT Greengrass 用 token exchange role 部署 SSM Agent（Q47、Q118）；
- 补丁：Patch Group 标签 + Maintenance Window + `AWS-RunPatchBaseline`（Scan/Install）；
- **Inventory vs AWS Config**：Inventory 是当前安装应用/网络/Windows 更新清单；AWS Config 记录 `AWS::SSM::ManagedInstanceInventory` 的配置历史和 7 年留存/合规（Q470）；
- Parameter Store 存配置参数；自动轮换密钥放 Secrets Manager，应用用 `/aws/reference/secretsmanager/...` 读取（Q433）。

**官方文档**：[Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)

---

## 5. CI/CD、制品与镜像构建

**业务故事**：源码提交后自动测试、构建、打包，部署到多个账户；镜像、软件包、流水线中间产物需要不同存储；标准基础镜像要定期重建。

```mermaid
flowchart LR
    Git[CodeCommit/Git<br/>main/testing/feature PR] --> CP[CodePipeline 编排<br/>PARALLEL/QUEUED/SUPERSEDED]
    CP --> CB[CodeBuild 构建/测试]
    CB --> S3[(S3 流水线通用制品)]
    CB --> CA[CodeArtifact 包仓库<br/>domain/repo/upstream]
    CB --> ECR[ECR 镜像仓库<br/>scan/pull-through]
    S3 --> CD[CodeDeploy<br/>AppSpec/标签组/回滚]
    S3 --> CFN[CloudFormation<br/>ChangeSet/StackSets]
    ECR --> ECS[ECS/EKS/Lambda 容器]
    CD --> EC2[EC2/ASG/ECS]
    IB[EC2 Image Builder<br/>image recipe→AMI<br/>container recipe→ECR] --> ECR
    IB --> AMI[Golden AMI] --> EC2
    KMS[KMS CMK key policy] -.-> S3
    KMS -.-> ECR
    KMS -.-> CA
```

**为什么拆这么多服务**：
- **CodePipeline** 只编排阶段（不执行脚本）；同阶段相同 `runOrder` 并行；
- **CodeBuild** 构建/测试/按 Dockerfile 构建镜像；
- **CodeDeploy** 执行部署、生命周期钩子、蓝绿/滚动/流量切换与回滚（标签组内 OR、组间 AND）；
- **CodeArtifact** 管软件依赖包（npm/PyPI/Maven），**ECR** 管容器镜像，**S3 artifact bucket** 存流水线通用文件（源码 zip、构建输出、测试报告、CFN 模板、`imagedefinitions.json`）；
- **EC2 Image Builder** 有两种产物：**image recipe → AMI**（Golden AMI）、**container recipe → Docker 镜像/ECR**（标准容器基础镜像）；用 pipeline 定时构建、测试、分发；它不是应用部署服务（Q250 是 container recipe 发到 3 个 ECR）。

**常见配置**：
- 执行模式：PR 验证用 PARALLEL；主分支发布用 QUEUED（等前一次完成）；SUPERSEDED 会取消旧执行；
- CodeBuild 推 ECR 前 `aws ecr get-login-password`；构建产物加密用 `CODEBUILD_KMS_KEY_ID` + CodeBuild service role 的 KMS 权限；
- 跨账户：目标账户角色 trust 流水线、制品桶 policy、customer managed KMS key policy（Q121）；artifact 不能直接从 B 到 C，要经 A 重新发布（Q464）；
- CodeArtifact：domain 在共享账户；repository policy 控制跨账户；package origin controls：`PUBLISH`/`EXTERNAL_UPSTREAM`/`INTERNAL_UPSTREAM` ALLOW/BLOCK（Q468）；
- ECR：pull-through cache 用于私网/上游故障；enhanced scanning 由 Inspector 驱动（Q312/Q322/Q376）；
- Image Builder：组件/配方/基础设施配置/分发设置/定时 pipeline；分发到多 Region ECR 或共享 AMI。

**官方文档**：[CodePipeline cross-account](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)、[Execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)、[CodeDeploy hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)、[ECR pull-through](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)、[Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html)

---

## 6. S3 容灾与数据保护

**业务故事**：一个 S3 桶要在另一个区域保留副本，15 分钟内复制完，能在一分钟内切换；已有对象也要复制，且不能因为误删/未加密泄露数据。

```mermaid
flowchart LR
    App[应用] --> MRAP[S3 Multi-Region Access Point]
    MRAP --> B1[S3 Bucket Primary]
    MRAP --> B2[S3 Bucket DR]
    B1 <-->|CRR + RTC 15 min| B2
    B1 -->|存量对象: Batch Operations| B2
    B1 -->|失败重试: Batch Replication| B2
    B1 --> OL[S3 Object Lambda 读取时脱敏]
    FG[Storage Gateway File Gateway<br/>需要 RefreshCache] --> B1
    Backup[AWS Backup 跨账户/区域恢复点] --> B1
    B1 --> KMS[KMS CMK 密钥策略]
    B1 --> Audit[CloudTrail data events + S3 access logs]
```

**为什么这样设计**：跨区域复制是**异步**的；要跟踪版本、删除标记、KMS 授权和跨账户所有权，所以需要版本控制。新加复制规则默认只作用于之后写入的对象，避免意外复制海量历史；存量用 Batch Operations。普通复制没有 15 分钟 SLA，所以用 **RTC**；要有全局端点和主备切换，用 **MRAP + SubmitMultiRegionAccessPointRoutes**。

**常见配置**：
- CRR：两桶开启版本控制；复制 IAM role；目标 KMS key 授权；删除标记复制可选；
- RTC：复制规则启用 `ReplicationTime` + `Metrics`（15 分钟 SLA）；
- MRAP：active/passive 故障切换；双向复制避免切回丢数据；
- 存量/失败重试：S3 Batch Operations（按 manifest 批量复制/调用 Lambda/改标签等）；S3 没有 replication failed 事件通知；
- **File Gateway** 有缓存，第三方直接写 S3 后要调用 `RefreshCache`（Q35）；
- **S3 Object Lambda**：读取时 Lambda 转换/脱敏，避免复制多份数据（Q205）；
- S3 数据保护：阻止公共访问、禁用 ACL、`authenticated-read` 仍过宽（Q74）；创建桶时强制加密用 IAM/SCP Deny 条件（Q76）；SSE-KMS 跨账户要 customer managed key policy；
- AWS Backup：跨账户需要目标 vault policy + 源 KMS key policy（Q271）；Vault Lock 防删除。

**官方文档**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)

---

## 7. 监控、日志与事件

**业务故事**：应用在 ECS/EC2 上跑，既要收集日志/指标/追踪，也要在异常时告警和自动处理。

```mermaid
flowchart TD
    App[应用/服务] --> Logs[CloudWatch Logs]
    App --> Metrics[CloudWatch Metrics]
    App --> Trace[X-Ray/OpenTelemetry]
    Logs --> MF[Logs Metric Filter 日志→指标]
    MF --> Metrics
    Logs --> Sub[Subscription Filter 日志→下游]
    Sub --> FH[Firehose → S3/OpenSearch]
    Metrics --> Alarm[Alarm/Anomaly Detection]
    Metrics --> MS[Metric Stream → Firehose → S3/第三方]
    Alarm --> SNS[SNS]
    Alarm --> EB[EventBridge]
    EB --> Lambda[Lambda/Step Functions/SSM]
    CT[CloudTrail] --> Logs
    CT --> S3Log[S3 → Athena]
    Syn[Synthetics Canary] --> Alarm
    Health[AWS Health] --> EB
    GD[GuardDuty Findings] --> EB
```

**为什么这样设计**：
- **日志 → 指标**用 metric filter；**日志 → 下游**用 subscription filter；**指标 → 外部**用 metric streams；三者对象不同；
- EC2 默认指标没有内存/磁盘 → CloudWatch agent；NetworkIn/Out 是默认指标，basic 5 分钟 / detailed 1 分钟；
- 合成监控用 Synthetics Canary 模拟用户旅程，适合部署后切流量前验证（Q416）；
- 异常检测用历史基线适应流量变化（Q349）；VPC Flow Logs 托管 ML 用 Lookout for Metrics（Q146）；
- CloudTrail 记 API 调用，Config 记资源配置，两者互补；S3 秒级操作日志可用 server access logs/CloudTrail data events + Athena；
- EventBridge DLQ 用 SQS **standard**（不支持 FIFO）；Step Functions 编排长流程/并行/重试（Standard 1 年，Express 5 分钟）；Lambda 最大 15 分钟，长批处理用 Glue Python Shell（Q471）。

**常见配置**：
- ECS 日志 `awslogs` → CloudWatch Logs；subscription filter → Firehose → S3；ALB access logs 直接写 S3；
- 指标流：CloudWatch metric stream → Firehose → Lambda transform → S3；
- WAF/安全日志：Logs metric filter + anomaly detection；CloudTrail org trail → Logs metric filter/alarm；
- EventBridge 规则目标失败 → DLQ；需要查看事件把 Logs log group 设为 target；
- Kinesis 延迟：enhanced fan-out + ParallelizationFactor + 增加 shard（Q217）；Lambda 消费 SQS/Kinesis 用 `ReportBatchItemFailures` 只重试失败项（Q168）。

**官方文档**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)、[Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)

---

## 8. 网络、私有访问与 PrivateLink

**业务故事**：实例在私网、不能上网，但要拉 S3/ECR 镜像；多个账户的 VPC 用了同一个 CIDR，又想微服务互相私网访问。

```mermaid
flowchart LR
    subgraph VPC1[VPC A]
      EC2[EC2 私有子网] --> SG[安全组有状态]
      SG --> RT[路由表]
      RT --> GWEP[S3 Gateway Endpoint]
      RT --> IFEP[Interface Endpoint<br/>ECR/SSM/KMS/Secrets]
    end
    GWEP --> S3[(S3)]
    IFEP --> Svc[AWS 服务/PrivateLink]
    subgraph VPC2[VPC B 重叠 CIDR]
      App[微服务] --> EP[PrivateLink Endpoint]
    end
    NLB[NLB + Endpoint Service] --> EP
```

**为什么这样设计**：
- **安全组**是实例/ENI 级、有状态、只 Allow；**NACL** 是子网级、无状态、支持 Allow/Deny、按序匹配，返回流量需放行临时端口；
- 无公网访问 S3 用 **gateway VPC endpoint**（路由表 prefix list）+ instance profile；不需要 NAT/IGW（Q15）；
- VPC 无公网访问 ECR 用 **interface endpoint**（API/DKR）+ **S3 gateway endpoint**（镜像层），上游/公有镜像用 **pull-through cache**（Q322/Q376）；
- 多账户 CIDR 重叠时 VPC peering/TGW 路由会冲突 → **PrivateLink**（NLB + endpoint service + endpoint，使用 endpoint DNS）避免重叠（Q86）；
- Route 53/ALB 跨区故障切换、Aurora Global Database DR 是另一层（DNS/数据库复制）。

**官方文档**：[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 gateway endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)

---

## 9. 常见配置目标 → 服务组合速查

| 目标 | 服务组合 | 关键配置 |
|---|---|---|
| 多账户快速 landing zone | Organizations + **Control Tower** + Identity Center + CloudTrail + Config + S3/KMS + SCP | home region；Log archive/Audit 账户；OU controls |
| 组织级禁止某 API/Region/非加密上传 | **SCP** | 挂 root/OU/account；每层 Allow；显式 Deny；管理账户不受限 |
| 持续检测配置合规并自动修复 | **AWS Config** + conformance pack + **SSM Automation** | 所有区域 recorder；remediation role；自定义规则 Lambda resource policy |
| 现有+未来账户统一部署模板 | **CloudFormation StackSets** service-managed + auto deployment | Organizations trusted access；target OUs |
| CFN 部署前拦截不合规模板 | **CloudFormation Hooks/Guard** | Guard rule；FailureMode FAIL；仅 CFN 路径 |
| EC2/on-prem 打补丁/执行命令 | **SSM** Patch Manager/Run Command/State Manager/Automation/Inventory | Agent 出站；instance profile/Hybrid Activation；Maintenance Window；BaselineOverride |
| 跨账户 CI/CD 部署 | CodePipeline/CodeBuild + 目标角色 + 制品桶 + CMK | trust policy + sts:AssumeRole + bucket policy + key policy + RoleArn |
| 标准 AMI/容器基础镜像周期发布 | **EC2 Image Builder** | image/container recipe + components + distribution settings + schedule |
| S3 跨区容灾/15min/切换 | CRR + **RTC** + **MRAP** + Batch Operations | 版本控制、复制 role、双向复制、SubmitMultiRegionAccessPointRoutes |
| 发现 EC2 挖矿自动终止 | **GuardDuty** + EventBridge + Lambda | finding pattern；Lambda 解析 instanceId |
| 审计谁调用 API | **CloudTrail** org trail | 管理账户创建；S3/CloudWatch Logs；按需 data events |
| 重叠 CIDR 多账户私网通信 | **PrivateLink** | NLB + endpoint service + endpoint；endpoint DNS |
| 自动轮换密钥 | **Secrets Manager** + Parameter Store 引用 | rotation Lambda 模板/托管轮换；`/aws/reference/secretsmanager/...` |
| Pod 访问 AWS 服务 | **EKS Pod Identity** 或 **IRSA** | Pod Identity Agent + EKS Auth API；或 OIDC + `:sub` |
| Lambda 连接耗尽 / SQS 重复 | **RDS Proxy** / **ReportBatchItemFailures** | Proxy reader endpoint；FunctionResponseTypes |

---

## 10. 关系型选择题的 12 个常见陷阱

1. **trust policy 写反账户**：trust 在被代入角色账户（Q29/Q125）。
2. **以为 SCP 能授权**：SCP 只设上限，要 IAM/资源策略允许。
3. **以为 SCP 限制管理账户**：管理账户不受 SCP 限制。
4. **忽略调用方 `sts:AssumeRole` 权限**。
5. **忽略资源策略/KMS key policy**：跨账户 S3/KMS/Lambda/Config 要资源侧授权（Q121/Q228/Q239/Q302）。
6. **用 aws/s3 托管 KMS key 做跨账户**：key policy 不能改，要用 CMK。
7. **把 CFN service role 与 PassRole 分开看**：service role 给资源权限，调用方要 `iam:PassRole`。
8. **以为 Control Tower 替代 SCP/Config/SSM**：它是编排器。
9. **把 Config 当预防控制**：Config 只能检测，阻止创建用 SCP/IAM/Hooks。
10. **把 Security Hub 当检测源**：GuardDuty 检测威胁、Inspector 扫漏洞、Macie 找敏感数据，Security Hub 聚合。
11. **把 CodePipeline/CodeBuild/CodeDeploy/CodeArtifact/ECR/Image Builder 混用**。
12. **把 container image 和 AMI 搞混**：Image Builder 的 image recipe→AMI，container recipe→Docker/ECR（Q250）。

---

*配套：`09_管理账户_服务账户_应用账户与AssumeRole.md`、`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`07_AWS设计背景与文档索引.md`、`13_DOP概念答疑速查.md`。*
