# AWS 设计背景与官方文档索引（读懂版）

> 这版的目的是回答“**为什么会这样设计**”，而不是背“看到 X 选 Y”。每个服务都按：**它要解决的真实问题 → 因此形成的设计约束 → 题目里的结果 → 官方文档** 来写。遇到错题时先回到这里看原因。

---

## 1. AWS Organizations 与 SCP：为什么是“上限”而不是“授权”

**真实问题**：企业有几百个 AWS 账户，不可能每个账户都让管理员手工维护权限；但总有人会误删日志桶、在未批准区域开资源、给角色过大权限。需要一个组织级、成员账户无法绕过、又不会破坏各账户 IAM 最小权限体系的护栏。

**设计选择与后果**：
- SCP 挂在组织树 **root / OU / 账户** 上，因为要约束的是一整棵子树。
- 策略求值是**每层交集**：从 root 到目标账户路径上每一层都必须有显式 Allow；AWS Organizations 默认附带的 `FullAWSAccess` 就是保证初始全通过。于是：
  - Q186 做 allow-list SCP 后必须移除目标 OU 上的 `FullAWSAccess`；
  - Q174 子 OU 已经拒绝 EC2，再给账户挂允许 EC2 的 SCP 不会扩大交集，必须改子 OU 的 SCP。
- **显式 Deny 优先**：一条 Deny 就能跨账户内所有 IAM 主体生效。
- **只限权、不授权**：如果 SCP 能授权，会破坏 IAM 最小权限模型；所以还需要 IAM 身份/资源策略允许。
- **管理账户不受 SCP 限制**：否则管理员写错 SCP 会把整个组织锁死。
- **不能挂 IAM 用户/组/角色**：SCP 是账户边界护栏；主体级上限由 permissions boundary 负责，但边界只限制被附加的实体，不能阻止别人改它（Q26）。

**题目里的推理**：
- 阻止某类 API（跨所有成员账户）→ SCP（如 Q356 用 SCP Deny `s3:PutObject` + 条件强制 KMS；Q184 用 `aws:RequestedRegion` 限制区域）。
- 保护某个资源/角色不被修改 → SCP Deny + 可信管理员条件（Q26）。
- 改资源自身访问（例如 S3 只允许某些 IP 段）→ 资源策略（桶策略）；撤销某个 OU 的访问 → SCP 挂到该 OU（Q221）。

