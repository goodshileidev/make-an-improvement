# AWS DOP-C02 服务关联关系与常见配置图谱

> 目的：把容易孤立记忆的服务放回它们真实协作的链路里——**谁调用谁、谁信任谁、数据/事件往哪里流、常见配置长什么样**。过一遍流程图，再做 `06_错题选项逐项解析` 和 `08_六天冲刺计划`，能显著减少“知道每个服务却选错组合”的问题。
>
> 本文覆盖 8 条主链路 + 常见配置清单 + 考试关系陷阱；所有 AWS 官方文档链接 2026-12-28 已验证可访问。

---

## 1. 组织治理与 Control Tower 全景

### 流程图

```mermaid
flowchart TD
    Root[Organizations Root<br/>管理账户 Management Account]
    Root -->|OU: Security| Sec[Audit / Security Account<br/>GuardDuty Security Hub Config 委派管理员]
    Root -->|OU: Core| Log[Log Archive Account<br/>S3 日志桶 + KMS]
    Root -->|OU: Core| Shared[Service / Shared Services Account<br/>CI/CD Artifact CodeArtifact ECR]
    Root -->|OU: Workload| AppA[Application Account A<br/>dev/test]
    Root -->|OU: Workload| AppB[Application Account B<br/>prod]
    Root --> CT[Control Tower<br/>Landing zone]
    CT --> CT1[Landing zone baseline<br/>CloudTrail org trail / Config / IAM Identity Center / KMS]
    CT --> CT2[Controls 旧称 guardrails]
    CT2 --> P[Preventive 预防型<br/>SCP 拒绝 API]
    CT2 --> D[Detective 检测型<br/>Config 规则]
    CT2 --> PR[Proactive 主动型<br/>CloudFormation Hooks/Guard]
    CT --> AF[Account Factory<br/>Service Catalog + CloudFormation]
    CT --> CfCT[CfCT / AFT<br/>自定义基线 / Terraform 账户工厂]
    Shared -. sts:AssumeRole 部署 .-> AppA
    Shared -. sts:AssumeRole 部署 .-> AppB
    Sec -. 聚合 findings .-> CT2
    Log -. 集中日志 .-> CT1
```

### 关系与职责

| 服务/组件 | 与其它服务的关系 | 解决什么问题 |
|---|---|---|
| **Organizations** | 管理账户、OU、成员账户、SCP 组织树；是 Control Tower/StackSets/Service Catalog 的组织基础 | 多账户统一管理、账单、权限护栏 |
| **SCP** | 挂 root/OU/account；Control Tower 预防型 control 的底层；与 IAM policy 求交集 | 限制成员账户 IAM 主体最高权限，不可被账户内管理员绕过 |
| **Control Tower** | 基于 Organizations；编排 CloudTrail、Config、IAM Identity Center、S3/KMS、Service Catalog、SCP、CFN Hooks；管理 landing zone 与 Account Factory | 快速建立安全合规多账户 landing zone + 标准化账户开通 + 持续护栏与漂移检测 |
| **AWS Config** | 检测型 control 底层；记录配置历史、规则评估、合规包/聚合器；remediation 调 SSM Automation；finding 可发 EventBridge/Security Hub | 资源配置合规检测与历史 |
| **CloudFormation StackSets** | 跨账户/区域部署同一模板；service-managed 依赖 Organizations trusted access；可用于替代/补充 Control Tower 自定义基线 | 给现有+未来账户统一部署模板 |
| **IAM Identity Center** | landing zone 启用；permission sets 分配到 OU/账户；生成各账户 IAM role；可委派管理员到独立账户 | 中央 workforce 单点登录与跨账户授权，避免每账户 IAM 用户 |
| **CloudTrail** | 组织跟踪投递到 Log archive account 的 S3/CloudWatch Logs；是 GuardDuty 的重要事件源之一 | API 调用审计与取证 |
| **Security Hub / GuardDuty** | 通常把 Security account 注册为委派管理员；Security Hub 聚合 GuardDuty/Inspector/Macie/Config findings | 威胁检测与集中安全姿态 |

### 常见配置

1. **SCP：禁止非指定区域（示例）**
   ```json
   {
     "Version": "2012-10-17",
     "Statement": [{
       "Sid": "DenyOutsideUS",
       "Effect": "Deny",
       "Action": "*",
       "Resource": "*",
       "Condition": {
         "StringNotEquals": { "aws:RequestedRegion": ["us-east-1", "us-west-2"] },
         "Bool": { "aws:PrincipalIsAWSService": "false" }
       }
     }]
   }
   ```
   - 挂到 root/OU；不需要在账户内逐 IAM 用户配置；
   - 需要告警时配 CloudTrail 全区域 + CloudWatch Logs metric filter/alarm。

