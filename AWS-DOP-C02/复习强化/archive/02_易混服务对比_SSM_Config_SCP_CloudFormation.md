# Systems Manager / AWS Config / SCP / CloudFormation：用人话讲清四个服务

> 这版按“先讲场景和原因，再给判断表”重写。读完你应当能不看资料回答：**为什么阻止创建用 SCP/Hooks、发现不合规用 Config、修资源要调 SSM Automation、给机器打补丁用 SSM、用模板建资源用 CloudFormation？**

---

## 1. 先用一个故事串起来

假设一家公司有 500 个 AWS 账户，规则是：

- 不允许任何人在美国以外的 Region 创建资源；
- 所有新账户都必须有统一的 CloudTrail 和 Config；
- 开发人员可以创建资源，但不能创建未批准的 EC2 实例类型；
- 安全组不能对 0.0.0.0/0 开放 SSH；
- 所有生产机器必须定期打补丁。

这五条规则分别落在不同“层”：

1. **“不允许在非美国 Region 创建资源”** → 请求还没发生前就拒绝 → **SCP**。
2. **“所有新账户都要有 CloudTrail/Config 基线”** → 用模板跨账户部署基线 → **CloudFormation StackSets**（或者 Control Tower）。
3. **“开发人员不能通过 CloudFormation 创建未批准的实例类型”** → 在 CloudFormation 部署前拦截 → **CloudFormation Hooks / Guard**。
4. **“发现谁开放了 SSH 22 端口，并把它改成合规”** → 资源已经存在，先检测再修复 → **AWS Config + SSM Automation**。
5. **“给所有生产机器安装补丁”** → 去机器内部执行操作 → **Systems Manager Patch Manager**。

这五个动作发生在不同时间点、不同层，**不能用同一个服务全包**。这就是四个服务最核心的分工。

---

## 2. 逐个讲清：每个服务为什么这样设计

### 2.1 AWS Organizations SCP：组织级“权限天花板”

**它解决什么问题？**
公司有几百个账户，不可能每个账户都让管理员手工维护 IAM 规则；更怕某个账户管理员误删基线日志、在未批准区域开资源、把权限开得太大。SCP 让组织在一个地方给整棵账户树设置**所有成员账户都不能越过的权限上限**。

**为什么这样设计？**
- **挂在组织树上**（root / OU / account），因为限制对象是“整个部门/整个账户”。
- **每层允许才算允许**：从 root 到目标账户经过的每一层 OU 都必须 Allow；AWS Organizations 默认附带的 `FullAWSAccess` 就是“初始全部通过”。
- **显式 Deny 一票否决**：和 IAM 全局策略求值一致，方便做护栏。
- **只限权，不授权**：SCP 写 Allow 只是“通过这一层”，并不给用户权限；账户里的 IAM/资源策略仍然要允许。否则就破坏了 IAM 最小权限模型。
- **管理账户不受 SCP 限制**：如果管理员写错一条 SCP，不能把整个组织锁死。
- **只能挂组织节点，不能挂 IAM 用户/组/角色**：SCP 是账户边界护栏；主体级上限由 permissions boundary 负责。

**题目里怎么体现？**
- Q174：子 OU 的 SCP 只允许 DynamoDB/Lambda，账户管理员即使有 `AdministratorAccess` 也开不了 EC2。要给 EC2 权限必须改**子 OU 的 SCP**；在账户下再挂新 SCP 不会扩大权限（交集不变）；改 IAM 策略也没用。
- Q186：用 IAM Access Analyzer 找出已使用的服务，写 allow-list SCP。正确顺序是：建新 OU → 账户移入 → 挂 SCP → **移除新 OU 上的 `FullAWSAccess`**。不能挂到管理账户。
- Q26：保护审计角色不被别人改/删 → SCP Deny 修改动作 + 豁免可信管理员。把 permissions boundary 附在被保护角色上只会限制该角色自己的权限，不能阻止别人改它。
- Q221：改 S3 桶 IP 允许范围 → 改桶的 **resource policy**；撤销两个 OU 的访问 → 给那两个 OU 挂 **SCP Deny S3**。给一个角色设权限边界无法撤销整个 OU。
- Q356：强制所有 S3 PutObject 用 KMS → SCP Deny `s3:PutObject`，条件 `s3:x-amz-server-side-encryption != aws:kms`。Config 只能检测/通知，不能阻止上传。
- Q391：只允许流水线部署生产，同时工程师紧急可介入 → DevOps 组只读；工程师单独 permission set 可以 AssumeRole 流水线角色；SCP 拒绝除流水线角色以外主体修改生产资源。