**文档**：[SCP 求值](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)、[SCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

---

## 2. AWS Config：为什么“只发现、不阻止”

**真实问题**：审计/合规要回答“资源现在是什么配置、过去怎么变、是否符合规则”。这些检查需要历史与跨资源关系（比如 EBS 是否被备份覆盖），不适合放在创建资源的同步 API 请求路径里——否则 Config 变成关键路径，延迟和可用性都受影响。

**设计选择与后果**：
- **Configuration Recorder** 异步记录配置项和资源关系，形成配置历史；
- **Rules / Conformance Packs** 对记录下来的配置做评估（COMPLIANT/NON_COMPLIANT），**不能阻止资源创建**；
- 修复与检测解耦：Config remediation 调用 **SSM Automation 文档**真正修改资源；Config 自己不改资源；
- 多账户用 **Aggregator/Organization rule/Conformance pack** 聚合和统一评估；集中安全看板可用 Security Hub 汇总；
- 配置历史保留可满足 7 年合规留存（Q470 中配合 SSM Inventory 记录 `AWS::SSM::ManagedInstanceInventory`）；
- 自定义 Lambda 规则为什么需要 Lambda resource policy：Config 作为服务主体来调用你的 Lambda，Lambda 侧必须允许 `config.amazonaws.com` invoke（Q228）；只修执行角色不行。

**题目里的推理**：
- “创建时就阻止未加密桶/未批准实例类型” → IAM/SCP 条件拒绝或 CloudFormation Hooks（Q76/Q447），不是 Config；
- “检测现有资源合规 + 自动修复” → Config rule + remediation → SSM Automation（Q4/Q308）；
- “集中安全看板” → Config + Security Hub（Q133）；
- “配置历史 7 年” → AWS Config，不是 SSM Inventory 留存设置（Q470）。

**文档**：[What Is AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Config remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)

---

## 3. Systems Manager：为什么是 Agent 主动出站

**真实问题**：要管理的不仅是 EC2，还有本地机房服务器、边缘/IoT 设备；很多在私网，不能要求每台机器开放入站端口。

**设计选择与后果**：
- SSM Agent 在节点上运行，**主动向 SSM 服务端点发起出站 HTTPS 连接拉任务**，所以节点只需出站访问 SSM endpoint（或 VPC interface endpoint/代理/NAT），不需要入站；
- 身份用 **EC2 instance profile** 或 **Hybrid Activation + IAM service role**，不依赖长期 access key；IoT Greengrass 用 token exchange role 部署 Agent（Q47/Q118）；
- **Run Command** 一次性执行；**State Manager** 持续维持关联（期望状态）；**Automation** 多步骤 runbook（审批/分支/调用 AWS API），也是 Config remediation 的执行体；**Inventory** 采集当前清单；
- **Patch Manager** 把“打哪些补丁”（Patch Baseline）与“何时打”（Maintenance Window）分开，因为打补丁会中断业务；一个自定义 baseline 可以同时包含默认 OS 仓库 + 自定义仓库，运行时用 `BaselineOverride`（Q333）；
- **Parameter Store 与 Secrets Manager** 分工：Parameter Store 面向配置参数、SecureString 可 KMS 加密，但没有内置自动轮换；Secrets Manager 面向需要自动轮换的密钥，支持 rotation Lambda 模板/托管轮换；应用可通过 `/aws/reference/secretsmanager/...` 保留路径读取 Secrets Manager 密钥（Q433）。

**Inventory vs AWS Config（Q470）**：
- SSM Agent 采集节点**当前**已安装应用、网络、Windows 更新 → **SSM Inventory**（可 Resource Data Sync 到 S3 做分析）；它回答“现在装了什么”；
- **AWS Config** 把 `AWS::SSM::ManagedInstanceInventory` 作为资源配置项记录，保存**配置历史**、支持最长 7 年留存，并可用 Config 规则评估合规；它回答“过去怎么变、是否合规”；
- Inventory 本身没有可设 7 年的合规历史能力；Resource Data Sync 也不是 Config 配置时间线。所以 Q470 选 Inventory + AWS Config。

**文档**：[Systems Manager 概览](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)、[Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)

---

## 4. CloudFormation：为什么有声明式栈，还需要 cfn-signal / Hooks

**真实问题**：模板要表达资源的期望状态并可靠地创建/更新/删除；但 CloudFormation 控制面看不到 EC2 实例内部 UserData 脚本是否成功，也无法阻止控制台绕过模板手工改资源。

**设计选择与后果**：
- **声明式模板 + 栈状态机**：按依赖关系创建/更新/删除资源，失败可回滚；
- **Change Set**：更新前预览会改/替换哪些资源（Q58 人工审批前先创建 change set，批准后执行）；
- **Stack Policy / DeletionPolicy / Termination Protection**：部署安全，不是 IAM 权限控制；
- **cfn-init / cfn-hup / cfn-signal**：
  - CloudFormation 看不到实例内脚本结果，所以实例内用 `cfn-init` 按 `AWS::CloudFormation::Init` metadata 安装配置；`cfn-hup` 监听 metadata 变化重放；`cfn-signal` 向 CloudFormation 回传 SUCCESS/FAILURE；
  - 配合 `CreationPolicy`/`UpdatePolicy`（如 `AutoScalingRollingUpdate` + `WaitOnResourceSignals`）让栈等待信号；否则栈可能 `UPDATE_COMPLETE` 但应用启动失败（Q112）；
  - UserData 只在首次启动执行，所以改 UserData 不会更新运行中实例（Q80/Q196），要用 cfn-init/cfn-hup 或 SSM State Manager；
- **Custom Resource**：原生 provider 不支持时（如删除前清空 S3 桶，Q235），Create/Update/Delete 时调 Lambda/SNS，必须向预签名 URL 回传结果；Macro 在部署前改写模板，Module 复用资源组合；
- **Hooks / Guard**：在 CloudFormation provider 创建资源前校验属性，`FailureMode=FAIL` 阻止操作（Q447）；只覆盖 CloudFormation/Cloud Control 路径，控制台直接创建拦不住；
- **Drift Detection**：对比模板与实际资源，只报告不自动修（避免覆盖人工紧急修改）；不能替代 Config 持续合规（Q133）；
- **StackSets**：service-managed 权限通过 Organizations 自动创建执行角色并自动部署到现有与未来账户（Q382/Q63）；self-managed 需自己准备角色；
- **Service Catalog**：把批准过的 CFN 模板包装成带版本产品，让开发者自助部署但受控（Q39）；
- **Service role + iam:PassRole**：开发者没有资源权限时，service role 持有资源权限，开发者需要 `iam:PassRole` 把角色传给 CFN（Q61）。

**文档**：[CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)、[UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)、[cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)、[Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)、[Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)、[StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)

---

## 4.5 AWS Control Tower：为什么不是“第五个单点服务”

**真实问题**：多账户环境靠手工逐个搭，容易出现 CloudTrail/Config 没开、OU 结构混乱、新账户缺基线、权限靠长期 key。Control Tower 提供标准化 **landing zone + Account Factory + controls**。

**它编排什么**：
- **Organizations**：管理账户（也是 Organizations 管理账户）与 OU/成员账户；
- **SCP**：预防型 control 底层（限制 API）；SCP 仍只限权不授权、管理账户不受限；
- **AWS Config**：检测型 control 底层（Config rules）；landing zone 启用 Config recorder；
- **CloudFormation**：Account Factory、CfCT 的部署机制；主动型 control 底层是 CloudFormation Hooks/Guard；
- **IAM Identity Center**：landing zone 启用，用 permission sets 跨账户授权；
- **CloudTrail/S3/KMS**：组织跟踪 + 日志归档账户 + KMS；
- **Systems Manager**：不在 landing zone 基线中，账户建好后节点**打补丁/跑命令/Inventory 仍由 SSM 做**；Config remediation 可调 SSM Automation。

**选型判断**：
- “快速建立安全多账户 landing zone / 标准化开账户 / OU 级 controls”→ Control Tower；
- “现有+未来账户统一 IAM 基线模板”→ StackSets service-managed + auto deployment（Q382）；
- “保留账户管理员编辑自有 CloudTrail/Config，只保护基线”→ StackSets + SCP（Q66）；
- “Control Tower OU 自定义产品”→ CfCT（Service Catalog product + `AWSControlTowerBlueprintAccess` role + CFN 模板，Q163）；“Terraform 账户工厂”→ AFT（Q19 用 `aft_feature_enterprise_support` feature flag）。

**文档**：[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)

---

## 5. CI/CD 与制品：为什么拆成这么多服务

**真实问题**：从源码到上线要区分“存代码、编排流程、构建测试、存制品、部署执行、镜像依赖”等职责，各有不同生命周期和权限边界。

**设计与后果**：
- **CodeCommit/Git**：版本控制、分支、PR；分支保护用 Deny 直接 push main（Q106）；main/testing/feature 分支模型（Q156）。
- **CodePipeline**：只编排阶段与动作；同阶段相同 `runOrder` 并行（Q94）；执行模式 **PARALLEL**（PR 并发验证）、**QUEUED**（主分支顺序，等前一次完成）、**SUPERSEDED**（新执行取消旧执行）。
- **CodeBuild**：托管构建容器、临时凭证；buildspec；Docker 推 ECR 先 `aws ecr get-login-password`（Q131）；构建输出加密 `CODEBUILD_KMS_KEY_ID` + CodeBuild service role KMS 权限。
- **CodeDeploy**：按 AppSpec 生命周期钩子（BeforeInstall→AfterInstall→ApplicationStart→ValidateService）部署与验证；标签组**组内 OR、组间 AND**（Q204）；部署配置/告警回滚；ASG 集成时发布中新扩实例拿上一次成功修订（Q152）；EC2 蓝绿整批切 ALB target group（Q293）；ECS 蓝绿 canary + alarm rollback（Q452）。
- **CodeArtifact**：管包（npm/PyPI/Maven）；domain → repo → upstream；repository policy 管跨账户，package origin controls `PUBLISH`/`EXTERNAL_UPSTREAM`/`INTERNAL_UPSTREAM` 控来源防依赖混淆（Q468）。
- **ECR**：管容器镜像；pull-through cache 私网/上游故障缓存；enhanced scanning 由 Inspector 驱动（Q312）；VPC 无公网需 ECR interface endpoint + S3 gateway endpoint。
- **S3 artifact bucket**：存流水线通用文件（源码包、构建输出、测试报告、CFN 模板、`imagedefinitions.json`）；跨账户要 bucket policy + customer managed KMS key policy（Q121）；artifact 不能从非 pipeline 账户 B 直接给 C，要经 A 中转（Q464）。
- **Secrets Manager**：密钥自动轮换框架（rotation Lambda 模板/托管轮换）；Parameter Store 只做配置存储/引用。

**文档**：[CodePipeline execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)、[CodeDeploy tags](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)、[AppSpec hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)、[ECR pull-through](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)、[ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)、[CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html)、[Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)

---

## 6. S3 容灾与数据保护：为什么复制不是备份

**真实问题**：跨区域容灾/合规要求另一个区域有副本，但跨区域传输天然异步，还要处理版本、删除标记、KMS、跨账户所有权；已有海量对象不能因为新增规则自动全部复制；还得防误删、误加密、数据泄露。

**设计与后果**：
- **复制默认只复制新对象**：新规则不自动补历史对象，存量用 **S3 Batch Operations/Batch Replication**（Q219）；
- **必须版本控制**：跟踪版本/删除标记；KMS 对象需授权目标密钥；删除标记复制可选；
- **RTC**：普通复制无 15 分钟 SLA；RTC 提供 15 分钟 SLA + 复制指标（Q272/Q404）；
- **MRAP**：全局端点（底层 Global Accelerator）+ 主备路由控制，调用 `SubmitMultiRegionAccessPointRoutes` 切换；不是 Route 53 ARC；
- **失败重试**：S3 Batch Operations Replication；S3 没有 replication failed 事件通知；
- **Storage Gateway File Gateway** 有本地缓存，第三方直接写 S3 后要 `RefreshCache`（Q35）；
- **Object Lambda**：读取时 Lambda 转换/脱敏，避免多份数据副本（Q205）；
- **AWS Backup**：时间点恢复、跨区域/跨账户复制（目标 vault policy + 源 KMS key policy）、Vault Lock；
- **S3 数据保护**：`authenticated-read` ACL 仍对所有 AWS 账户可读，过宽（Q74）；创建时强制加密用 IAM/SCP 条件拒绝 CreateBucket（Q76）；SSE-S3/AWS managed key 无法自定义跨账户 key policy，跨账户加密需 customer managed KMS key。

**文档**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)、[AWS Backup cross-account](https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account-backups.html)