2. **SCP：强制 S3 PutObject 使用 KMS 加密（示例）**
   ```json
   {
     "Version": "2012-10-17",
     "Statement": [{
       "Sid": "DenyUnencryptedS3PutObject",
       "Effect": "Deny",
       "Action": "s3:PutObject",
       "Resource": "arn:aws:s3:::example-bucket/*",
       "Condition": {
         "StringNotEquals": { "s3:x-amz-server-side-encryption": "aws:kms" }
       }
     }]
   }
   ```
   - 注意动作是 `s3:PutObject`，不是 `s3:CreateBucket`（Q356）。

3. **SCP：保护基线角色/资源（示例思路）**
   - Deny `iam:UpdateRole/DeleteRole` 等，Resource 指向基线角色 ARN；
   - Condition `ArnNotEquals` 让可信管理员/管理账户角色例外（Q26、Q391）。

4. **Control Tower landing zone**
   - 在 home region 启用；
   - 建立 Log archive、Audit 账户与 OU；
   - 启用基线：CloudTrail org trail、Config recorder、IAM Identity Center、S3 log bucket、KMS；
   - 按 OU 启用 controls：预防型（SCP）、检测型（Config rule）、主动型（CFN Hook）；
   - 新账户通过 **Account Factory** 创建，自动放入指定 OU 并应用 controls/network；
   - 自定义 OU 基线用 **CfCT**（Service Catalog product + CFN template + `AWSControlTowerBlueprintAccess` role，Q163）或 **AFT**（Terraform，Q19 配置 `aft_feature_enterprise_support`）；
   - 出现 Control Tower drift：修复/重新注册 OU 或账户基线，不要手工改 Control Tower 托管资源。

**官方文档**：[Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)、[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)、[SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)

---

## 2. 身份、账户与 AssumeRole 关系

### 流程图

```mermaid
flowchart LR
    subgraph Mgmt[Management Account]
      Org[Organizations / SCP root / Billing]
      CT[Control Tower Landing Zone]
      IC[IAM Identity Center]
    end
    subgraph Shared[Service / Shared Services Account]
      Pipeline[CodePipeline Service Role]
      Build[CodeBuild Service Role]
      Artifact[(S3 Artifact Bucket)]
      KMS[KMS CMK]
      CFNRole[CloudFormation Service Role]
    end
    subgraph App[Application Account]
      DeployRole[AppDeployRole<br/>Trust: Pipeline Role]
      Workload[EC2 / ECS / EKS / Lambda / S3]
      EKS[EKS Access Entry / aws-auth]
    end
    User[员工 / SSO 用户] -->|Identity Center Permission Set| Role[各账户 AWSReservedSSO Role]
    IC --> Role
    Pipeline -->|sts:AssumeRole + RoleArn| DeployRole
    Build -->|sts:AssumeRole| DeployRole
    DeployRole --> Workload
    DeployRole --> EKS
    Artifact -->|s3:GetObject| DeployRole
    KMS -->|kms:Decrypt| DeployRole
    Pipeline --> CFNRole
    Org -->|OrganizationAccountAccessRole| DeployRole
```

### 关系与常见配置

- **Trust policy 在目标角色账户**：应用账户 `AppDeployRole` 的 trust policy principal 写服务账户的 CodePipeline/CodeBuild/Lambda role ARN；可加 `aws:PrincipalOrgID`、ExternalId。
- **调用方 identity policy**：服务账户流水线/构建角色需 `sts:AssumeRole` Resource 指向目标 role ARN。
- **目标角色 identity policy**：定义 assume 后能做什么（最小权限，如 CloudFormation/ECS/EKS/S3 读）。
- **跨账户流水线四件套**：
  1. 应用账户部署角色 trust policy 信任流水线角色；
  2. 目标角色权限授予部署动作；
  3. 制品桶 policy 允许目标角色 `s3:GetObject`；
  4. KMS key policy 允许目标角色 `kms:Decrypt`（用 customer managed key，不用不可改策略的 aws/s3 托管 key，Q121）。
- **跨账户 Lambda/EKS/CFN**：
  - Q125：应用账户部署角色信任集中 DevOps 账户；把该角色映射到 EKS 权限（access entry/aws-auth）；
  - Q61：CloudFormation service role + `iam:PassRole`；
  - Q247：管理账户创建角色允许新账户 Lambda role assume 来调用 Organizations `CreateAccount`；
  - Q29：workload 账户角色信任 operations 账户；operations 账户用户组有 `sts:AssumeRole` 权限。
