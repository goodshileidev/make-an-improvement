# 知其所以然：AWS 设计背景与官方文档索引

> 目的：备考 DOP-C02 不能只背“看到 X 选 Y”。这份材料从 AWS 官方文档出发，解释**为什么这个功能会这样设计**：它原本要解决什么问题，为什么接口/限制/语义是现在这样，以及在题目里为什么会出现那些看似“反直觉”的正确答案。
>
> 使用方式：先读每个服务的“设计动机”，再回到 `01_高频错题复盘.md`、`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`03_未作答新考点评估与学习材料.md` 和 `06_错题选项逐项解析.md` 对照具体题目。
>
> 本文所有链接均为 AWS 官方文档（2026-12-28 已验证可访问）。

---

## 0. 一张表看清：设计动机 → 考试判断

| 服务/机制 | 最初要解决的问题 | 因此形成的设计约束 | 题干里的体现 |
|---|---|---|---|
| **AWS Organizations SCP** | 数百个成员账户不可能逐账户维护 IAM 护栏；需要组织级统一上限 | 策略只在 root/OU/account 附加；每层 Allow 求交集；显式 Deny 优先；只限权不授权；管理账户不受限以免把自己锁死 | 区域限制、强制加密、保护基线资源、allow-list SCP、移除 FullAWSAccess |
| **AWS Config** | 合规审计需要回答“资源过去是什么样、何时变了、现在合规吗” | 记录器异步收集配置项与关系，规则评估，聚合器集中查看；**只检测不拦截**，修复交给 SSM Automation | 配置历史、Config rule、conformance pack、自动修复、7 年留存 |
| **Systems Manager** | 要在 EC2、本地机房、IoT 上统一执行运维动作，但节点可能无公网入站端口 | SSM Agent **主动出站轮询**服务；Hybrid Activation/instance profile 建立身份；文档化操作；Patch Manager 按基线和维护窗口执行 | 补丁、Run Command、State Manager、Inventory、on-prem 接入 |
| **CloudFormation** | 手工建资源不可重复、依赖顺序易错、回滚困难；需要“声明式期望状态” | 模板解析依赖图；栈状态机；Change Set 预览；Hook 在 provider 调用前校验；drift detection 只读对比；EC2 初始化需要实例内 helper + 回传信号 | StackSets、UpdatePolicy、cfn-init/cfn-signal、Hooks、自定义资源 |
| **CodePipeline / CodeDeploy / CodeBuild / CodeArtifact / ECR** | 把源码到上线拆成可审计阶段，并让构建、部署、制品各司其职 | 编排与执行分离；执行模式处理并发；制品桶 + KMS 支持跨账户；AppSpec 生命周期钩子让部署可验证；CodeArtifact 管包、ECR 管镜像、S3 管流水线制品 | 跨账户流水线、KMS 权限、部署组、标签组、pull-through cache |
| **S3 CRR / RTC / MRAP / Batch Operations** | 跨区域容灾和就近读取，但跨区域复制天然有延迟且是异步的 | 复制规则默认只作用于新对象；存量需 Batch Replication；RTC 提供 15 分钟 SLA 与指标；MRAP 提供全局端点与故障切换控制 | RTC、MRAP、SubmitMultiRegionAccessPointRoutes、Batch Operations |
| **EKS Pod Identity / IRSA** | Pod 需要 AWS 临时凭证，传统节点角色粒度过粗，OIDC 配置跨团队复杂 | Pod Identity 通过 EKS Auth 服务 + 节点 Agent 统一换取凭据，一个 IAM 角色可复用于多个集群，不需要每个集群建 OIDC provider | Pod Identity Agent、EKS Auth API 可达、IRSA 需要 OIDC |
| **Lambda + SQS / RDS Proxy** | 并发 Lambda 会耗尽数据库连接；SQS 批处理失败会整批重试造成重复 | RDS Proxy 集中池化连接；SQS event source mapping 支持 `ReportBatchItemFailures` 只重试失败消息 | RDS Proxy、reader endpoint、ReportBatchItemFailures |
| **Secrets Manager vs Parameter Store** | 配置参数与“需要生命周期轮换的密钥”是两种不同生命周期问题 | Parameter Store 面向配置/层级参数；Secrets Manager 面向密钥并内置轮换框架（Lambda 模板/托管轮换） | 每 60 天自动轮换、应用通过 Parameter Store 保留路径引用 |
| **CloudTrail / Config / Security Hub / GuardDuty / Inspector / Firewall Manager** | 谁做了什么、资源配置是什么、哪里有安全发现、哪里有漏洞、组织级防火墙策略——五个不同问题 | 各自处理不同数据面与作用范围，不能互相替代 | 审计取证、集中看板、威胁检测、漏洞扫描、组织级 WAF |

---

## 1. AWS Organizations 与 SCP：为什么是“上限”而不是“授权”

**设计动机**：大型企业有几十到几千个 AWS 账户。每个账户团队各自管 IAM，容易有人误删基线日志桶、在未批准区域开资源、或给角色加过宽权限。AWS Organizations 需要提供一种**集中、不可被成员账户绕过**的护栏，同时又不能代替各账户内部的 IAM 授权体系。

**所以 SCP 这样设计**：

1. **附加在组织树节点上**（root / OU / account），因为要表达“这一整棵子树都受同样限制”。
2. **求值采用每层交集**：官方文档明确写明，某个权限要最终允许，必须从 root 到目标账户经过的每个 OU/account 路径上都有显式 Allow；默认附带的 `FullAWSAccess` 就是让所有服务先通过。因此：
   - 给子 OU 加 allow-list SCP 后，需要**移除该层 FullAWSAccess**，否则 FullAWSAccess 仍允许所有动作（Q186）。
   - 子 OU 已经只允许 DynamoDB/Lambda 时，在账户下再挂一个允许 EC2 的 SCP **不会扩大权限**（交集不变，Q174）；必须改子 OU 的 SCP。
3. **显式 Deny 一票否决**：这是 IAM 全局一致的策略求值语义；SCP 里一条 Deny 就能跨所有 IAM 用户/角色生效，适合作为护栏。
4. **只限制最大权限、不授予权限**：因为 SCP 若授予权限，会打破 IAM 最小权限模型与资源策略求值。所以 SCP 写了 Allow 之后，账户内仍需要 IAM 身份/资源策略允许（Q186、Q221）。
5. **管理账户不受 SCP 限制**：否则管理员一个错误策略会把整个组织锁死；因此保护管理账户自身要靠其他机制，不能把 SCP 挂管理账户。
6. **只能挂到组织节点，不能挂 IAM 用户/组/角色**：SCP 的作用单位是账户边界；具体主体级上限由 **permissions boundary** 表达，但权限边界只限制被附加的那个实体，不能阻止其他主体修改它（Q26）。
7. **SCP 管 API 权限，不是资源策略**：S3 bucket policy 允许某个公网 IP，是资源策略直接授权；SCP 无法替你改桶策略（Q221 需要同时改桶策略 + 对 OU 加 SCP Deny）。

**AWS 文档**：
- [How SCPs work with Allow/Deny（SCP evaluation）](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)
- [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

---

## 2. AWS Config：为什么它“只发现、不阻止”

**设计动机**：安全和合规团队需要回答三类问题：**这个资源现在的配置是什么？它和关联资源是什么关系？过去发生了什么变化？是否满足规则？** 这类审计需求与在线请求的授权路径关注点不同——如果在每次创建/修改资源的请求里都同步做合规评估，会让 Config 成为关键路径依赖、延迟增加，而且很多合规规则需要跨资源关系（例如“EBS 是否被快照/备份覆盖”“SG 关联了什么 ENI”），在请求时未必能完整判断。

**所以 Config 这样设计**：

1. **Configuration Recorder 异步记录配置项（Configuration Item）及资源关系**，按时间形成配置历史；支持把快照/历史投递到 S3，并发送 SNS/EventBridge 通知。
2. **规则是 detective control（检测性控制）**：资源变更被记录后评估，结果标记 COMPLIANT/NON_COMPLIANT；它不能阻止 API 调用。因此题目要求“创建时就禁止未加密 EBS / 未批准实例类型”时，应选 IAM/SCP 条件拒绝或 CloudFormation Hooks，而不是 Config 规则（Q76、Q447）。
3. **修复与检测解耦**：官方文档写明 AWS Config 通过 **AWS Systems Manager Automation documents** 执行 remediation——Config 理解配置模型与规则，SSM Automation 理解“具体怎么改资源”，职责分开且可复用/审批/重试（Q4、Q308）。
4. **Conformance pack 与 Organization rule / Aggregator**：单账户规则无法满足企业统一合规，所以支持把规则打包、从组织统一下发、跨账户跨区域聚合到一个视图；集中看板可与 **Security Hub** 配合（Q133）。
5. **配置历史保留**：用于审计追溯（DOP 题中常涉及 7 年留存，配合 SSM Inventory 记录 `AWS::SSM::ManagedInstanceInventory`，Q470）。
6. **自定义 Lambda 规则为什么需要 resource policy**：Config 作为服务主体调用你的 Lambda 函数；Lambda 侧必须授权 `config.amazonaws.com` invoke。只给 Lambda execution role 自己加权限，并不能让 Config 有权限调用它（Q228，同理 S3 触发 Lambda 的 Q302）。

**AWS 文档**：
- [What Is AWS Config?](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- [Remediating Noncompliant Resources with AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)

---

## 3. AWS Systems Manager：为什么用 Agent + 出站拉取

**设计动机**：企业要管理的不仅是 EC2，还包括 on-prem 机房、edge、其他云的 VM。很多节点在私网，没有公网入站端口，也不可能为每台机器开放堡垒机。SSM 需要一种**不要求入站连接、能跨环境统一执行运维任务**的机制。

**所以 SSM 这样设计**：

1. **SSM Agent 主动向 SSM 服务端点发起出站 HTTPS 连接并轮询任务**：节点只需能出站访问 SSM endpoint（或通过 VPC interface endpoint/代理/NAT），无需开放入站端口。这也解释了为什么“目标节点未注册/无法连 endpoint”时命令或部署会被跳过（如 Q83 的 CodeDeploy 场景同理要看网络可达）。
2. **身份由 IAM 表达**：
   - EC2 用 **IAM instance profile**（附带 `AmazonSSMManagedInstanceCore` 等策略）；
   - on-prem/edge 用 **Hybrid Activation**（Activation Code + ID）注册 managed node，并绑定 IAM service role；
   - IoT Greengrass 通过 **token exchange role** 部署 SSM Agent。
   为的是每台节点获得有限临时凭证，不依赖长期 IAM access key（Q47、Q118）。
3. **一次性 vs 持续状态 vs 多步流程**：
   - **Run Command**：一次性执行；
   - **State Manager**：Association 按计划/事件持续维持期望状态（例如保持某软件配置）；
   - **Automation**：runbook 编排多步骤、审批、条件、跨资源调用；因此 Config remediation 把它当执行引擎。
4. **Patch Manager 的“基线 + 维护窗口”**：打补丁会中断业务，因此把“打什么补丁”（Baseline）与“什么时候打”（Maintenance Window）分开；补丁组按标签匹配实例；`AWS-RunPatchBaseline` 支持 Scan/Install；自定义仓库补丁通过把默认 OS 仓库与自定义仓库放进**同一个 custom baseline**，执行时用 `BaselineOverride` 指定（Q333）。
5. **Inventory vs AWS Config 历史（Q470）**：这里的 Config 指 **AWS Config**。SSM Inventory 是节点级**当前清单采集**（安装应用、网络、Windows 更新等），可经 Resource Data Sync 汇总到 S3 做查询分析；AWS Config 则把 `AWS::SSM::ManagedInstanceInventory` 记录为资源配置项，保存**配置历史/变更时间线**、支持最长 **7 年**留存并可评估合规。可以理解为：SSM Agent 采集数据 → Inventory 看“现在有什么”；同一份 Inventory 数据被 AWS Config 记录后看“历史上怎么变、是否合规”。Inventory 本身没有 7 年合规历史能力，Resource Data Sync 也不是 Config 的配置时间线。
6. **Parameter Store 与 Secrets Manager 分工**：Parameter Store 面向配置数据与层级路径，SecureString 用 KMS 加密但不提供完整的密钥轮换生命周期；Secrets Manager 面向上线密钥，提供自动轮换框架（Lambda 模板或托管轮换，官方文档也说明部分 managed secrets 可不使用 Lambda 而由服务托管轮换）。所以 Q433 将密钥放 Secrets Manager 开启轮换，而应用仍可通过 Parameter Store 保留路径 `/aws/reference/secretsmanager/...` 读取（官方文档的 retrieving secrets 机制）。

**AWS 文档**：
- [What is AWS Systems Manager?](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)
- [Managing nodes in hybrid and multicloud environments](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)
- [AWS Systems Manager Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)
- [Patch baseline concepts](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-about-baselines.html)
- [Systems Manager Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)
- [Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)
- [Retrieve Secrets Manager secrets in Parameter Store](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_store.html)

---

## 4. AWS CloudFormation：为什么既有“声明式栈”，还需要 cfn-signal / Hooks

**设计动机**：CloudFormation 要保证“模板描述的是一组资源的期望状态”。但 AWS 控制面只能看到**资源 API 调用是否成功**，看不到 EC2 实例内部 UserData 脚本是否成功，也无法阻止有人在控制台绕过模板手工改资源。于是演化出多层机制。

**所以 CloudFormation 这样设计**：

1. **声明式模板 + 栈状态机**：提交模板后按依赖关系创建/更新/删除资源；失败时按栈回滚。资源间依赖由 `Ref/GetAtt/DependsOn` 推导，避免手工脚本顺序错误。
2. **Change Set**：更新前预览“将修改/替换/删除哪些资源”，因为某些属性更新会触发资源替换，风险高（Q58 要求人工审批前先创建 change set，再批准执行）。
3. **Stack Policy / DeletionPolicy / Termination Protection**：防止误更新关键资源、删除栈时误删数据；属于部署安全，不是 IAM 权限控制。
4. **cfn-init / cfn-hup / cfn-signal**：
   - CloudFormation 无法观察实例内脚本，所以提供 helper scripts：`cfn-init` 在实例内读取 `AWS::CloudFormation::Init` metadata 执行安装/启动，`cfn-hup` 轮询 metadata 变化并重放；
   - 实例用 `cfn-signal` 向 CloudFormation 发送 `SUCCESS/FAILURE`；
   - 资源配合 `CreationPolicy` / `UpdatePolicy`（如 `AutoScalingRollingUpdate` + `WaitOnResourceSignals`）让栈等待信号，失败时栈更新失败/回滚。否则资源 API 成功，栈显示 `UPDATE_COMPLETE`，但应用实际启动失败（Q112）；
   - UserData 只在实例**首次启动**执行，所以修改模板 UserData 不会自动更新运行中实例，需要 cfn-init/cfn-hup 或 SSM State Manager（Q80、Q196）。
5. **Custom Resource / Macro / Module**：
   - 自定义资源用于 CloudFormation 原生 provider 不支持的逻辑（例如删除前清空 S3 桶，Q235），在 Create/Update/Delete 时调用 Lambda/SNS，并要求把结果回传到预签名 URL；
   - Macro 在模板解析阶段改写模板文本；
   - Module 复用一组资源定义。
6. **Hooks / Guard 的预防性控制**：Config 只能在资源创建后检测，而很多平台团队希望“在 CloudFormation 部署前就拦截不合规属性”。CloudFormation Hooks 在资源创建/更新/删除前调用 Guard 或 Lambda 校验，`FailureMode=FAIL` 直接让操作失败；它只拦截经过 CloudFormation/Cloud Control API 的变更，不能拦控制台/CLI 直接创建（Q447）。Control Tower proactive controls 底层利用 Hooks。
7. **Drift Detection 为什么只报告不修复**：它对比“栈模板期望状态”和“CloudFormation 管理的实际资源”，但自动改回可能覆盖业务紧急手工修复、也可能不支持所有资源属性；因此它是检测工具，不替代 Config 的持续合规/修复（Q133）。
8. **StackSets 为什么有 service-managed / self-managed**：跨多个 AWS 账户/区域分发同一模板时，service-managed 借助 Organizations 自动在成员账户建立执行角色，并能对新加入账户自动部署；self-managed 需要自己在目标账户准备角色。目的是让组织基线可扩展，而不是每账户手工点（Q382、Q63）。
9. **Service Catalog**：把批准过的 CloudFormation 模板包装成带版本的产品并控制谁能启动，解决“开发者自助部署但必须符合公司标准/标签/区域限制”（Q39）。

**AWS 文档**：
- [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)
- [UpdatePolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)
- [CloudFormation helper scripts reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)
- [CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)
- [Detecting unmanaged configuration changes (drift)](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)
- [StackSets concepts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)

---

## 4.5 AWS Control Tower 与四件套的关系：为什么它不是第五个“单点服务”

**设计动机**：多账户 AWS 环境如果全靠团队手工搭，常见问题是每个账户 CloudTrail/Config 没开、日志桶不集中、OU 结构不一致、新账户基线缺失、权限靠长期 access key。Control Tower 把这些最佳实践产品化成 **landing zone + Account Factory + controls**，让新账户从第一天就带上组织基线，同时保留 Organizations/SCP/Config/CloudFormation 各自负责的层次。

**它编排哪些服务**：
- **Organizations**：管理账户、OU、成员账户、SCP 组织树；Control Tower 的管理账户就是 Organizations 管理账户（不要把业务放进去）。
- **SCP**：预防型 control（如禁止离开指定区域、禁止删基线日志桶）的底层；Control Tower 为受管控件维护 SCP，SCP 仍是“只限权不授权、管理账户不受限”。
- **AWS Config**：检测型 control 的底层；landing zone 在各账户启用 Config recorder，Config 规则/组织规则/聚合器做持续合规；Config 的 remediation 仍调用 SSM Automation。
- **CloudFormation**：Account Factory、CfCT 的部署机制；主动型 controls 底层用 CloudFormation Hooks/Guard 在部署前拦截不合规资源；StackSets 可作为替代的跨账户基线分发工具。
- **IAM Identity Center**：landing zone 启用身份中心，用 permission sets 跨账户授权，替代在每个应用账户建 IAM 用户/长期 key。
- **CloudTrail/KMS/S3**：landing zone 建立组织跟踪和集中日志归档（log archive account），并设置 KMS 密钥保护日志。
- **Systems Manager**：不在 landing zone 基线内，但账户纳管后节点运维（Patch Manager/State Manager/Run Command/Inventory）仍由 SSM 做；Config remediation 可调 SSM Automation。

**什么时候选 Control Tower，什么时候不选**：
- 题干出现“quickly set up a secure multi-account AWS environment / landing zone / standardized account provisioning / centrally enforce controls across OUs” → **Control Tower**。
- 题干只要求“为现有+新账户统一部署某 CloudFormation 基线（例如 IAM 角色/配置记录器）”且强调最少定制 → **CloudFormation StackSets service-managed + auto deployment**（Q382、Q63）。
- 题干要求保留各账户管理员编辑自己 CloudTrail/Config 的自由、只保护基线资源 → **StackSets 部署基线 + SCP 保护**（Q66），不要假设 Control Tower 自动满足。
- 题干要求 Control Tower OU 自定义产品 → **CfCT**（Service Catalog product + `AWSControlTowerBlueprintAccess` role + CloudFormation template，Q163）；用 Terraform 做 Account Factory → **AFT**（Q19 用 `aft_feature_enterprise_support` feature flag，而不是改 `control_tower_parameters`）。

**官方文档**：[What is Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)

---

## 5. CI/CD 与制品：为什么拆成这么多服务

| 服务 | 设计动机 | 题目中的后果 |
|---|---|---|
| **CodeCommit / Git** | 源码需要版本控制、分支隔离与 PR 审查 | 分支保护要 Deny 直接 push main（Q106）；测试/生产分支 + feature/PR（Q156） |
| **CodePipeline** | 把 source→build→test→deploy 串成状态机，**只编排不执行具体命令**；支持 Console 上不同并发策略 | 同一 stage 动作相同 `runOrder` 并行（Q94）；PR 用 PARALLEL、主分支用 QUEUED 避免互相取消/重叠（Q410）；阶段动作可调 Lambda、CodeBuild、CodeDeploy、S3、CFN |
| **CodeBuild** | 无服务器托管构建环境，自动提供临时凭证与隔离容器；buildspec 定义 phase | 单元测试放 CodeBuild；docker push ECR 先 `get-login-password`（Q131）；构建产物加密用 `CODEBUILD_KMS_KEY_ID` + service role KMS 权限（Q434） |
| **CodeDeploy** | 应用部署需要按实例组、批次、生命周期钩子执行，并可在失败时回滚；与 ASG/ECS 集成 | 标签组匹配：**组内 OR、组间 AND**（Q204；[官方文档](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)）；生命周期钩子顺序（BeforeInstall→AfterInstall→ApplicationStart→ValidateService，[AppSpec hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)）；部署期间 ASG 新扩实例拿到上一次成功修订（Q152）；蓝绿整批切换用 ALB target group（Q293） |
| **CodeArtifact** | 私有包仓库要兼容 npm/PyPI/Maven/NuGet，并支持共享、代理公共源、缓存依赖与供应链治理 | domain（共享）→ repository（团队）→ upstream（聚合公共/共享仓）；仓库策略控制跨账户；package group origin controls 允许/阻止外部源与发布（Q262/Q374/Q468） |
| **ECR** | 容器镜像与普通包的生命周期不同（层、扫描、复制、拉取缓存） | pull-through cache 让私网无公网仍可拉公共/上游镜像并缓存（Q322/Q376）；enhanced scanning 由 Inspector 驱动（Q312）；VPC 无公网需要 ECR interface endpoint + S3 gateway endpoint |
| **Secrets Manager** | 密钥需要生成、轮换、版本管理；不同数据库/服务的改密步骤不同 | 内置 rotation Lambda 框架（RDS/ElastiCache 等有模板，也可托管轮换）；Parameter Store 只做存储引用（Q433） |

**AWS 文档**：
- [CodePipeline execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)
- [CodeDeploy tag instances](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)
- [CodeDeploy AppSpec hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)
- [ECR pull through cache](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)
- [ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)
- [CodeArtifact User Guide](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html)
- [Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)

---

## 6. S3 容灾与数据保护：为什么复制不是“备份”，为什么有 RTC/MRAP/Batch Operations

**设计动机**：S3 跨区域复制解决“另一个区域有副本”，但跨区域网络传输天然异步，且复制语义要处理版本、删除标记、加密密钥、跨账户所有权等问题；同时已有海量存量对象不能因为新加一条规则就自动全部复制（成本/积压不可控）。

**所以这些机制这样设计**：

1. **复制默认只复制新对象**：开启复制规则后，规则作用于之后写入/更新的对象；已有对象需要 **S3 Batch Operations / Batch Replication** 单独做一次按需复制作业（Q219）。这避免新增规则时意外复制 PB 级历史数据。
2. **必须开启版本控制**：复制要跟踪版本 ID、删除标记；跨区域副本需要保持版本语义。删除标记是否复制是可选项：不复制删除标记可防误删，但也可能导致源目标不一致；KMS 加密对象必须在复制规则里授权目标密钥。
3. **RTC**：普通复制没有 15 分钟 SLA；RTC 通过 `ReplicationTime` + `Metrics` 提供 15 分钟 SLA 与复制延迟/待复制指标（Q272/Q404 的“15 分钟内”是选 RTC 的关键词；[S3 RTC 文档](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)）。
4. **MRAP（Multi-Region Access Point）**：提供一个全局端点，底层通过 AWS Global Accelerator 将请求路由到多个区域桶；路由控制可主动/被动切换，调用 `SubmitMultiRegionAccessPointRoutes` 切换主备（Q272/Q404）。它不是 Route 53 Application Recovery Controller 的 routing control。
5. **失败重试**：S3 实时复制有自动重试与复制指标；对失败对象做受控重试可以用 **S3 Batch Operations Replication**（Q213），不是靠 S3 事件通知（S3 不提供“replication failed”事件给 EventBridge/SQS 事件通知）。
6. **S3 Object Lambda**：多个应用需要同一份数据的脱敏/转换视图时，与其复制多份桶并维护一致性，不如在读取路径调用 Lambda 实时重写响应；一个 Object Lambda access point 对应一个读取转换视图（Q205）。
7. **Storage Gateway File Gateway**：本地缓存文件列表/内容；S3 桶被第三方直接写入时网关不知道，需要 `RefreshCache` 才能看到新对象（Q35）。
8. **S3 数据保护语义**：`authenticated-read` ACL 允许任何 AWS 账号（Authenticated Users）读，不等于 public-read，但仍然过宽；S3 Block Public Access/对象所有权禁用 ACL 是用来收敛这类风险的（Q74）。默认加密只对新对象生效，存量对象需重写/复制才会换加密方式；要求创建瞬间加密只能靠 IAM/SCP 条件拒绝 `CreateBucket`（Q76）。
9. **AWS Backup**：面向多服务的时间点恢复，保管库访问策略 + KMS key policy 控制跨账户复制（源账户 KMS key policy 要允许目标账户使用），保管库锁防勒索删除（Q271）。

**AWS 文档**：
- [Replicating objects within and across Regions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)
- [S3 Replication Time Control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)
- [S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)
- [Multi-Region Access Point failover controls](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-multi-region-access-points-failover.html)
- [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)
- [S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)
- [S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html)
- [S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)
- [AWS Backup cross-account backups](https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account-backups.html)

---

## 7. 监控、日志、事件：为什么是“推”与“分工”

1. **CloudWatch Metric Streams 是推模型**：持续把指标近实时送到 Firehose/第三方，适合数据湖/分析；与 CloudWatch Logs 的 subscription filter（推**日志**）不同。指标流可按 namespace/metric 选择并自动包含之后新增的指标，通道需要 IAM role（官方文档：metric streams + Firehose 三种场景；Q341）。
2. **CloudWatch Synthetics Canary**：主动合成的“金丝雀”脚本模拟用户旅程/API，用来在切流量前验证新版本；ALB health check 只是对单个 target 的被动 HTTP/TCP 探测，无法模拟多步业务旅程（Q416）。
3. **Anomaly Detection**：传统静态阈值在业务量正常波动、WAF 规则调优时误报；CloudWatch anomaly detection 用历史指标自动建动态基线（Q349）。Logs Insights 的 anomaly detection 针对日志模板/异常日志，不是对自定义 WAF blocked metric 的指标基线。
4. **CloudWatch Logs data protection**：敏感数据掩码在日志数据保护策略层面做，支持自定义 data identifier；同时用 IAM `logs:Unmask` 控制谁能解掩码。它不改已有日志，是因为日志是不可变事件流；只需保护新写入内容（Q355）。
5. **CloudTrail vs Config vs 日志**：CloudTrail 记录 API 调用者/请求参数，是**审计**；Config 记录资源配置及关系，是**配置合规**；S3 server access logs 记录对象访问明细用于访问模式分析（Q60/Q320）。CloudTrail organization trail 由管理账户统一投递到 S3/CloudWatch Logs，成员账户不能修改，满足集中审计与不可抵赖。
6. **EventBridge 与 DLQ**：EventBridge 规则目标失败要重试，DLQ 用于保存失败事件；标准 SQS 支持普通队列语义，FIFO 不适合作为 EventBridge DLQ（官方文档说明 EventBridge DLQ 必须是 SQS standard queue）。排查规则投递问题可直接把 CloudWatch Logs log group 作为 target 查看匹配事件（Q237）。
7. **Step Functions**：状态机把多步骤拆成可重试/可跳过的 state，失败只重跑失败步骤；Standard 支持长时（1 年）与恰好一次流程，Express 适合高吞吐短时（≤5 分钟）至少一次。S3 事件可以通过 EventBridge rule 直接 target Step Functions，不必再包一层 Lambda（Q265/Q337）。
8. **EventBridge 直接集成**：AWS 服务事件可直接 target Step Functions/Lambda/SSM Automation/SQS 等，减少胶水代码；Glue Python Shell 适合 >15 分钟的批处理脚本任务（Q471）。

**AWS 文档**：
- [CloudWatch metric streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)
- [CloudWatch Synthetics canaries](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)
- [CloudWatch anomaly detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)
- [Protect sensitive log data](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)
- [Creating a trail for an organization](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)
- [EventBridge rule DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)
- [Step Functions overview](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)
- [AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html)

---

## 8. 容器、Serverless、数据库：为什么这些默认值/行为存在

1. **EKS Pod Identity**：传统 IRSA 需要每个集群创建 IAM OIDC provider、配置 trust policy 与 service account annotation，跨团队操作复杂；Pod Identity 把身份关联放在 EKS（Pod Identity association），由 **EKS Auth 服务**向节点上的 **EKS Pod Identity Agent** 发放角色凭证，一个 IAM 角色可复用多个集群，权限还是 IAM 角色管理（官方文档：独立操作、可复用、可扩展性）。因此需要 cluster 有 **Pod Identity Agent add-on**、节点能访问 **EKS Auth API**，节点 IAM role 具有 Pod Identity 权限（Q319）。
2. **IRSA** 使用 OIDC provider + service account token 联合，仍需 OIDC provider 与 trust policy（Q298 的 IRSA 方案需要 OIDC）。
3. **EKS 网络 CIDR 冲突**：EKS 节点本地（Docker 默认桥接/CNI 相关）使用 `172.17.0.0/16` 等网段；VPC 子网如果与之重叠，节点加入集群时路由/IP 冲突，出现 `NodeCreationFailure: Instances failed to join`（Q396 的考点就是检查子网 CIDR 不与 172.17.0.0/16 重叠）。
4. **HPA / VPA / Cluster Autoscaler**：HPA 调 Pod 副本数（基于 metrics），VPA 调 Pod requests/limits（资源请求），Cluster Autoscaler 调节点数量。Q162 “部署后立即扩到最大 Pod 且尚无流量”通常是 HPA 依据的 CPU request 设得太低导致误判，VPA 能纠正 requests/limits。
5. **ECS ALB health check grace period**：ECS 在启动新 task 时给 ALB 健康检查失败一个宽限窗口，避免容器还在启动就被 ALB 判不健康并被服务替换；所以 Q332 是增大 grace period 而不是调小 interval。
6. **Lambda + SQS 部分批失败**：SQS 触发 Lambda 是批量拉取；若函数抛异常，整批可见性超时后会重试导致已成功消息重复。`ReportBatchItemFailures` 允许函数返回失败消息 ID 列表，只重试失败项（Q168）。
7. **RDS Proxy**：Lambda 无状态且可横向膨胀到数千并发，每个实例开数据库连接会耗尽 DB 连接配额；RDS Proxy 连接池复用连接、可选 reader endpoint 与最大连接百分比（Q211、Q465）。同时 Lambda 内存按比例分配 CPU，CPU 密集任务提高内存。
8. **S3 前缀吞吐**：S3 请求速率按 prefix 分区扩展，单前缀高并发 put 会受限，分散多个前缀提升聚合吞吐（Q465）。
9. **EKS/ECS 排障其他**：ECS task 替换/回滚看 service deployment、ALB target health、security group、health check path/port、health check grace；EKS 看 node group IAM role、subnet 路由、security group、VPC DNS 等。
10. **Aurora Global Database**：跨区域异步复制（通常 RPO 秒级 / 可配置），灾难时手动 promote 副区；Route 53 failover 把应用流量切到副区 ALB；DB 层和流量层要一起设计（Q255）。
11. **PrivateLink**：当多个 VPC 使用重叠 CIDR（Q86 都是 192.168.0.0/22）时 VPC peering/Transit Gateway 无法正确路由，PrivateLink 让客户端通过 VPC endpoint 访问 NLB endpoint service，不暴露公网、不需要 CIDR 不重叠（[PrivateLink 文档](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)）。S3 无公网访问用 S3 gateway VPC endpoint，不经过 NAT/IGW（[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)）。
12. **安全组 vs NACL**：安全组是实例/ENI 级、有状态、只允许（隐式拒绝）；NACL 是子网级、无状态、按编号顺序支持 allow/deny，所以返回流量要单独放行 ephemeral ports。设计原因是安全组跟随实例迁移，NACL 提供子网级粗粒度边界。
13. **Secrets Manager 轮换**：轮换要同时更新密钥存储和数据库/服务中的凭证，不同服务步骤不同，所以用 Lambda rotation function（或部分服务托管轮换）；Parameter Store 设计为配置参数存储，不承担密钥轮换生命周期。

**AWS 文档**：
- [EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)
- [Amazon ECS service definition parameters（healthCheckGracePeriodSeconds）](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service_definition_parameters.html)
- [Lambda SQS partial batch responses](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)
- [Amazon RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)
- [Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)
- [AWS PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)
- [S3 gateway VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)
- [Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)
- [Trusted Advisor EventBridge integration](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-eventbridge-integration.html)

---

## 9. 安全检测服务的分工（为什么不是“一个服务全包”）

| 服务 | 设计职责 | 设计原因/不可替代性 |
|---|---|---|
| **IAM Access Analyzer** | 分析资源策略/角色信任的 externally accessible、未使用权限、策略校验、生成最小权限策略 | 做权限治理，不是运行时威胁检测；Q186 用它识别已使用服务生成 SCP allow-list |
| **GuardDuty** | 威胁检测（异常 API、加密货币挖矿、恶意 IP、DNS 异常） | 产生 finding 到 EventBridge，驱动自动响应（Q480 挖矿终止 EC2） |
| **Inspector** | 工作负载漏洞扫描（EC2、ECR 镜像、Lambda 代码包） | 与 ECR enhanced scanning 集成；漏洞≠配置合规（Q52 不是 Inspector） |
| **Macie** | S3 敏感数据发现与分类 | 需成本控制：排除 CloudTrail 日志桶、缩小扫描对象范围（Q169） |
| **Security Hub** | 聚合 Config/GuardDuty/Inspector/Macie 等 findings，按标准打分，集中看板 | 汇总层，不是检测源（Q133 看板、Q170 组织汇总） |
| **Firewall Manager** | 组织级统一下发 WAF/Shield/SG/NACL/DNS 防火墙策略 | 能自动给新资源 attach WAF Web ACL（Q8），Config 只能检测不能 attach |
| **AWS Config** | 资源配置历史 + 规则合规评估 + remediation | 不是 API 调用审计（CloudTrail）；不能阻止创建 |
| **AWS CloudTrail** | API 调用审计（谁、何时、做了什么） | 组织跟踪集中投递；不记录资源最终配置状态 |

**为什么 Security Hub 不能替代 GuardDuty**：GuardDuty 是检测引擎，Security Hub 是标准化/聚合层；Security Hub 本身不产生威胁检测 finding。同理，Firewall Manager 管理 WAF/SG 策略但不会分析 S3 访问日志。

---

## 9.5 安全与治理六件套：Trusted Advisor / Inspector / Macie / GuardDuty / Guardrail / CloudTrail

| 服务 | 核心职责 | 设计出发点 | 不是什么 | 考试问答 |
|---|---|---|---|---|
| **Trusted Advisor** | 账户最佳实践检查：成本、性能、安全、容错、服务配额、运营卓越 | 账户级体检无法靠单服务 API 完成，需要 AWS 汇总多维度检查并通过 Support API/EventBridge 暴露刷新与事件 | 不是 Config（配置历史）、不是 GuardDuty（威胁检测）、不是 AWS Health（AWS 服务事件公告） | 配额接近上限通知第三方 → 定时 Lambda 调 `RefreshTrustedAdvisorCheck` + EventBridge 匹配 Trusted Advisor 事件 → Lambda（Q182） |
| **Amazon Inspector** | EC2/ECR/Lambda 的漏洞扫描（CVE、软件包、网络暴露） | 漏洞在软件包与镜像层持续变化；需要托管扫描器并集成到镜像推送/持续评估流程 | 不是 Config 合规、不是 GuardDuty 运行时威胁、不是 Macie 内容发现 | ECR 定期漏洞扫描 → enhanced scanning（由 Inspector 驱动，Q312）；镜像先扫描后部署（Q238） |
| **Amazon Macie** | S3 敏感数据发现与分类（PII/凭证/财务），及桶级安全发现 | S3 内容敏感数据需要 ML/模式匹配；按扫描量计费，所以支持范围收窄与排除桶 | 不扫容器/主机漏洞，不做 API 威胁检测，不代替 Config 合规 | Macie 成本优化 → 排除 CloudTrail 日志桶、缩小扫描范围（Q169） |
| **Amazon GuardDuty** | 托管威胁检测（异常 API、加密货币挖矿、恶意 IP/DNS、凭证泄露等） | 从 CloudTrail 管理事件、VPC Flow Logs、DNS 日志、EKS 审计、S3 数据事件、Runtime Monitoring 中做 ML/威胁情报分析；无需在每台机器装代理 | 不阻止操作、不做配置历史、不替代 Inspector 漏洞扫描 | 检测 EC2 挖矿 → EventBridge → Lambda terminate（Q480）；Security Hub 只聚合 finding |
| **Guardrail（护栏）** | 多账户治理控制的统称；在 AWS 生态中常指 **AWS Control Tower controls（旧称 guardrails）** | 控制分类：预防性 = SCP（直接拒绝 API）；检测性 = Config 规则；主动控制 = CloudFormation Hooks/Guard（部署前拦截）。Control Tower 还提供 landing zone、Account Factory、漂移通知 | 不是单独一款服务，也不是日志/威胁检测工具 | 限制 Region/强制加密/保护基线 → SCP（Q184/Q356/Q26）；组织配置合规检测 → Config organization rule（Q52）；CFN 部署前拦截 → Hooks（Q447） |
| **AWS CloudTrail** | API 调用审计：谁、何时、从哪、对什么资源做了什么 | 审计需要不可否认的事件记录；管理事件默认记录，数据事件（S3 对象/Lambda 调用）需开启并计费；组织跟踪集中投递到管理账户 S3/CloudWatch Logs | 不是资源配置状态（Config）、不主动阻止、不做威胁检测（GuardDuty 消费它） | S3 CLI 访问审计 → org trail + S3 data events + Athena（Q289）；root 登录 → org trail → CloudWatch Logs metric filter + alarm（Q230） |

**一句话区分**：**Trusted Advisor** 是“体检报告/配额顾问”，**Inspector** 是“漏洞扫描”，**Macie** 是“S3 敏感数据发现”，**GuardDuty** 是“威胁检测”，**Guardrail/Control Tower controls** 是“组织级护栏（SCP/Config/Hooks 的组合治理）”，**CloudTrail** 是“API 调用审计记录”。真正做聚合看板的是 **Security Hub**，做组织级 WAF/SG 策略的是 **Firewall Manager**。

**官方文档**：
- [Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)
- [Amazon Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)
- [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [AWS Control Tower controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)
- [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)

---

## 10. 文档索引（按主题速查）

### 组织与治理
- [SCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)
- [SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)

### 配置与 IaC
- [AWS Config 入门](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)
- [AWS Config remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)
- [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)
- [UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)
- [cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)
- [CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)
- [Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)
- [StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)
- [AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)
- [Control Tower controls（guardrails）](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)
- [Control Tower Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)
- [CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)

### 节点运维
- [Systems Manager 概览](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)
- [Hybrid/multicloud managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)
- [Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)
- [Patch baselines](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-about-baselines.html)
- [Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)
- [Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)
- [Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)
- [Secrets Manager secrets in Parameter Store](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_store.html)

### CI/CD 与制品
- [CodePipeline execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)
- [CodeDeploy tag instances](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)
- [CodeDeploy AppSpec hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)
- [CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html)
- [ECR pull through cache](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)
- [ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)

### S3 与容灾
- [S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)
- [S3 RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)
- [S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)
- [MRAP failover controls](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-multi-region-access-points-failover.html)
- [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)
- [S3 Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)
- [S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html)
- [S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)
- [AWS Backup cross-account](https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account-backups.html)

### 监控、日志、事件
- [CloudWatch Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)
- [CloudWatch Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)
- [CloudWatch anomaly detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)
- [CloudWatch Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)
- [CloudTrail organization trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)
- [EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)
- [Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)
- [AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html)
- [Trusted Advisor EventBridge](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-eventbridge-integration.html)
- [Trusted Advisor 概览](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)
- [Amazon Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)
- [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [AWS Control Tower controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)
- [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)

### 容器、网络、Serverless
- [EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)
- [ECS service parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service_definition_parameters.html)
- [ECS blue/green deployments](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-bluegreen.html)
- [Lambda SQS error handling](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)
- [RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)
- [Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)
- [PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)
- [S3 gateway VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)