---

## 7. 监控、日志、事件：为什么是“推”与“分工”

- **Metric Streams** 是推模型：指标近实时送 Firehose/S3/第三方；与 **Logs Subscription Filter**（日志）和 **Metric Filter**（日志→指标）对象不同。
- **Synthetics Canary** 是主动合成脚本，模拟完整用户旅程/API；ALB health check 只探单目标。
- **Anomaly Detection** 用历史基线适应流量波动和规则调整；静态阈值会误报（Q349）。
- **CloudWatch Logs data protection** 在管道层 mask 新日志，`logs:Unmask` 控制解掩码；不追溯旧日志；KMS 加密不等于脱敏。
- **CloudTrail** = API 调用审计；**Config** = 配置状态/合规；**S3 server access logs** = 对象访问明细；两者数据面不同（Q60/Q289/Q320）。
- **EventBridge DLQ** 只支持 SQS standard（不支持 FIFO），用于目标失败事件；排查可加 Logs target。
- **Step Functions** 多步骤状态机，state 级重试/并行；Standard 长时恰好一次（最长 1 年），Express 高吞吐短时（≤5 分钟至少一次）；S3 事件可 EventBridge 直接启动 Step Functions；Lambda 最大 15 分钟，长批处理用 Glue Python Shell（Q471）。