- **Kubernetes ServiceAccount**：IRSA 用 OIDC trust（`:sub` 条件）；Pod Identity 用 EKS Auth + Agent add-on；不是 AWS account。
- **排查顺序**：CloudTrail 看是谁在 AssumeRole / 调用被拒 → 查 trust policy → 查调用方 identity policy（`sts:AssumeRole`）→ 查目标角色 permission policy → 查资源策略（S3 bucket policy/KMS key policy/ECR repo policy/Lambda resource policy）→ 查 SCP/权限边界。

**官方文档**：[IAM cross-account roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)、[PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)、[CodePipeline cross-account](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)、[CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)、[EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)

---

## 3. 安全检测、合规与自动响应链路

### 流程图

```mermaid
flowchart TD
    API[API 调用 / 资源变更 / 日志流量] --> CTrail[CloudTrail<br/>API 审计]
    API --> VPC[VPC Flow Logs / DNS 日志 / EKS audit]
    API --> Config[AWS Config<br/>配置项 + 配置历史]
    API --> S3[S3 对象]
    CTrail --> GD[GuardDuty 威胁检测]
    VPC --> GD
    S3 --> Macie[Macie 敏感数据发现]
    Config --> Rules[Config Rules / Organization Rules / Conformance Packs]
    Rules -->|不合规| EB[EventBridge]
    Rules -->|remediation| SSM[SSM Automation runbook]
    GD -->|findings| EB
    Macie -->|findings| EB
    Inspector[Inspector 漏洞扫描<br/>EC2/ECR/Lambda] --> EB
    Trusted[Trusted Advisor 账户体检/配额] --> EB
    EB --> Lambda[Lambda / Step Functions / SNS / SQS]
    EB --> SH[Security Hub 聚合评分]
    GD --> SH
    Inspector --> SH
    Macie --> SH
    Rules --> SH
    FW[Firewall Manager] -->|组织级 WAF/SG/NACL 策略| WAF[AWS WAF / Shield / VPC SG]
    EB --> Auto[自动修复/工单/通知/终止实例]
```

### 关系与常见配置

- **CloudTrail**：组织跟踪（管理账户创建）→ S3 日志归档 + CloudWatch Logs；管理事件默认，S3 对象/Lambda 调用等数据事件需显式开启且额外计费；长期查询用 Athena 或 CloudTrail Lake。
- **Config**：在所有目标区域启用 recorder；organization rule/conformance pack 统一下发；聚合器集中查看；remediation 关联 SSM Automation（可自动/手动/重试）；自定义 Lambda 规则要授权 Config invoke（Lambda resource policy）。
- **EventBridge 事件驱动**：Config compliance change、GuardDuty finding、Security Hub findings、Trusted Advisor check refresh status、AWS Health event 都可通过 EventBridge 规则路由到 Lambda/SNS/Step Functions/SSM Automation。
- **Security Hub**：聚合 GuardDuty/Inspector/Macie/Config 等 findings，按安全标准评分；**不是检测源**。
- **Firewall Manager**：组织级下发 WAF Web ACL、Shield Advanced、安全组、NACL、DNS Firewall 策略；可自动关联新创建资源（Q8）。
- **Macie 成本**：排除 CloudTrail 日志桶、按标签/前缀/时间范围缩小 discovery job（Q169）。
- **GuardDuty 自动响应**：finding → EventBridge → Lambda 终止 EC2/隔离资源（Q480）。
- **Trusted Advisor**：服务配额/最佳实践检查；定时 Lambda `RefreshTrustedAdvisorCheck`，EventBridge 匹配 Trusted Advisor 事件 → Lambda 通知第三方（Q182）。