**记住这个因果关系**：SCP 是“**能不能做**”的上限，不是授权书；它不能授予权限，也不影响管理账户。

> 官方文档：[SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)、[SCPs](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

### 2.2 AWS Config：资源“体检记录仪”，不是门禁

**它解决什么问题？**
安全/审计团队要回答：**这个资源现在是什么配置？过去怎么变的？是否符合规则？** 这需要长期记录和历史上下文。

**为什么它“只检测、不阻止”？**
创建/修改资源的 API 请求需要低延迟返回，而合规判断往往要看跨资源关系和历史（比如 EBS 是否被备份覆盖、SG 关联哪些 ENI）。如果每次请求都同步做合规检查，Config 会变成关键路径。因此 AWS 选择：
1. 用 **Configuration Recorder** 异步记录资源的配置项与关系；
2. 用 **Config Rules** 对已记录的配置做评估（COMPLIANT / NON_COMPLIANT）；
3. 发现不合规后，通过 **remediation** 调用 **SSM Automation 文档**去修改资源；
4. 规则结果可以发 EventBridge/SNS；多账户用 **Aggregator/Organization rule/Conformance pack** 汇总；Security Hub 做集中安全看板。

**题目里怎么体现？**
- Q76：要求“创建新桶时就立刻 AES-256 加密” → 这是请求路径上的拒绝，选 IAM/SCP Deny `s3:CreateBucket` 条件；Config 事后检测不能阻止创建。
- Q4：EBS 缺 `Backup_Frequency` 标签，要自动补 `weekly` → Config 托管规则检测 EC2::Volume 缺标签 → remediation 调 SSM Automation 写标签。
- Q308：检测开放 0.0.0.0/0 的 SSH 并自动修复 → Config 托管规则 + remediation；不要用 CloudTrail/EventBridge 只删新规则或每小时跑 SSM。
- Q228：自定义 Config 规则调 Lambda 失败 → 先查 **Lambda resource policy** 是否允许 `config.amazonaws.com` invoke；只修 Lambda execution role 没用。
- Q133：近实时检测不合规 + 15 分钟内自动修复 + 集中 dashboard → Config + Security Hub + conformance pack/remediation；CloudFormation drift detection 只检测 CFN 管理资源且不自动修复。
- Q52：要求所有未加密 EBS 标记 non-compliant → Config organization rule；再加 SCP 禁止停止/删除 Config。

> 官方文档：[What Is AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)

### 2.3 AWS Systems Manager (SSM)：去机器内部“干活”

**它解决什么问题？**
企业要在 EC2、本地机房服务器、IoT Greengrass 设备上统一执行命令、开 shell、打补丁、保持配置、收集已安装软件清单。这些机器很多在私网或本地机房，无法开放入站端口。

**为什么用 Agent 主动出站？**
- SSM Agent 运行在节点上，**主动出站**连接 SSM 服务端点轮询任务；节点只需要能出站访问 SSM endpoint（或 VPC interface endpoint/代理），不需要公网入站。
- 身份用 **EC2 instance profile** 或 **Hybrid Activation + IAM service role**，不用长期 access key；
- on-prem 机器用 **Hybrid Activations**（Activation Code/ID）注册为 managed node；IoT Greengrass 用 **token exchange role** 部署 SSM Agent（Q47、Q118）。

**几个容易混的能力：**
| 能力 | 作用 | 为什么不是别的服务 |
|---|---|---|
| **Run Command** | 一次性在目标上执行命令/文档 | 不是排程；排程用 State Manager/Maintenance Window；不负责合规评估 |
| **State Manager** | 按计划/事件持续维持 Association 期望状态 | 持续状态维持，不是一次性命令 |
| **Automation** | 多步骤 runbook（审批/分支/调其他 AWS API） | Config remediation 的执行体就是 Automation，不是 Config 自己改资源 |
| **Patch Manager** | 按 patch baseline 扫描/安装 OS 和应用补丁 | 不是 Inspector（Inspector 是漏洞扫描）；补丁基线可以在一个 custom baseline 里同时包含默认 OS 仓库 + 自定义仓库，运行时用 `BaselineOverride` 指定（Q333）；排程用 Maintenance Window（Q47） |
| **Inventory** | 采集节点当前的已安装应用、网络、Windows 更新等清单，可 sync 到 S3 | 只采集当前清单；**不是配置历史/合规服务**；需要 7 年历史要配 **AWS Config** 记录 `AWS::SSM::ManagedInstanceInventory`（Q470） |
| **Parameter Store** | 存配置参数/层级参数，SecureString 可 KMS 加密 | 没有内置自动轮换；要自动轮换用 Secrets Manager，应用通过 `/aws/reference/secretsmanager/...` 保留路径读取（Q433） |

**经典因果**：
- Q470：要“安装应用清单 + 历史变化 + 7 年保留 + 最少运维” → SSM Inventory 采集 + **AWS Config** 记录历史（Inventory 本身没有可设 7 年的保留期）。
- Q333：OS 仓库和自定义仓库补丁 → 一个自定义 patch baseline 包含两者 + `AWS-RunPatchBaseline` + `BaselineOverride`。
- Q47：on-prem + EC2 统一补丁 → on-prem 用 Hybrid Activation，EC2 用 instance profile，加 Maintenance Window；不要给机器建 IAM access key。

> 官方文档：[SSM 概览](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid managed nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)

### 2.4 AWS CloudFormation：按模板把资源“长出来”

**它解决什么问题？**
手工建资源不可重复、顺序易错、回滚困难。CloudFormation 用声明式模板描述资源，由服务按依赖关系创建/更新/删除一个栈，可重复部署、预览变更、回滚。

**几个必须知道的设计因果：**
1. **Change Set**：更新前预览会改/替换/删除什么；Q58 要求人工审批前先创建 change set，批准后执行 change set 再部署。
2. **Stack Policy / DeletionPolicy / Termination Protection**：防止误更新/误删资源；不是 IAM 权限控制。
3. **cfn-init / cfn-hup / cfn-signal**：
   - CloudFormation 控制面只能看到“EC2 资源创建 API 成功”，看不到实例内部 UserData 脚本是否成功；
   - 所以需要实例内 helper：`cfn-init` 按 `AWS::CloudFormation::Init` metadata 执行安装，`cfn-hup` 监听 metadata 变化重放，`cfn-signal` 把 SUCCESS/FAILURE 回传给 CloudFormation；
   - 配合 `CreationPolicy`/`UpdatePolicy`（如 `AutoScalingRollingUpdate` + `WaitOnResourceSignals`）让栈等信号；否则栈显示 `UPDATE_COMPLETE` 但应用其实启动失败（Q112）；
   - UserData 只在实例首次启动执行，所以改模板 UserData 不会更新运行中实例（Q80、Q196），要用 cfn-init/cfn-hup 或 SSM State Manager。
4. **Custom Resource / Macro / Module**：自定义资源在 Create/Update/Delete 调 Lambda/SNS，必须在预签名 URL 回传结果；Q235 删除栈前清空 S3 桶就是 custom resource Delete 逻辑；Q159 用 custom resource Lambda 条件启用 GuardDuty 避免 StackSets 失败。
5. **Hooks / Guard 是部署前拦截**：只作用于经过 CloudFormation/Cloud Control API 的变更；Q447 只允许批准的 EC2 类型 → Guard Hook。控制台直接创建资源，Hooks 拦不住（那是 SCP/IAM/服务策略的事）。
6. **Drift Detection 只报告不修复**：对比模板和实际资源；不负责非 CFN 创建资源，也不自动修（Q133）。
7. **StackSets**：跨账户/区域部署同一模板；service-managed 权限借助 Organizations 自动在成员账户创建执行角色，支持自动部署到新账户（Q382、Q63）。
8. **Service Catalog**：把批准过的 CloudFormation 模板包装成带版本的产品，让开发者自助部署但不越界（Q39）。
9. **CloudFormation service role + iam:PassRole**：开发者没有资源创建权限时，用 service role 执行资源创建；开发者只需 `iam:PassRole` 传角色（Q61）。

> 官方文档：[CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)、[UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)、[cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)、[Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)、[Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)

---

## 3. AWS Control Tower：它又是来解决什么问题的？

**问题**：多账户环境如果全靠手工搭，容易每个账户 CloudTrail/Config 没开、OU 结构混乱、新账户缺基线、权限靠长期 key。

**Control Tower 的做法**：提供标准化的 **landing zone + Account Factory + controls（旧称 guardrails）**：
- **Landing zone**：建好 OU 结构、日志归档账户、审计/安全账户、基线资源（CloudTrail org trail、Config recorder、IAM Identity Center、S3 日志桶、KMS）和基线角色。
- **Controls 三类**：
  - **预防型** = SCP（拒绝 API）；
  - **检测型** = AWS Config 规则（检测不合规）；
  - **主动型** = CloudFormation Hooks/Guard（在 CloudFormation 部署前拦截）。
- **Account Factory**：用 Service Catalog + CloudFormation 标准化创建/纳管账户。
- **CfCT**（Customizations for AWS Control Tower）：用 CloudFormation 模板 + Service Catalog 产品做 OU 自定义基线（Q163）。
- **AFT**（Account Factory for Terraform）：用 Terraform 管账户工厂；Q19 用 `aft_feature_enterprise_support` feature flag 设置 Enterprise Support。

**关系**：Control Tower 不是替代 SCP/Config/SSM/CloudFormation，而是把 Organizations、CloudTrail、Config、IAM Identity Center、S3/KMS、CloudFormation/Service Catalog、SCP、Hooks 串起来的**编排层**。它不做 SSM 的补丁/命令，也不自己修复资源。

**什么时候不选它？**
- 题干只要求“现有+未来账户统一 IAM 基线” → CloudFormation StackSets service-managed + auto deployment（Q382）。
- 题干保留账户管理员编辑自己 CloudTrail/Config、只保护基线 → StackSets + SCP（Q66）。

> 官方文档：[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)

---

## 4. 最容易混的两两对比

### 4.1 SCP vs IAM 身份策略 vs 权限边界 vs 资源策略 vs 信任策略

| 工具 | 管什么 | 能授予权限吗 | 能限制权限吗 | 典型题 |
|---|---|---|---|---|
| **IAM identity policy** | 用户/组/角色能做什么 | ✅ | 可写 Deny（只限该实体） | 给 Lambda 角色读 S3 |
| **Resource policy** | 谁能访问某个资源（S3/KMS/Lambda/API GW） | ✅（可跨账户/服务） | 可 Deny | S3 桶策略、API GW 资源策略、Lambda 允许 S3/Config invoke |
| **Trust policy** | 谁能 AssumeRole 这个角色 | 间接允许 assume | 限制 assume 主体 | 应用账户角色信任服务账户 pipeline role |
| **Permissions boundary** | 单个 IAM 用户/角色的身份策略上限 | ❌ 不授予 | ✅ 上限 | 限制角色最大权限；**不阻止别人改角色** |
| **SCP** | 组织/OU/账户内所有 IAM 主体的上限 | ❌ 不授予 | ✅ 组织级上限 | 限制 Region、强制加密、保护基线 |
| **Session policy** | 一次临时会话的上限 | ❌ | ✅ 收窄会话 | AssumeRole 临时更小权限 |

**求值顺序的核心**：显式 Deny 永远优先；SCP/边界/会话策略只做减法；身份策略/资源策略提供 Allow 来源。跨账户 AssumeRole 要同时检查：调用方有 `sts:AssumeRole`、目标角色 trust 信任调用方、目标角色 identity 有动作权限、资源桶/KMS policy 也允许。

### 4.2 SSM vs Config

| 问题 | 选 SSM | 选 AWS Config |
|---|---|---|
| 在 EC2/on-prem 上装补丁、跑命令 | ✅ Patch Manager/Run Command | ❌ |
| 检测 S3 桶是否公开、EBS 是否加密、SG 是否开放 22 | ❌ | ✅ Config rule |
| 收集节点当前已安装应用清单 | ✅ Inventory | ❌ |
| 保存资源配置历史/合规评估/7 年留存 | ❌（Inventory 不是合规历史） | ✅ |
| 自动修复不合规资源 | 作为 **remediation 执行体**（Automation） | ✅ 规则发现 → remediation 调 SSM |

### 4.3 Config vs SCP vs CloudFormation Hooks

| 需求 | 选谁 |
|---|---|
| 阻止任何人（控制台/CLI）调用某 API | **SCP** |
| 阻止经过 CloudFormation 的不合规资源创建 | **CloudFormation Hooks/Guard** |
| 资源已存在，检测是否合规并保留历史 | **AWS Config** |
| 发现不合规后自动修复 | Config **remediation** → SSM Automation |
| 给 EC2/on-prem 打补丁/执行命令 | **Systems Manager** |
| 按模板创建/更新资源、跨账户部署 | **CloudFormation / StackSets** |

### 4.4 Config vs CloudTrail vs EventBridge vs Security Hub

- **CloudTrail**：谁在什么时候调用了什么 API（审计）。
- **AWS Config**：资源配置状态、历史和合规。
- **EventBridge**：根据事件路由到 Lambda/SNS/Step Functions/SSM。
- **Security Hub**：聚合 GuardDuty/Inspector/Macie/Config findings 并按标准评分；不是检测源。
- **GuardDuty**：威胁检测；**Inspector**：漏洞扫描；**Macie**：S3 敏感数据发现；**Firewall Manager**：组织级 WAF/SG 策略。

---

## 5. 题干关键词 → 30 秒判断

| 题干关键词 | 首选 | 不要选 |
|---|---|---|
| restrict Regions / prevent deletion / only approved services | **SCP**（+ CloudTrail/Logs 告警） | Config、IAM boundary |
| enforce all S3 uploads use KMS | **SCP** Deny `s3:PutObject` 条件 | Config conformance pack |
| protect baseline CloudTrail/Config from admins | **StackSets + SCP** | 仅 Control Tower、仅 stack policy |
| only approved EC2 types through CloudFormation | **CloudFormation Guard Hook** | Config desired-instance-type |
| detect noncompliant resources + auto remediate | **AWS Config + SSM Automation remediation** | CloudTrail+Athena、CFN drift |
| custom Config rule Lambda fails | **Lambda resource policy 允许 Config invoke** | Lambda execution role |
| patch EC2 + on-prem during maintenance window | **SSM Patch Manager + Hybrid Activation + Maintenance Window** | Lambda 每小时、Inspector |
| catalog installed apps + 7-year history | **SSM Inventory + AWS Config** | 仅 Inventory |
| encrypt new bucket at creation AES-256 | **IAM/SCP Deny CreateBucket 条件** | Config remediation |
| stack deletion hangs due non-empty bucket | **Custom resource Lambda on Delete empties bucket** | DeletionPolicy Empty |
| stack UPDATE_COMPLETE but UserData failed | **cfn-signal + WaitOnResourceSignals** | ALB alarm alone |
| changed UserData, running EC2 not updated | **cfn-init/cfn-hup 或 SSM State Manager** | 重建栈 |
| CFN service role + least privilege for dev | **CFN service role + iam:PassRole** | 给开发者 Admin |
| cross-account CodePipeline CFN AccessDenied | **Customer managed KMS key policy + target roles + bucket policy** | 改 aws/s3 托管 key |
| artifact built in B, consumed in C, pipeline in A | **在 A 增加中转动作重新发布** | 只给 C 加权限 |

---

## 6. 安全与治理六件套：Trusted Advisor / Inspector / Macie / GuardDuty / Guardrail / CloudTrail

| 服务 | 解决什么问题 | 典型题 |
|---|---|---|
| **Trusted Advisor** | 账户最佳实践体检：成本/性能/安全/容错/**服务配额**/运营卓越 | 资源接近 service limits 通知第三方 → RefreshTrustedAdvisorCheck + EventBridge（Q182） |
| **Inspector** | EC2/ECR/Lambda 漏洞扫描（CVE、软件包、网络暴露） | ECR 私有仓库持续扫描 → enhanced scanning（Q312） |
| **Macie** | S3 敏感数据发现分类（PII/凭证） | 成本优化：排除 CloudTrail 日志桶、缩小扫描范围（Q169） |
| **GuardDuty** | 托管威胁检测（异常 API、挖矿、恶意 IP） | 检测挖矿 → EventBridge → Lambda terminate（Q480） |
| **Guardrail** | 不是单一服务；通常指 Control Tower controls：预防型=SCP，检测型=Config，主动型=CFN Hooks | 限制 Region/强制加密/保护基线/部署前拦截 |
| **CloudTrail** | API 调用审计（谁/何时/做了什么） | S3 CLI 访问审计 → org trail + data events + Athena（Q289） |

**分辨口诀**：配额→Trusted Advisor；漏洞→Inspector；S3 敏感数据→Macie；威胁→GuardDuty；组织护栏→SCP/Control Tower；谁调用 API→CloudTrail；配置合规→Config；聚合 findings→Security Hub；组织 WAF→Firewall Manager。

---

## 7. 用题目验证理解（先遮住答案说理由）

1. **Q174**：子 OU SCP 只允许 DynamoDB/Lambda，管理员开不了 EC2 → **改子 OU 的 SCP 允许 EC2**。原因：每层交集；加新 SCP 不会扩大权限。
2. **Q186**：Access Analyzer + allow-list SCP → **建新 OU、移入、挂 SCP、移除 FullAWSAccess**。不能挂管理账户。
3. **Q356**：强制 S3 PutObject KMS → **SCP deny PutObject + 加密头条件**。Config 只能检测。
4. **Q26**：审计角色不能被人改 → **SCP Deny + 可信管理员条件**。权限边界不阻止别人改角色。
5. **Q4**：EBS 缺标签自动补 → **Config 托管规则 + SSM Automation remediation**。
6. **Q228**：Config 自定义规则 Lambda 调不起来 → **Lambda resource policy 允许 Config invoke**。
7. **Q470**：应用清单 + 7 年历史 → **SSM Inventory + AWS Config 记录 ManagedInstanceInventory**。
8. **Q447**：CFN 部署限制 EC2 类型 → **CloudFormation Guard Hook**。
9. **Q61**：开发者用 CFN 部署但无资源权限 → **CFN service role + iam:PassRole**。
10. **Q382**：全组织现有+未来账户统一基线 → **StackSets service-managed + auto deployment**。
11. **Q66**：保护基线但保留管理员编辑自有 trail 的自由 → **StackSets 部署 + SCP 保护基线**。
12. **Q112**：UserData 失败但栈 UPDATE_COMPLETE → **cfn-signal + WaitOnResourceSignals**。

---

*配套：`01_高频错题复盘.md`（读懂版）、`07_AWS设计背景与文档索引.md`、`10_AWS服务关联关系与常见配置图谱.md`、`12_IAM策略_权限边界_资源策略_信任策略速查.md`、`06_错题选项逐项解析.md`。*