**文档**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)、[Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)

---

## 8. 容器、Serverless、数据库：为什么默认值/行为是这样

- **EKS Pod Identity**：用 EKS Auth 服务 + 节点 Agent 发角色凭证，不需要每集群建 OIDC provider，一个 IAM 角色可复用多个集群；需要 Agent add-on + EKS Auth API 可达。**IRSA** 需要 OIDC provider + trust `:sub` 条件。
- **EKS 网络**：节点本地 Docker 网段 `172.17.0.0/16` 与 VPC 重叠会导致节点加入失败（Q396）；EKS 服务 ClusterIP 未指定时可能分到 `10.100.0.0/16` 或 `172.20.0.0/16`；VPC CNI 下 Pod IP 来自 VPC 子网，没有固定 Pod CIDR。
- **HPA/VPA/Cluster Autoscaler**：HPA 调 Pod 副本数（分母是 requests，requests 太低会利用率虚高、扩到 max）；VPA 调 requests/limits（Q162）；Cluster Autoscaler 调节点数。
- **ECS health check grace period**：给容器启动时间，避免刚启动就被 ALB 判不健康并被服务替换（Q332）。
- **Lambda + SQS**：`ReportBatchItemFailures` 只重试失败消息，避免整批重试重复（Q168）。
- **RDS Proxy**：Lambda 并发高会耗尽数据库连接，Proxy 池化连接、可选 reader endpoint（Q211/Q465）；Lambda 内存增加同步提高 CPU；S3 分散前缀提升聚合吞吐。
- **Aurora Global Database**：跨区异步复制 + 手动 promote 副区，配合 Route 53 failover（Q255）。
- **PrivateLink**：重叠 CIDR 不能用 peering/TGW，用 NLB + endpoint service + endpoint；S3 无公网访问用 gateway VPC endpoint（Q15/Q86）。
- **Secrets Manager 轮换**：不同数据库/服务改密步骤不同，所以用 rotation Lambda 模板（部分服务有托管轮换）；Parameter Store 只管配置存储。