**官方文档**：[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[Config remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)

---

## 4. Systems Manager 节点运维关系

### 流程图

```mermaid
flowchart LR
    Node[EC2 / On-prem / IoT Greengrass<br/>SSM Agent 出站 HTTPS]
    Node --> Run[Run Command 一次性脚本]
    Node --> State[State Manager Association<br/>持续期望状态]
    Node --> Patch[Patch Manager<br/>Baseline + Maintenance Window]
    Node --> Auto[Automation Runbook<br/>多步骤/审批/调用 AWS API]
    Node --> Inv[Inventory<br/>软件/网络/补丁清单]
    Node --> Param[Parameter Store<br/>配置参数/SecureString]
    Patch --> CW[CloudWatch / Config 合规]
    Inv --> Config[AWS Config 配置历史]
    Config -->|remediation| Auto
    Secrets[Secrets Manager<br/>自动轮换 Lambda] -->|Parameter Store 保留路径| Param
    EB[EventBridge] --> Auto
    EB --> Run
```

### 常见配置

- **EC2 接入**：IAM instance profile 附 `AmazonSSMManagedInstanceCore`；SSM Agent 能出站连 SSM endpoint（无公网时用 VPC interface endpoint 或代理/NAT）。
- **On-prem 接入**：Hybrid Activation（Activation Code + ID）安装 SSM Agent，配置 IAM service role；不要给机器建长期 access key。
- **补丁**：Patch baseline（可含默认 OS 仓库 + 自定义仓库）+ Patch Group 标签 + Maintenance Window 执行 `AWS-RunPatchBaseline`；需要动态指定基线时用 `BaselineOverride`。
- **State Manager vs Run Command vs Automation**：持续维持配置/计划任务用 State Manager；一次性命令用 Run Command；多步骤编排/审批/跨资源调用用 Automation。
- **SSM Inventory vs AWS Config（Q470）**：这里的 Config 是 **AWS Config**。
  - SSM Agent 采集 → **SSM Inventory** 保存/展示节点**当前**软件、网络、Windows 更新清单；Resource Data Sync 可同步到 S3 供查询。
  - **AWS Config** 将 `AWS::SSM::ManagedInstanceInventory` 作为资源配置项记录随时间的变化，提供配置历史、合规规则评估和最长 7 年留存。
  - 流程：`SSM Agent → SSM Inventory（当前清单）→（AWS Config 记录为资源配置项）→ 配置时间线/合规规则/7年留存`；如果只要“现在装了什么”，Inventory 足够；要“历史变化 + 合规 + 7 年”，Inventory + AWS Config。
- **Parameter Store vs Secrets Manager**：配置参数放 Parameter Store；需要自动轮换的密钥放 Secrets Manager，应用通过 `/aws/reference/secretsmanager/...` 保留路径读取（Q433）。

**官方文档**：[SSM 概览](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid/multicloud managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)、[Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)

---

## 5. CI/CD、制品与镜像构建关系

### 5.1 流程图

```mermaid
flowchart LR
    Git[CodeCommit / GitHub<br/>main + testing + feature PR] --> CP[CodePipeline 编排<br/>PARALLEL / QUEUED / SUPERSEDED]
    CP --> CB[CodeBuild 构建/测试<br/>buildspec]
    CB --> S3Art[(S3 通用流水线制品)]
    CB --> CA[CodeArtifact<br/>domain repo upstream 包]
    CB --> ECR[ECR 私有镜像仓库<br/>scan / pull-through cache]
    S3Art --> CD[CodeDeploy<br/>AppSpec 生命周期钩子 / 标签组]
    S3Art --> CFN[CloudFormation<br/>ChangeSet / StackSets]
    ECR --> ECS[ECS / EKS / Lambda 容器镜像]
    CD --> EC2[EC2 / ASG / ECS]
    CFN --> Target[应用账户资源]
    IB[EC2 Image Builder<br/>image recipe → AMI<br/>container recipe → ECR 镜像] --> ECR
    IB --> AMI[Golden AMI]
    AMI --> EC2
    KMS[KMS CMK key policy] -.-> S3Art
    KMS -.-> ECR
    KMS -.-> CA
```

### 5.2 每个服务的边界

| 服务 | 负责什么 | 不负责什么 | 常见配置 |
|---|---|---|---|
| **CodeCommit/Git** | 源码版本、分支、PR | 构建/部署 | main 保护：Deny 直接 `GitPush/PutFile` main；feature→testing/main PR |
| **CodePipeline** | 阶段与动作编排、审批、执行模式 | 不执行构建/部署脚本 | 同 stage 同 `runOrder` 并行；PR `PARALLEL`，主分支 `QUEUED`；跨账户 `RoleArn` |
| **CodeBuild** | 构建/测试/Docker build，临时凭证 | 不负责生产部署编排 | buildspec phases；Push ECR 前 `aws ecr get-login-password`；`CODEBUILD_KMS_KEY_ID` |
| **CodeDeploy** | EC2/ECS/Lambda 部署执行、生命周期钩子、流量切换、回滚 | 不构建、不编排 | AppSpec hooks；部署组标签**组内 OR、组间 AND**；OneAtATime；alarm rollback |
| **CodeArtifact** | 软件包仓库、代理公共源、缓存依赖、权限 | 不存容器镜像/流水线通用制品 | domain（共享）→ repository（团队）→ upstream；repo policy；origin controls |
| **ECR** | 容器镜像仓库、扫描、跨区域复制、pull-through cache | 不构建镜像 | 私有 repo + pull-through cache；enhanced scanning（Inspector）；lifecycle policy；immutable tag |
| **S3** | 通用流水线制品存储、静态站点、数据湖 | 不等于包/镜像仓库 | 制品桶 policy + KMS key policy；版本控制；生命周期 |
| **EC2 Image Builder** | 构建并维护标准 **AMI 或容器镜像**，测试并分发到多区域/账户 | 不是应用部署服务，也不是运行时扩缩容 | image/container recipe、components、distribution settings、schedule pipeline |

### 5.3 EC2 Image Builder：AMI 用还是 Docker 用？

**答案：两者都用。** EC2 Image Builder 支持两类构建产物：

| 产物 | 使用的配方 | 典型用途 | 分发目标 |
|---|---|---|---|
| **Amazon Machine Image（AMI）** | **Image recipe**（基础 AMI + components + 测试） | 标准化 Golden AMI：操作系统补丁、安全基线、预装 agent/应用依赖；供 EC2/ASG/ECS EC2 launch template 使用 | 区域/账户共享 AMI |
| **容器镜像（Docker 镜像）** | **Container recipe**（基础镜像如 Amazon Linux/EKS 优化镜像 + Dockerfile/components + 测试） | 标准化容器基础镜像：安全配置、补丁、依赖预装；推送到 ECR | ECR（可多区域/账户） |

**核心概念**：

- **Component**：构建/测试脚本（YAML），定义安装、配置、测试步骤；可复用、版本化。
- **Image recipe / Container recipe**：基础镜像（AMI 或 Docker base image）+ 组件 + 目标存储/工作目录等配置。
- **Distribution settings**：把构建好的 AMI 或容器镜像分发到多个 AWS Region / 账户 / ECR 仓库。
- **Pipeline**：可定时（cron/rate）或手动触发，执行构建、测试、分发；支持多阶段。
- **Infrastructure configuration**：构建时使用的实例类型、VPC/子网/安全组、IAM instance profile、S3 临时桶等。
- **与 CodeBuild/CodePipeline 区别**：
  - CodeBuild 更适合**每次提交**构建/测试应用代码或按 Dockerfile 构建镜像；
  - Image Builder 更适合**定时维护标准基础镜像**（打补丁、CIS/安全基线、跨区域分发、自动测试），产出 Golden AMI 或标准 ECR 基础镜像；
  - **Q250**：每周把标准容器基础镜像发布到 3 个 Region → **EC2 Image Builder pipeline + container recipe + distribution settings 分发到 3 个 ECR**；不要用 CodePipeline+CodeBuild+CodeDeploy 混淆职责。
  - Image Builder 不把镜像部署成运行中的 ECS 服务，也不替代 CodeDeploy/Pipeline 的应用发布。

**常见配置清单**：
1. 基础镜像/基础 AMI：Amazon Linux/EKS 优化镜像/Ubuntu 等；
2. 安全基线 component（打补丁、安装/配置 CloudWatch agent/SSM agent、CIS 加固）；
3. 测试 component；
4. Infrastructure configuration（VPC 子网/SG/IAM role/S3 bucket）；
5. Pipeline schedule（如每周一次）与 Distribution settings（多 Region、ECR repo）；
6. 输出 AMI ID 传给 ASG launch template 版本，或 ECR image tag 给 ECS/EKS 部署。

**官方文档**：[EC2 Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html)、[Image recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipes.html)、[Container recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipes.html)、[Distribution settings](https://docs.aws.amazon.com/imagebuilder/latest/userguide/distribution-settings.html)

### 5.4 跨账户 CI/CD 常见配置

- **CodePipeline 跨账户**：pipeline 在 Service account；application account 建 deploy role，trust 服务账户 CodePipeline service role；action 指定 `RoleArn`；制品桶 policy + customer managed KMS key policy；Q121/Q463。
- **制品传递限制**：artifact 不能直接从非 pipeline 账户 B 到非 pipeline 账户 C，必须经 pipeline account 重新发布（Q464）。
- **CodeDeploy/EKS/ECS**：目标账户角色需 EKS access entry / aws-auth、ECS 权限、CodeDeploy 权限；EKS 跨账户（Q125）方向是 app account role 信任集中 DevOps account role。
- **CodeBuild**：service role 负责拉源码、拉包、推 ECR、调目标账户 STS；不要给长期 access key。

---

## 6. S3 容灾与数据保护关系

### 流程图

```mermaid
flowchart LR
    App[应用/用户] --> MRAP[S3 Multi-Region Access Point<br/>全局端点]
    MRAP --> B1[S3 Bucket Primary Region]
    MRAP --> B2[S3 Bucket DR Region]
    B1 <-->|CRR 双向复制 + RTC 15min SLA| B2
    B1 -->|存量对象 Batch Operations| B2
    B1 -->|replication failed retry Batch Replication| B2
    B1 --> OL[S3 Object Lambda<br/>读取时脱敏/转换]
    FG[Storage Gateway File Gateway<br/>需 RefreshCache] --> B1
    Backup[AWS Backup<br/>跨账户/跨区域恢复点 + Vault Lock] --> B1
    B1 --> KMS[KMS CMK 密钥策略<br/>跨账户解密]
    B1 --> CT[CloudTrail data events / Server access logs]
    B1 --> Config[AWS Config 合规检测]
```

### 常见配置

- **CRR**：源/目标桶都开启版本控制；复制 IAM role；目标桶 KMS 密钥授权；可选复制删除标记；跨账户副本所有权变更。
- **RTC**：在复制规则启用 `ReplicationTime` + `Metrics`；99.9% 对象 15 分钟内复制（SLA）；注意 RTC 不适用于 Batch Replication。
- **MRAP**：配置 active/passive 路由；故障时调 `SubmitMultiRegionAccessPointRoutes`；配合双向复制避免故障后数据丢失。
- **存量对象**：S3 Batch Operations Replication；失败重试也用 Batch Operations，不依赖 S3 事件通知。
- **Storage Gateway File Gateway**：第三方直接写入 S3 后，网关需 Lambda 定时调用 `RefreshCache`。
- **S3 Object Lambda**：每应用/视图一个 Object Lambda access point，在 GetObject 时执行 Lambda 转换/脱敏。
- **S3 数据保护**：账户级/桶级 Block Public Access；对象所有权禁用 ACL；TLS 强制 `aws:SecureTransport=false Deny`；SSE-KMS + Bucket Key 降成本；创建时强制加密用 IAM/SCP 条件 deny `s3:CreateBucket`（Q76）。

**官方文档**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[S3 RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)、[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)

---

## 7. 监控、日志与事件链路

### 流程图

```mermaid
flowchart TD
    App[应用/服务] --> CWLogs[CloudWatch Logs<br/>日志组]
    App --> CWMetrics[CloudWatch Metrics<br/>默认/自定义指标]
    App --> XRay[X-Ray / OpenTelemetry 追踪]
    CWLogs --> MF[Logs Metric Filter<br/>日志→指标]
    MF --> CWMetrics
    CWMetrics --> Alarm[CloudWatch Alarm / Anomaly Detection]
    CWLogs --> Sub[Subscription Filter<br/>→ Lambda / Firehose / OpenSearch]
    Sub --> FH[Data Firehose → S3 / OpenSearch]
    CWMetrics --> MS[CloudWatch Metric Stream<br/>→ Firehose → S3/第三方]
    Alarm --> SNS[SNS 通知]
    Alarm --> EB[EventBridge]
    EB --> Lambda[Lambda / Step Functions / SSM Automation]
    CTrail[CloudTrail API 审计] --> CWLogs
    CTrail --> S3Log[(S3 日志存储 → Athena)]
    Syn[CloudWatch Synthetics Canary] --> Alarm
    Health[AWS Health 事件] --> EB
    GD[GuardDuty Findings] --> EB
    Config[Config Changes] --> EB
```

### 常见配置

- **指标流**：CloudWatch metric stream → Firehose → Lambda 转换 → S3；按 namespace/metric 过滤并自动包含新指标（Q341）。
- **日志管道**：ECS 应用日志用 `awslogs` → CloudWatch Logs；subscription filter → Firehose → S3（近实时分析）；ALB access logs 直接写 S3（桶策略授权 ELB 写入）。
- **告警**：内存/磁盘需 CloudWatch agent 采集；WAF blocked 流量异常用自定义 metric filter + anomaly detection；SQS 积压用 `ApproximateNumberOfMessagesVisible` + sum alarm；不要用 `ApproximateNumberOfMessagesDelayed`。
- **合成监控**：CloudWatch Synthetics canary 模拟用户旅程/API，部署后切流量前验证；失败 alarm 可触发 ECS 回滚。
- **日志保护**：CloudWatch Logs data protection policy 自定义 data identifier mask 新日志；IAM Deny `logs:Unmask`；不追溯已有日志。
- **审计**：CloudTrail organization trail → S3 / CloudWatch Logs；S3 对象访问审计需开启 data events；root 登录告警用 Logs metric filter + alarm + SNS。
- **事件自动化**：EventBridge 规则加 CloudWatch Logs target 排查事件；失败事件放 DLQ（SQS standard）；S3 ObjectCreated → EventBridge 直接启动 Step Functions。
- **Trace**：X-Ray/OpenTelemetry 追踪跨服务调用；EKS ADOT + CloudWatch/AMP。

**官方文档**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)

---

## 8. 网络、私有访问与 PrivateLink

### 流程图

```mermaid
flowchart LR
    subgraph VPC1[VPC A 10.0.0.0/16]
      EC2[EC2 私有子网] --> SG[Security Group 有状态]
      SG --> RT[Route Table]
      RT --> GWEP[S3 Gateway Endpoint]
      RT --> IFEP[Interface Endpoint<br/>ECR API/DKR/SSM/Secrets]
    end
    GWEP --> S3[(S3)]
    IFEP --> ECR[ECR Private Service]
    subgraph VPC2[VPC B 10.0.0.0/16 或重叠 CIDR]
      App2[客户端微服务] --> NLB[N LB]
    end
    NLB --> EPS[VPC Endpoint Service]
    App2 --> EP[PrivateLink VPC Endpoint]
    EP --> EPS
    App2 --> RT2[Route 53 / DNS endpoint name]
    NACL[Subnet NACL 无状态] -.-> VPC1
```

### 常见配置

- **安全组 vs NACL**：安全组实例级、有状态、只 Allow（隐式 Deny）；NACL 子网级、无状态、支持 Allow/Deny、按编号匹配，返回流量要开 ephemeral ports。
- **无公网访问 S3**：S3 **gateway VPC endpoint** + 路由表 prefix list + instance profile 权限；不需要 NAT/IGW（Q15）。
- **VPC 无公网访问 ECR**：ECR **interface endpoint**（API/DKR）+ **S3 gateway endpoint**（镜像层）；公共/上游镜像用 **pull-through cache**（Q322/Q376）。
- **多账户重叠 CIDR**：不能用 VPC peering/TGW（路由冲突）；用 **PrivateLink** 服务提供方 NLB + VPC endpoint service，消费方 VPC endpoint + endpoint DNS（Q86）。
- **PrivateLink 常见服务**：SSM、ECR、Secrets Manager、KMS、S3（gateway）、CloudWatch Logs 等 interface endpoints；需要安全组允许入站 443。
- **Route 53 / 负载均衡**：跨区故障切应用流量用 Route 53 failover + 多区 ALB；ALB zonal shift 用 Route 53 ARC + 目标组 ARN；Aurora Global Database 跨区 DR 手动 promote + Route 53 failover。

**官方文档**：[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 gateway VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)、[EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)

---

## 9. 常见配置目标 → 服务组合速查

| 目标 | 常见服务组合 | 关键配置 |
|---|---|---|
| 多账户快速建成安全 landing zone | Organizations + **Control Tower** + IAM Identity Center + CloudTrail + Config + S3/KMS + SCP | home region 启用 landing zone；Log archive/Audit 账户；OU controls |
| 组织级禁止某 API/Region/非加密上传 | **SCP**（+ CloudTrail/Logs 告警） | 挂 root/OU/account；每层 Allow；显式 Deny；管理账户不受限 |
| 持续检测资源配置合规并自动修复 | **AWS Config** + organization rule/conformance pack + **SSM Automation** remediation | 所有区域 recorder；自动 remediation role；Lambda 自定义规则 resource policy |
| 现有+未来账户统一部署模板 | **CloudFormation StackSets**（service-managed + auto deployment） | Organizations trusted access；max concurrent/failure tolerance；target OUs |
| CloudFormation 部署前拦截不合规模板 | **CloudFormation Hooks / Guard** | Guard rule；Hook target；FailureMode FAIL；仅 CFN/Cloud Control 路径 |
| 给 EC2/on-prem 打补丁/执行命令 | **SSM** Patch Manager / Run Command / State Manager / Automation / Inventory | Agent 出站；instance profile/Hybrid Activation；Maintenance Window；BaselineOverride |
| 中心 CI/CD 部署到应用账户 | CodePipeline/CodeBuild + 目标账户部署角色 + S3 制品桶 + KMS CMK | trust policy + sts:AssumeRole + bucket policy + key policy + RoleArn |
| 标准 AMI/容器基础镜像周期发布 | **EC2 Image Builder**（image recipe→AMI / container recipe→ECR）+ distribution settings | 基础镜像、components、测试、infrastructure config、schedule、多区分发 |
| S3 跨区容灾 + 15min 复制 + 故障切换 | CRR + **RTC** + **MRAP** + Batch Operations | 双桶版本控制、复制 role、双向复制、RTC、SubmitMultiRegionAccessPointRoutes |
| S3 敏感数据发现且控制成本 | **Macie** | discovery job 排除日志桶/限定标签/前缀/修改时间范围 |
| 发现 EC2 挖矿自动终止 | **GuardDuty** + EventBridge + Lambda | finding event pattern；Lambda 解析 instanceId 并 terminate；最小权限 |
| ECR/EC2/Lambda 漏洞扫描 | **Inspector** | ECR enhanced scanning；EC2 SSM 管理；Lambda 函数扫描 |
| 多账户安全 findings 汇总 | **Security Hub**（委派管理员） | 聚合 GuardDuty/Inspector/Macie/Config；标准评分/看板 |
| 组织级 WAF/安全组策略 | **Firewall Manager**（委派管理员） | policy 关联 OU/账户；自动 attachment |
| 审计谁调用了 API | **CloudTrail** organization trail | 管理账户创建；S3+CloudWatch Logs；按需启用 data events；Athena/Logs Insights |
| 重叠加 CIDR 多账户私网通信 | **PrivateLink**（NLB + endpoint service + endpoint） | endpoint service 白名单/接受连接；endpoint DNS；安全组 443 |
| 无公网访问 AWS 服务 | VPC **gateway endpoint**（S3）/ **interface endpoint**（ECR/SSM/KMS） | 路由表 prefix list / 安全组入站 443；IAM 实例/任务角色 |
| 需要自动轮换的密钥 | **Secrets Manager** 轮换 + Parameter Store 引用 | rotation Lambda 模板/托管轮换；`/aws/reference/secretsmanager/...`；KMS key policy |
| Pod 访问 AWS 服务 | **EKS Pod Identity** 或 **IRSA** | Pod Identity：Agent add-on + EKS Auth API；IRSA：OIDC provider + trust `:sub` 条件 |
| Lambda 并发压垮数据库 / SQS 重复 | **RDS Proxy** / **ReportBatchItemFailures** | Proxy reader endpoint、连接池；Lambda event source mapping FunctionResponseTypes |

---

## 10. 关系型选择题的 12 个常见陷阱

1. **信任策略写反账户**：角色在被访问/目标账户，trust policy 应信任调用方账户角色，而不是反向（Q29、Q125）。
2. **以为 SCP 能授权**：SCP 只设上限；还需要 IAM/资源策略允许（Q186）。
3. **以为 SCP 限制管理账户**：管理账户不受 SCP 限制，不能把 SCP 挂到管理账户当保护（Q186）。
4. **忽略调用方 `sts:AssumeRole` 权限**：trust policy 正确但调用方没有 sts:AssumeRole 也会 AccessDenied。
5. **忽略资源策略/KMS key policy**：跨账户 S3/KMS/Lambda/Config 调用要同时满足资源侧授权（Q121、Q228、Q239、Q302）。
6. **把 aws/s3 托管 KMS key 用于跨账户**：托管 key 的 key policy 不能改，跨账户要用 customer managed KMS key（Q121）。
7. **把 CloudFormation service role 与 PassRole 分开看**：service role 给资源权限，调用者还需要 `iam:PassRole`（Q61）。
8. **以为 Control Tower 替换了 SCP/Config/SSM**：Control Tower 是编排器，预防=SCP、检测=Config、主动=CFN Hooks；SSM 仍管节点运维。
9. **把 Config 当预防控制**：Config 只检测不合规；要阻止创建用 SCP/IAM/Hooks。
10. **把 Security Hub 当检测源**：GuardDuty 检测威胁、Inspector 扫漏洞、Macie 找敏感数据；Security Hub 聚合。
11. **把 CodePipeline/CodeBuild/CodeDeploy/CodeArtifact/ECR/Image Builder 混用**：Pipeline 编排、Build 构建、Deploy 部署、Artifact 包、ECR 镜像仓库、Image Builder 构建标准 AMI/容器基础镜像。
12. **把 container image 和 AMI 搞混**：Image Builder 的 image recipe → AMI；container recipe → Docker 镜像/ECR；Q250 是容器镜像、Q84 类题是 AMI。

---

## 11. 官方文档索引（按链路）

- **组织与 Control Tower**：[Organizations 管理账户](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)、[成员账户访问角色](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)、[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)、[SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)
- **IAM / AssumeRole**：[跨账户角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)、[IAM roles 概念](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)、[PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)、[Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html)
- **监控/合规/安全**：[AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Config remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- **节点运维**：[Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)
- **CI/CD / 镜像**：[CodePipeline 跨账户](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)、[Execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)、[CodeDeploy tags](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)、[CodeDeploy hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)、[ECR pull-through cache](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)、[ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)、[Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html)、[Container recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipes.html)、[Image recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipes.html)、[Distribution settings](https://docs.aws.amazon.com/imagebuilder/latest/userguide/distribution-settings.html)
- **S3 / 网络**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)、[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)

---

*配套：`09_管理账户_服务账户_应用账户与AssumeRole.md`、`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`03_未作答新考点评估与学习材料.md`、`06_错题选项逐项解析.md`、`07_AWS设计背景与文档索引.md`。*