**文档**：[EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)、[IRSA](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)、[ECS service parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service_definition_parameters.html)、[Lambda SQS](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)、[RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)、[Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)、[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)

---

## 9. 安全服务分工：为什么不是一个服务全包

- **Trusted Advisor**：账户最佳实践检查（成本/性能/安全/容错/服务配额/运营卓越）；配额接近上限通知用 RefreshTrustedAdvisorCheck + EventBridge（Q182）。
- **Inspector**：EC2/ECR/Lambda 漏洞扫描（CVE/软件包/网络暴露）；ECR enhanced scanning 由它驱动（Q312）。
- **Macie**：S3 敏感数据发现（PII/凭证）；成本优化排除 CloudTrail 日志桶、缩小扫描范围（Q169）。
- **GuardDuty**：威胁检测（异常 API/挖矿/恶意 IP）；finding → EventBridge 自动响应（Q480）。
- **CloudTrail**：API 调用审计（谁/何时/做了什么）。
- **CloudFormation Hooks / SCP**：预防控制（部署前/请求前）。
- **AWS Config**：配置历史和合规评估；修复交给 SSM Automation。
- **Security Hub**：聚合 Config/GuardDuty/Inspector/Macie findings 并评分，不是检测源（Q133/Q170）。
- **Firewall Manager**：组织级统一 WAF/Shield/SG/NACL 策略，可自动关联新资源（Q8）。
- **IAM Access Analyzer**：权限分析/未使用权限/策略校验，不是活跃用户排行（Q320/Q186）。

**文档**：[Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)、[Control Tower controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)

---

## 10. 文档索引（按主题速查）

- **组织与治理**：[Organizations 管理账户](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)、[成员账户访问](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)、[SCP 求值](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)、[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)
- **配置与 IaC**：[AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)、[CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)、[UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)、[cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)、[Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)、[Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)、[StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)
- **节点运维**：[Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid/multicloud](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Patch baselines](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-about-baselines.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)、[Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)、[Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)、[Secrets in Parameter Store](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_store.html)
- **CI/CD 与制品**：[CodePipeline 跨账户](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)、[Execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)、[CodeDeploy tags](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)、[CodeDeploy hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)、[CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html)、[ECR pull-through](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)、[ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)、[Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html)、[Container recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipes.html)、[Image recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipes.html)
- **S3 与容灾**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)、[S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html)、[Server access logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)、[AWS Backup cross-account](https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account-backups.html)
- **监控、日志、事件、安全**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)、[Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)、[AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html)、[Trusted Advisor EventBridge](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-eventbridge-integration.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- **容器、网络、Serverless**：[EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)、[IRSA](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)、[ECS service parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service_definition_parameters.html)、[ECS blue/green](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-bluegreen.html)、[Lambda SQS](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)、[RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)、[Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)、[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)、[EKS network config](https://docs.aws.amazon.com/eks/latest/APIReference/API_KubernetesNetworkConfigResponse.html)

---

*配套：`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`10_AWS服务关联关系与常见配置图谱.md`、`13_DOP概念答疑速查.md`。*
