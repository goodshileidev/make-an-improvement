# Part 1 · 练习完成总览



> **使用说明**：本手册是 DOP-C02 复习材料的整合版。全部 477 题已完成，最新统计以本章为准；旧的历史进度快照与已合并的分册保留在 `archive/` 目录中。交互脑图见 `DOP-C02_交互复习脑图.html`。



---

## 一、总体完成情况




| 指标 | 数值 | 说明 |
|---|---:|---|
| 题库总题数 | 477 | 当前练习顺序全部完成 |
| 已作答 / 已检查 | **477 / 477** | 未作答 0 |
| 答对 | **241** | 正确率 **50.5%**（241/477） |
| 答错 | **236** | 其中旧错题 132 道仍错，新完成 205 题中再错 104 道 |
| 本次新完成（第 273–477 题） | **205** | 101 对 / 104 错 |
| 标记题 | **84** | 其中答错 22 道、答对 62 道 |
| 知识点覆盖 | 91/91 | 91 个有题目的知识点全部覆盖；另有 5 个知识点题库无题 |



---

## 二、分领域完成情况




| 领域 | 总题数 | 答对 | 答错 | 正确率 | 标记 |
|---|---:|---:|---:|---:|---:|
| 01_SDLC自动化 | 118 | 62 | 56 | 52.5% | 18 |
| 02_配置管理与IaC | 57 | 26 | 31 | 45.6% | 9 |
| 03_弹性云方案 | 81 | 45 | 36 | 55.6% | 16 |
| 04_监控与日志 | 55 | 31 | 24 | 56.4% | 3 |
| 05_事件响应 | 67 | 30 | 37 | 44.8% | 12 |
| 06_安全与合规 | 99 | 47 | 52 | 47.5% | 26 |



---

## 三、本次新增完成情况（第 273–477 题，205 题）




- 正确 **101** 题，错误 **104** 题；新增错误题号：
  - Q1、Q6、Q7、Q9、Q11、Q24、Q28、Q40、Q41、Q44、Q45、Q48、Q50、Q51、Q53、Q54、Q70、Q71、Q88、Q92、Q95、Q102、Q105、Q109、Q110、Q113、Q127、Q129、Q136、Q138、Q140、Q153、Q165、Q171、Q173、Q179、Q180、Q181、Q196、Q197、Q201、Q206、Q208、Q216、Q222、Q223、Q224、Q226、Q229、Q241、Q245、Q249、Q251、Q259、Q264、Q267、Q268、Q269、Q278、Q286、Q296、Q297、Q299、Q301、Q303、Q310、Q313、Q318、Q334、Q336、Q337、Q344、Q351、Q354、Q361、Q362、Q365、Q366、Q368、Q369、Q370、Q371、Q378、Q381、Q389、Q394、Q398、Q402、Q403、Q409、Q417、Q418、Q426、Q428、Q431、Q445、Q455、Q458、Q459、Q461、Q462、Q466、Q473、Q477

# Part 2 · 冲刺计划与考试策略



---

## 剩余三天冲刺计划（2027-01-01 至 2027-01-04）




> 本计划按 2027-01-01 全部完成后的最新状态重写；原始 2026-12-29 六天计划保留在 `archive/Part 2（冲刺计划）`。

### 当前状态
- 477/477 题全部完成：答对 241、答错 236，正确率 50.5%，标记 84。
- 新增错题 104 道（2026-12-29 之后新完成的 205 题中 101 对 / 104 错）；旧错题 132 道仍在错题集中。
- 领域正确率：事件响应 44.8%、配置管理与 IaC 45.6%、安全与合规 47.5% 是三个最薄弱领域；SDLC 52.5%、弹性云 55.6%、监控 56.4%。

### Day 1（1 月 1 日）：消灭新增 104 错题
- 逐题遮住解析重做本手册 Part 4.2 的 104 道新增错题；每题口述正确项为什么对、你的错项为什么不满足题干。
- 重点记忆 Part 4 的“违背基本事实点”：不存在的服务/API/配置项/条件键，以及 AWS 实际行为相反的说法。
- 晚上把仍答错 2 次以上的题列入“顽固题”。

### Day 2（1 月 2 日）：旧 132 错题与 84 标记题
- 重做 Part 4.3 的旧 132 错题，重点看 IAM 最小权限、S3 复制、CodePipeline/CodeDeploy、Config/SSM/CloudFormation。
- 回看 84 道标记题（22 道答错、62 道答对），对答对但不确定的题按错题标准复核理由。
- 用 30 秒决策树复述：SCP / Config / SSM / CloudFormation 各解决什么问题。

### Day 3（1 月 3 日）：限时模考 / 回忆 / 早睡
- 选 75 题限时 180 分钟做最后一次模考（优先覆盖安全与合规、事件响应、配置/IaC）；不查资料。
- 只复盘模考错题和顽固题，不再开新题；看 Part 6 脑图与 Part 1 最新统计。
- 22:00 前睡觉，准备证件、网络、电源与考试环境。

### 考试当天（1 月 4 日）
- 先做有把握的题；不确定的题标记后跳，第二遍集中处理；全部作答不留空。
- 多选题核对选择数量；看到 NOT / EXCEPT / LEAST / MOST 先圈出；排除“all/always/never/绝对化”选项。

# Part 3 · 核心知识与设计背景



---

## 3.1 四件套：Systems Manager / AWS Config / SCP / CloudFormation




### Systems Manager / AWS Config / SCP / CloudFormation：用人话讲清四个服务

> 这版按“先讲场景和原因，再给判断表”重写。读完你应当能不看资料回答：**为什么阻止创建用 SCP/Hooks、发现不合规用 Config、修资源要调 SSM Automation、给机器打补丁用 SSM、用模板建资源用 CloudFormation？**

---

#### 1. 先用一个故事串起来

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

#### 2. 逐个讲清：每个服务为什么这样设计

#### 2.1 AWS Organizations SCP：组织级“权限天花板”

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

#### 2.2 AWS Config：资源“体检记录仪”，不是门禁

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

#### 2.3 AWS Systems Manager (SSM)：去机器内部“干活”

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

#### 2.4 AWS CloudFormation：按模板把资源“长出来”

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

#### 3. AWS Control Tower：它又是来解决什么问题的？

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

#### 4. 最容易混的两两对比

#### 4.1 SCP vs IAM 身份策略 vs 权限边界 vs 资源策略 vs 信任策略

| 工具 | 管什么 | 能授予权限吗 | 能限制权限吗 | 典型题 |
|---|---|---|---|---|
| **IAM identity policy** | 用户/组/角色能做什么 | ✅ | 可写 Deny（只限该实体） | 给 Lambda 角色读 S3 |
| **Resource policy** | 谁能访问某个资源（S3/KMS/Lambda/API GW） | ✅（可跨账户/服务） | 可 Deny | S3 桶策略、API GW 资源策略、Lambda 允许 S3/Config invoke |
| **Trust policy** | 谁能 AssumeRole 这个角色 | 间接允许 assume | 限制 assume 主体 | 应用账户角色信任服务账户 pipeline role |
| **Permissions boundary** | 单个 IAM 用户/角色的身份策略上限 | ❌ 不授予 | ✅ 上限 | 限制角色最大权限；**不阻止别人改角色** |
| **SCP** | 组织/OU/账户内所有 IAM 主体的上限 | ❌ 不授予 | ✅ 组织级上限 | 限制 Region、强制加密、保护基线 |
| **Session policy** | 一次临时会话的上限 | ❌ | ✅ 收窄会话 | AssumeRole 临时更小权限 |

**求值顺序的核心**：显式 Deny 永远优先；SCP/边界/会话策略只做减法；身份策略/资源策略提供 Allow 来源。跨账户 AssumeRole 要同时检查：调用方有 `sts:AssumeRole`、目标角色 trust 信任调用方、目标角色 identity 有动作权限、资源桶/KMS policy 也允许。

#### 4.2 SSM vs Config

| 问题 | 选 SSM | 选 AWS Config |
|---|---|---|
| 在 EC2/on-prem 上装补丁、跑命令 | ✅ Patch Manager/Run Command | ❌ |
| 检测 S3 桶是否公开、EBS 是否加密、SG 是否开放 22 | ❌ | ✅ Config rule |
| 收集节点当前已安装应用清单 | ✅ Inventory | ❌ |
| 保存资源配置历史/合规评估/7 年留存 | ❌（Inventory 不是合规历史） | ✅ |
| 自动修复不合规资源 | 作为 **remediation 执行体**（Automation） | ✅ 规则发现 → remediation 调 SSM |

#### 4.3 Config vs SCP vs CloudFormation Hooks

| 需求 | 选谁 |
|---|---|
| 阻止任何人（控制台/CLI）调用某 API | **SCP** |
| 阻止经过 CloudFormation 的不合规资源创建 | **CloudFormation Hooks/Guard** |
| 资源已存在，检测是否合规并保留历史 | **AWS Config** |
| 发现不合规后自动修复 | Config **remediation** → SSM Automation |
| 给 EC2/on-prem 打补丁/执行命令 | **Systems Manager** |
| 按模板创建/更新资源、跨账户部署 | **CloudFormation / StackSets** |

#### 4.4 Config vs CloudTrail vs EventBridge vs Security Hub

- **CloudTrail**：谁在什么时候调用了什么 API（审计）。
- **AWS Config**：资源配置状态、历史和合规。
- **EventBridge**：根据事件路由到 Lambda/SNS/Step Functions/SSM。
- **Security Hub**：聚合 GuardDuty/Inspector/Macie/Config findings 并按标准评分；不是检测源。
- **GuardDuty**：威胁检测；**Inspector**：漏洞扫描；**Macie**：S3 敏感数据发现；**Firewall Manager**：组织级 WAF/SG 策略。

---

#### 5. 题干关键词 → 30 秒判断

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

#### 6. 安全与治理六件套：Trusted Advisor / Inspector / Macie / GuardDuty / Guardrail / CloudTrail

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

#### 7. 用题目验证理解（先遮住答案说理由）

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

*配套：`Part 4.1（高频错误复盘）`（读懂版）、`Part 3.7（AWS 设计背景与文档索引）`、`Part 3.3（服务关联图谱）`、`Part 3.2（IAM 策略速查）`、`Part 4.3（旧 132 错题逐题解析）`。*



---

## 3.2 多账户、AssumeRole 与 IAM 策略




### 管理账户、服务账户、应用账户与 AssumeRole（读懂版）

> 这版先讲“为什么要分账户、谁信任谁”的故事，再给 trust policy、CLI 和常见题型。看完应能回答：**谁是管理账户？谁是共享服务账户？谁是应用账户？跨账户部署时该在哪边配置信任？**

#### 0. 先看一个公司场景

一家公司有 300 个 AWS 账户，大致分成三类：

1. **管理账户（Management Account）**：公司组织（AWS Organizations）的管理入口，负责建账户、分 OU、SCP 根策略、账单、注册安全服务的委派管理员。它权限最大，**不跑业务**；SCP 也**不限制管理账户**，避免管理员把自己锁死。
2. **服务账户（共享服务/工具账户，Shared Services / Tooling Account）**：放 CI/CD（CodePipeline、CodeBuild）、制品（S3 artifact bucket、ECR、CodeArtifact）、共享网络/日志工具。它自己不运行业务；部署时去“借用”应用账户的角色。
3. **应用账户（Application / Workload Account）**：真正跑业务的账户，按 dev/test/prod 或团队放在不同 OU 里；里面创建部署角色和业务资源。

另外经常还会拆出 **日志归档账户（Log Archive）**、**安全审计账户（Security Tooling，常做 GuardDuty/Security Hub/Config 委派管理员）**、**网络账户**。它们不是 DOP 题里每道都出现，但理解“账户隔离”很关键。

**为什么要分账户？** AWS 账户是强隔离边界（配额、账单、权限爆炸半径、审计）。生产一个账号、测试一个账号、工具一个账号，出事故不会一锅端；但跨账户就需要 **AssumeRole**。

#### 0.1 Control Tower 与这三类账户的关系
- Control Tower 的管理账户就是 Organizations 管理账户；**不要放业务负载**。
- 启用 Control Tower 时建立 **Log Archive** 和 **Audit/Security** 账户：一个集中收 CloudTrail/Config 日志，另一个常作为 GuardDuty/Security Hub 的委派管理员；业务在 Workload OU 的 Application 账户里。
- Control Tower 会在成员账户创建基线角色（如 `AWSControlTowerExecution`，信任 Control Tower 管理账户）用于纳管和基线；日常部署不要依赖它，仍应使用自建部署角色 + 流水线 AssumeRole。
- 反例：应用账户角色 trust 应该信任集中 DevOps 账户的调用角色（不是让中央角色信任应用账户）；Q125 的 EKS 跨账户部署同理，同时还要把角色 ARN 配到应用账户 EKS 权限。

---

#### 1. 先纠正一个术语：service account 有三种含义

考试里 “service account” 不是 Organizations 的正式账户类型，要按上下文区分：

1. **账户级的共享服务/工具账户**：上面说的 Service/Shared Services account。它的角色通过 `sts:AssumeRole` 去应用账户部署（Q29、Q125、Q121）。
2. **IAM 服务角色（service role / service-linked role）**：不是账户，是给 AWS 服务用的 IAM Role，例如 CodeBuild service role、Lambda execution role、CloudFormation service role；名称 `AWSServiceRoleFor...` 的是服务关联角色。信任主体通常是 `codebuild.amazonaws.com`、`lambda.amazonaws.com` 这类服务。
3. **Kubernetes ServiceAccount**：Pod 在 K8s 集群里的身份，不是 AWS 账户；通过 **IRSA**（OIDC）或 **EKS Pod Identity** 映射到 IAM Role，获得临时 AWS 凭证。Pod Identity 需 EKS Pod Identity Agent + EKS Auth API；IRSA 需 OIDC provider + trust policy 的 `:sub` 条件（`system:serviceaccount:<namespace>:<sa>`）。

---

#### 2. AssumeRole 到底谁要配什么？

假设：

- 服务账户 `111111111111`，流水线角色 `CodePipelineServiceRole`；
- 应用账户 `222222222222`，部署角色 `AppDeployRole`。

流水线要部署到应用账户，必须同时满足 3 个条件：

1. **应用账户的 AppDeployRole 信任服务账户的 CodePipelineServiceRole**（trust policy 写在**被代入的角色**所在账户）；
2. **服务账户的调用方有 `sts:AssumeRole` 权限**（identity policy 允许 assume 目标 role ARN）；
3. **AppDeployRole 自己的 identity policy 允许部署动作**（CloudFormation/ECS/EKS/S3 读等）。

#### Trust policy 示例（放在应用账户的 AppDeployRole 上）

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "AWS": "arn:aws:iam::111111111111:role/CodePipelineServiceRole"
    },
    "Action": "sts:AssumeRole",
    "Condition": {
      "StringEquals": { "aws:PrincipalOrgID": "o-xxxxxxxxxx" }
    }
  }]
}
```

> 注意：trust policy 只回答“谁能扮演我”，**不决定扮演后能做什么**；能做什么看 AppDeployRole 的权限策略。

#### 调用方权限示例（放在服务账户的流水线角色上）

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "sts:AssumeRole",
    "Resource": "arn:aws:iam::222222222222:role/AppDeployRole"
  }]
}
```

#### CLI 手动验证

```bash
aws sts assume-role \
  --role-arn arn:aws:iam::222222222222:role/AppDeployRole \
  --role-session-name deploy-test
```

成功后会返回 `AccessKeyId / SecretAccessKey / SessionToken` 临时凭证；CloudTrail 中身份显示为 `arn:aws:sts::222222222222:assumed-role/AppDeployRole/deploy-test`。也可以写进 `~/.aws/config` 的 `role_arn` + `source_profile` 切换 profile。

---

#### 3. 四种常见跨账户场景（按故事理解）

#### 场景 A：集中 DevOps 账户的 CodePipeline 部署到应用账户
- 应用账户建部署角色，trust 信任集中流水线角色；
- 流水线动作指定目标角色 `RoleArn`；
- 还要检查：制品桶 policy 允许目标角色读；KMS key policy 允许目标角色 `kms:Decrypt`（**必须 customer managed KMS key**，AWS managed key 的 key policy 不能改、不能跨账户共享，Q121）；
- 如果部署到 EKS，还要在应用账户把部署角色 ARN 配到 EKS access entry/aws-auth（Q125）。

#### 场景 B：Lambda 搬到专用账户后仍要创建 Organizations 新账户
Organizations 的 `CreateAccount` 权限在**管理账户**。所以：
1. 在管理账户建一个有 `organizations:CreateAccount` 的角色；
2. 让它信任专用账户的 Lambda execution role；
3. Lambda 代码里执行 `sts:AssumeRole` 扮演管理账户这个角色（Q247）。

不是在专用账户开个 delegated administration 就能创建账户；方向是“新账户的 Lambda → 管理账户受信角色”。

#### 场景 C：开发者没有资源权限，但要用 CloudFormation 部署
- 建一个 **CloudFormation service role**，信任 `cloudformation.amazonaws.com`，权限只给模板需要的资源动作；
- 开发者角色有 `cloudformation:CreateStack/UpdateStack` + **`iam:PassRole`** 把 service role ARN 传给 CloudFormation；
- 不是给开发者 `AdministratorAccess`，也不是直接 `cloudformation:*`（Q61）。

`iam:PassRole` 和 `sts:AssumeRole` 不同：前者是“允许把角色交给 AWS 服务用”，后者是“我自己借用角色身份”。

#### 场景 D：第三方监控 SaaS 读取你的账户指标
- 创建一个只读角色，trust policy principal 是第三方 AWS 账户/角色，并加 **ExternalId** 条件防止 confused deputy；
- 第三方用自己的身份 `sts:AssumeRole` 进来；权限策略只给需要的读权限。

---

#### 4. 相关概念：SCP / 权限边界 / 资源策略 / 信任策略（用一句话区分）

- **信任策略**：写在被代入角色上，**谁能 AssumeRole 我**（不决定 assume 后做什么）。
- **身份策略**：给用户/角色，**它能做什么**。
- **资源策略**：挂在资源上（S3 桶、KMS key、Lambda、ECR repo、API Gateway），**谁能访问这个资源**；很多跨账户资源（S3/KMS）需要资源策略 + 身份侧允许配合。
- **权限边界**：挂在单个 IAM 用户/角色上，**限制该实体身份策略的最大权限**，不授予权限；它**不能阻止别人修改该角色**（Q26 的坑）。
- **SCP**：挂在 Organizations root/OU/账户，只限制成员账户 IAM 主体，不授予权限；**管理账户不受限**；不能挂 IAM 用户/组/角色。

完整对比见 `Part 3.2（IAM 策略速查）`。

---

#### 5. 跨账户流水线/部署的检查清单（考试排错顺序）

1. **调用方 identity policy** 有没有 `sts:AssumeRole`？
2. **目标角色 trust policy** 是否信任调用方 principal（注意方向：trust 在目标账户）？
3. **目标角色权限策略** 是否允许部署动作（CloudFormation/ECS/EKS 等）？
4. **制品桶 policy** 是否允许目标角色 `s3:GetObject`？
5. **KMS key policy** 是否允许目标角色 `kms:Decrypt`（且必须是 customer managed key）？
6. **SCP / 权限边界** 是否拦截？
7. **EKS/ECS 等资源端** 是否把角色 ARN 加入 access entry/aws-auth/任务权限？
8. **Q464 特例**：pipeline 在 Account A，artifact 由 B 产出、C 消费——artifact 不能直接从 B 给 C，必须在 pipeline account A 增加中间动作消费并重新发布。

---

#### 6. 高频易错点（对应错题）

| 错误想法 | 正确逻辑 | 错题 |
|---|---|---|
| trust policy 写在调用方账户 | trust 写在被代入角色账户；调用方要有 `sts:AssumeRole` | Q29、Q125 |
| 应用账户角色信任集中 DevOps 账户，却说成反向 | 应用账户角色信任 DevOps 账户的调用角色 | Q125 |
| Lambda 在专用账户就能创建 Organizations 账户 | 在管理账户建受信角色，Lambda 去 AssumeRole | Q247 |
| 给被保护角色加权限边界，阻止别人改它 | 权限边界只限制该角色自己的权限，不阻止别人改；保护角色用 SCP Deny | Q26 |
| CloudFormation 要给开发者全部资源权限 | service role 持资源权限，开发者只需 `iam:PassRole` | Q61 |
| 跨账户 CFN 用默认 `aws/s3` KMS key 即可 | 托管 key 的 key policy 不能改，要用 CMK + key policy 授权目标角色 | Q121 |
| 跨账户 artifact 直接 B→C | 要先经 pipeline account A 重新发布 | Q464 |
| 只检查角色权限，忘了资源策略 | S3/KMS/ECR 等还看资源策略/key policy | Q121、Q239 |
| K8s ServiceAccount 当 AWS 账户 | 它是 K8s 身份，通过 IRSA/Pod Identity 获得 IAM 角色凭证 | Q319、Q298 |

---

#### 7. 一张纸速记

1. **管理账户**：建组织/OU/SCP/账单/委派管理员；不受 SCP 限制；不放业务。
2. **服务账户**：放 CI/CD/制品/共享网络；通过 `sts:AssumeRole` 去应用账户部署。
3. **应用账户**：跑业务；部署角色 trust 信任服务账户调用角色。
4. **AssumeRole 三方条件**：调用方 `sts:AssumeRole` + 目标 trust policy 信任 + 目标角色权限。
5. **跨账户流水线四件套**：目标角色 trust/权限 + 制品桶 policy + CMK key policy。
6. **CFN service role** + `iam:PassRole`：服务角色持有资源权限，调用者只负责传角色。
7. **Organizations CreateAccount**：管理账户的受信角色。
8. **SCP/权限边界**：只限权不授权；SCP 是组织级，权限边界是单个实体上限；都不解决“角色信任”。
9. **Kubernetes ServiceAccount**：IRSA 需 OIDC provider + `:sub` 条件；Pod Identity 需 EKS Auth API + Agent add-on。

---

#### 8. AWS 官方文档

- [Organizations 管理账户最佳实践](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)
- [访问成员账户 / OrganizationAccountAccessRole](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)
- [IAM 跨账户角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [IAM roles 概念](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)
- [iam:PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)
- [CodePipeline 跨账户](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)
- [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)
- [EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)

*配套：`Part 3.2（IAM 策略速查）`、`Part 3.3（服务关联图谱）`、`Part 4.3（旧 132 错题逐题解析）`。*

---

### IAM 策略、权限边界、资源策略、信任策略速查：到底谁限制谁？

> 这页专门解决“权限边界（permissions boundary）、IAM policy、resource policy、trust policy、SCP、session policy 到底有什么区别”的混乱。先看类比，再看表，最后看求值公式和错题。

#### 0. 一张生活化类比

| 概念 | 类比 | 回答的问题 |
|---|---|---|
| **IAM identity policy（身份策略）** | 员工岗位授权书 | “这个员工/角色**可以做什么动作**？” |
| **Resource policy（资源策略）** | 某个房间/保险柜的门禁名单 | “**谁可以访问这个资源**？”（可跨账户/匿名） |
| **Trust policy（角色信任策略）** | 角色“允许谁借用我”的授权书 | “**谁可以 AssumeRole 代入这个角色**？”（不决定代入后能做什么） |
| **Permissions boundary（权限边界）** | 给员工/角色加的“最大权限天花板” | “即使岗位授权书写了很多，**最多只能做到这些**” |
| **SCP** | 整个公司/部门的“总闸/法务上限” | “这个 OU/账户里的所有人**最高不能超过这个范围**” |
| **Session policy（会话策略）** | 临时任务的“临时限额” | “这次 AssumeRole 临时会话**最多只能用这些**” |
| **iam:PassRole** | 允许把一张工牌交给 AWS 服务 | “允许你把某角色**传给** EC2/Lambda/CloudFormation 使用” |
| **sts:AssumeRole** | 允许借用另一个身份 | “允许你**代入**另一个角色拿临时凭证” |

---

#### 1. 六种策略/限制对象总表

| 类型 | 挂在哪 | 作用是授予还是限制 | 典型用途 | 不代表什么 |
|---|---|---|---|---|
| **Identity-based policy** | IAM 用户 / 组 / 角色 | 授予该主体权限 | 给角色授予 S3 读、EC2 启动权限 | 不能定义“谁能 assume 这个角色” |
| **Resource-based policy** | 资源本身（S3 桶、KMS key、Lambda、SQS/SNS、ECR repo、API Gateway 等） | 授予对资源的访问（可含 Deny） | 桶策略允许跨账户读；Lambda resource policy 允许 S3/Config 调用；KMS key policy 允许角色解密 | 不等于角色身份策略；很多服务跨账户要资源策略 + 身份策略/信任策略配合 |
| **Role trust policy** | IAM 角色（属于 resource-based policy 的特殊形式） | 只定义**谁能 AssumeRole** | 应用账户角色信任服务账户 CodePipeline role；信任 `codebuild.amazonaws.com`、`lambda.amazonaws.com` | **不定义** assume 后能做什么；assume 后要看角色的 identity policy |
| **Permissions boundary** | IAM 用户/角色（不能挂组） | **只限制**，不授予 | 给角色设最大权限上限，防止权限扩散 | 不能阻止别人修改这个角色；不是 SCP，不覆盖整个账户 |
| **SCP** | Organizations root / OU / member account | **只限制**，不授予；每层 Allow 求交集 | 限制 Region、强制加密条件、保护基线资源、allow-list 服务 | 不授予权限；管理账户不受限；不能挂 IAM 用户/组/角色 |
| **Session policy** | AssumeRole / GetFederationToken 临时会话 | **只限制**临时会话上限 | 给一次性会话更小权限 | 不能超出角色 identity policy 来授权 |

---

#### 2. 求值逻辑：显式 Deny 永远最大

#### 2.1 同账户 IAM 主体

对于同账户用户/角色请求：

```text
最终允许 = 通过以下各层的交集（都必须允许，且没有任何一层显式 Deny）
  1. SCP（如果账户属于 Organizations 成员账户）
  2. 调用方的 identity-based policy
  3. permissions boundary（如果附在用户/角色上）
  4. session policy（如果是 AssumeRole 会话且传了 session policy）
  5. 资源策略/身份策略授予：action 被 identity policy 或 resource policy 允许
```

简化口诀：

> **显式 Deny 一票否决；权限边界/SCP/session policy 只扣减、不增加；身份策略和资源策略提供 Allow 来源。**

#### 2.2 跨账户访问

典型跨账户请求（例如服务账户要访问应用账户资源）：

1. **调用方账户**：调用者 identity policy 必须允许 `sts:AssumeRole`（或直接访问资源）；
2. **目标角色 trust policy**：允许调用方 principal AssumeRole；
3. **目标角色 identity policy**：决定 AssumeRole 后能做什么；
4. **目标资源策略**：S3 桶 policy / KMS key policy / ECR repo policy 等若涉及资源访问，也要允许；
5. 两边账户的 **SCP** 和调用方边界不得阻止。

> 所以跨账户失败时按这个顺序查：**trust policy → 调用方 sts:AssumeRole → 目标角色权限 → 资源策略/KMS key policy → SCP/权限边界**。

#### 2.3 权限边界 vs 资源策略的一个细节

- 权限边界限制的是**身份策略（identity-based policies）**能授予的最大权限；身份策略与权限边界取交集。
- 同账户的 **resource-based policy** 若直接授权给 IAM 用户 ARN，可以绕过身份策略/权限边界中的隐式拒绝（但显式 Deny 仍优先；对角色 ARN/角色会话还有细节差异，见 [AWS 文档](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)）。
- 考试中最常考的不是这个细节，而是：**权限边界只限制被附加的实体，不能阻止其他主体修改该角色（Q26 的坑）**。

---

#### 3. 用具体场景判断该用哪个

| 题干场景 | 用什么 | 为什么 |
|---|---|---|
| “给这个 Lambda 读取 S3 的权限” | Lambda execution role 的 **identity policy** | 服务角色身份策略授予读 S3 |
| “S3 桶只允许某账户角色读取” | S3 **bucket policy**（resource policy） | 资源策略定义谁可访问桶 |
| “S3 要允许公网 IP 段访问” | S3 **bucket policy** + 条件 | 资源策略管资源级访问 |
| “允许 S3 服务调用 Lambda” | Lambda **resource policy** 允许 `s3.amazonaws.com` invoke | 目标资源授权 S3 调用（Q302 同型） |
| “允许 Config 自定义规则调用 Lambda” | Lambda **resource policy** 允许 `config.amazonaws.com` invoke | Q228 |
| “应用账户角色允许流水线账户角色代入来部署” | 应用账户角色的 **trust policy** 信任服务账户 pipeline role；服务账户身份策略允许 `sts:AssumeRole` | 角色代入是双方授权 |
| “角色被谁 AssumeRole” | **trust policy** | 只管“谁能借用角色” |
| “限制某角色最大权限，防止被越权使用” | 给该角色附 **permissions boundary** | 身份策略 ∩ 边界 |
| “服务角色只能做模板资源操作，开发者只负责部署” | **CloudFormation service role** + 开发者 `iam:PassRole` | 服务角色承担资源权限；PassRole 允许传角色 |
| “整个组织禁止在非美区域创建资源” | **SCP**（root/OU/account） | 组织级最大权限限制，不可被账户管理员绕过 |
| “保护审计角色不被其他管理员修改” | **SCP Deny** 修改动作 + 可信管理员条件 | 权限边界挂到被保护角色上不能阻止别人改它（Q26） |
| “一次性临时任务只给更小权限” | **session policy** | 仅限制本次 AssumeRole 会话 |
| “CodePipeline 跨账户部署失败” | 检查目标角色 trust、目标角色权限、制品桶 policy、KMS key policy | 四层缺一不可（Q121） |
| “EKS Pod 访问 S3” | Pod Identity 或 IRSA 映射到 IAM role 的 identity policy | 不是给节点角色过宽权限 |

---

#### 4. 关系流程图

```mermaid
flowchart TD
    U[请求主体: IAM 用户/角色/角色会话]
    U --> SCP{SCP 允许?}
    SCP -->|否/显式Deny| DENY[拒绝 AccessDenied]
    SCP -->|是| ID{Identity policy + 权限边界 + Session policy<br/>交集允许?}
    ID -->|否| RES{Resource policy 直接允许?}
    ID -->|是| ALLOW[允许]
    RES -->|是且无显式Deny| ALLOW
    RES -->|否| DENY
    ROLE[跨账户 AssumeRole]
    ROLE --> CALLER[调用方 identity policy 允许 sts:AssumeRole]
    ROLE --> TRUST[目标角色 trust policy 信任调用方]
    CALLER --> TARGET[代入后: 目标角色 identity policy + 资源策略 + 目标账户 SCP]
    TRUST --> TARGET
```

---

#### 5. 高频陷阱（对照你的错题）

1. **把 SCP 当授权**：SCP 只限制最大权限，Allow 不等于给权限；还需要 IAM/资源策略允许（Q186）。
2. **SCP 挂到 IAM 用户/组/角色**：不行，只能挂 root/OU/account；管理账户不受 SCP 限制（Q184/Q186）。
3. **用 permissions boundary 保护角色不被别人改**：权限边界限制的是该角色自己能做什么，不阻止其他管理员 `iam:UpdateRole/DeleteRole`（Q26 错选 D）。
4. **trust policy 方向写反**：trust 写在**被代入角色**（目标账户）；不是写在调用方账户（Q29、Q125）。
5. **忘记调用方 `sts:AssumeRole` 权限**：trust policy 对了，调用方没有 sts:AssumeRole 也不行。
6. **忘记 `iam:PassRole`**：开发者有权调 CloudFormation，但没 PassRole 不能把 service role 传给 CloudFormation（Q61）。
7. **以为资源策略不需要身份策略**：跨账户 S3/KMS 等通常需要资源策略 + 身份侧允许；KMS 还需 key policy（Q121、Q239）。
8. **API Gateway 用安全组限制**：API Gateway REST API 限制 VPC 用 **resource policy**（Q331）；认证调用方用 IAM auth + SigV4 签名（Q233）。
9. **权限边界当账户级上限**：只有 SCP 是账户/OU 级；permissions boundary 是单个 IAM 实体上限。
10. **把 IAM role 和 Kubernetes ServiceAccount 混为一谈**：ServiceAccount 不是 AWS 身份，需通过 IRSA/Pod Identity 映射到 IAM role（Q298/Q319）。

---

#### 6. 一句话总结

> **Identity policy 授权“你能做什么”；resource policy 授权“谁能用这个资源”；trust policy 授权“谁能扮演这个角色”；permissions boundary/SCP/session policy 只设上限不授予；显式 Deny 永远最大。**

#### 7. AWS 官方文档

- [IAM 策略求值逻辑](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [Permissions boundaries（含 resource-based policy 交互细节）](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)
- [跨账户 IAM 角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [IAM roles 概念](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)
- [iam:PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)
- [SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)
- [IAM Principal 元素](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html)

---

*配套：`Part 3.1（四件套对比）`、`Part 3.2（多账户与 AssumeRole）`、`Part 3.3（服务关联图谱）`、`Part 4.3（旧 132 错题逐题解析）`。*



---

## 3.3 AWS 服务关联关系与常见配置图谱




### AWS DOP-C02 服务关联关系与常见配置图谱（读懂版）

> 这版先给每条链路讲一个“业务故事/要解决的问题”，再看流程图和配置。考试里很多题不是选单个服务，而是选**服务之间怎么连接**；先把链路想明白，再记配置。

#### 0. 读图前先记住三句话

1. **账户边界用 Organizations/Control Tower 管**（谁能做什么、账户基线）。
2. **身份边界用 IAM/AssumeRole 管**（谁扮演谁、权限给到哪个角色）。
3. **资源边界用资源策略/KMS/网络控制**（S3/KMS/Lambda/VPC/ECR 各自的门禁）。

---

#### 1. Organizations + Control Tower：多账户怎么“开局”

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

#### 2. 管理账户 / 服务账户 / 应用账户与 AssumeRole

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

更多细节见 `Part 3.2（多账户与 AssumeRole）`。

---

#### 3. 安全检测、合规与自动响应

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

#### 4. Systems Manager 节点运维链路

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

#### 5. CI/CD、制品与镜像构建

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

#### 6. S3 容灾与数据保护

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

#### 7. 监控、日志与事件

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

#### 8. 网络、私有访问与 PrivateLink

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

#### 9. 常见配置目标 → 服务组合速查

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

#### 10. 关系型选择题的 12 个常见陷阱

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

*配套：`Part 3.2（多账户与 AssumeRole）`、`Part 3.1（四件套对比）`、`Part 3.7（AWS 设计背景与文档索引）`、`Part 3.4（概念答疑）`。*



---

## 3.4 DOP 概念答疑速查




### DOP-C02 概念答疑速查（按主题整理）

> 本页汇总常见混淆概念，按“身份与账户、日志监控与事件、容器与 Serverless、存储与备份、CI/CD 与制品、Patch/网络/EKS 默认配置”分组。每个问题给出一句话结论 + 考试判断点。

---

#### 一、身份、账户与安全服务

#### 1. Amazon Cognito 是什么？
面向**客户应用**的身份平台，分两部分：
- **User Pools（用户池）**：注册/登录、MFA、OIDC/OAuth2 token、社交/SAML 联合登录；API Gateway 可用 Cognito User Pool 做认证授权器。
- **Identity Pools（身份池）**：用已登录身份换取**临时 AWS 凭证**（STS）访问 AWS 资源。
> 区别：**IAM Identity Center** 是给企业内部员工/运维人员做跨 AWS 账户 SSO；**Cognito** 面向外部客户应用；Cognito 不是 AWS Organizations 账户，也不是 IAM 角色。

#### 2. 什么是服务账户（service account）？
三种语境：
1. **共享服务/工具账户（shared services / tooling account）**：组织里放 CI/CD、制品库、共享网络的成员账户，通过 `sts:AssumeRole` 部署到应用账户；
2. **IAM 服务角色 / 服务关联角色**：如 CodeBuild service role、Lambda execution role、CloudFormation service role；不是 AWS 账户；
3. **Kubernetes ServiceAccount**：Pod 在集群里的身份，通过 IRSA（OIDC）或 EKS Pod Identity 映射到 IAM Role；不是 AWS 账户。

#### 3. Delegated administrator 是什么？
Organizations **管理账户**把某个 AWS 服务的组织级日常管理**委派**给一个成员账户（例如安全工具账户）：
- 常见支持：GuardDuty、Security Hub、Firewall Manager、AWS Config、IAM Access Analyzer、IAM Identity Center、CloudFormation StackSets 等；
- 管理账户只负责**注册委派管理员**，日常运营在委派账户完成，便于分离职责与最小权限；
- 委派管理员不是“组织管理员”，只获得该服务的委派管理权限。

#### 4. AWSSSOMemberAccountAdministrator vs AWSSSODirectoryAdministrator
IAM Identity Center 的两个 AWS 托管策略：
- **AWSSSODirectoryAdministrator**：管理 Identity Center 的**目录/用户/组**（directory 级管理）。
- **AWSSSOMemberAccountAdministrator**：在**成员账户**中管理 Identity Center 相关配置（如创建/分配 permission sets、成员账户授权），更符合“IAM 团队只管理成员账户权限集、不碰管理账户”的最小权限要求（Q270 选它，不选 DirectoryAdministrator）。

---

#### 二、日志、监控与事件

#### 5. CloudWatch Logs Subscription Filter vs Metric Filter
| 类型 | 作用 | 目的地/输出 |
|---|---|---|
| **Metric Filter（度量筛选器）** | 在日志事件中匹配模式，提取数值生成 **CloudWatch 自定义指标** | 指标 → Alarm/Dashboard；**不转发原始日志** |
| **Subscription Filter（订阅筛选器）** | 把匹配的**日志事件流**转发到下游处理 | Lambda / Kinesis Data Streams / Firehose / OpenSearch |

一句话：**Metric Filter 日志 → 指标；Subscription Filter 日志 → 下游消费者**。

#### 6. CloudTrail 和 CloudWatch Logs 都“收日志”，区别是什么？
- **CloudTrail**：**AWS API 调用审计**——谁在何时、从哪里、对什么资源做了什么；管理事件默认记录，数据事件（S3 对象、Lambda 调用等）要手动开启且额外计费；可投递 S3/CloudWatch Logs，Event history 90 天。
- **CloudWatch Logs**：**运维日志与指标平台**——收应用/系统/Lambda/VPC 等日志，支持 Logs Insights、metric filter、subscription filter、alarm；不负责完整 API 审计。
> CloudTrail 可以把审计日志“送到”CloudWatch Logs，但两者解决的问题不同：**API 审计 vs 运行日志监控**。

#### 7. CloudWatch Metric Streams 和 Logs Subscription Filter 什么区别？
- **Metric Streams**：把 **CloudWatch 指标**近实时流式发送到 Firehose/S3/第三方；按 namespace/metric 过滤，可自动包含新增指标。
- **Logs Subscription Filter**：把 **CloudWatch Logs 日志事件**实时转发到 Lambda/Kinesis/Firehose/OpenSearch。
> **指标 vs 日志**，不是替代关系；Q341 要“收集性能/自定义指标并转换后存 S3”选 Metric Stream + Firehose + Lambda。

#### 8. CloudWatch Synthetics Canary 是什么？
- 按计划运行的**合成监控脚本**（Node.js/Python），模拟真实用户旅程、API 调用、页面加载；
- 输出可用性/延迟/截图/日志等，可配 CloudWatch alarm；
- 用于主动探活、部署后验证新版本（Q416 失败可触发 ECS 回滚）；
- 不是 ALB health check（只探单目标 HTTP/TCP），也不是 X-Ray 追踪。

#### 9. Config Aggregator 是干什么的？
- AWS Config **多账户、多区域配置与合规数据的集中聚合视图**；
- 在聚合账户/区域中查看各来源账户的资源配置、合规结果、规则统计；
- 只读聚合，**不采集原始日志**（不是 CloudTrail/CloudWatch 日志汇聚），也**不执行修复**；修复仍由 Config remediation/SSM Automation 完成。
- 组织聚合器可由委派管理员管理。

#### 10. EventBridge DLQ 是什么？
- 给 EventBridge 规则目标配置的**死信队列**：目标调用失败且重试耗尽后，把事件送入 SQS 队列，便于后续排查/重放；
- **只支持 SQS standard 队列**，不支持 FIFO；队列需允许 EventBridge 写入（队列策略）；
- 排查为什么规则没命中，可额外把 **CloudWatch Logs log group** 设为目标查看事件（Q237 两件套：SQS standard DLQ + Logs target）。

#### 11. AWS Health 和 Trusted Advisor 区别？
- **AWS Health**：AWS **服务健康事件/账户事件与计划维护通知**（如 EC2 scheduled maintenance），可通过 EventBridge 接收（Q123）。
- **Trusted Advisor**：账户**最佳实践检查**（成本、性能、安全、容错、服务配额、运营卓越）；服务配额快满用它（Q182）；可用 Support API 刷新检查并通过 EventBridge 事件自动化。
- 两者都不是应用指标监控（CloudWatch）或威胁检测（GuardDuty）。

#### 12. Device Farm 干什么的？
AWS Device Farm：在**真实移动设备/浏览器**上测试 Android/iOS/Web 应用的托管服务（自动化/手动测试、视频/日志/性能报告）。在 EventBridge 事件路由题里通常是干扰项（Q237）。

#### 13. Lambda 的 15 分钟限制是怎么回事？
- Lambda 单次调用**最大执行时间 15 分钟（900 秒）**，默认超时 3 秒；
- 超过 15 分钟的批处理/长任务不能直接放 Lambda，改用 Step Functions 编排、ECS/Fargate、EC2、AWS Glue（Q471 的 10–30 分钟 Python 批处理选 Glue Python Shell）、AWS Batch 等。

---

#### 三、容器、可观测性与 Serverless

#### 14. CloudWatch Agent 的 StatefulSet / Sidecar 是做什么的？
- **StatefulSet**：Kubernetes 给**有状态应用**用的控制器（稳定的 Pod 名、顺序、持久卷）；**不是**节点级监控代理的正确形态。题中把 CloudWatch agent 部署为 StatefulSet 是干扰项（Q298）。
- **Sidecar**：与业务容器在同一个 Pod 内运行的旁路容器：
  - **CloudWatch agent sidecar**：抓取应用本地端口指标（如 JVM 9404）和日志 → CloudWatch（Q282）；
  - **ADOT sidecar**：在同 Pod 内接收/采集 OpenTelemetry 指标、追踪、日志 → CloudWatch/X-Ray/Managed Prometheus。
- 节点级采集（每个节点一份）通常用 **DaemonSet**；Fargate 场景用 sidecar/受支持的 collector 方式。

#### 15. ADOT Collector DaemonSet、IRSA 分别干什么？
- **ADOT Collector**（AWS Distro for OpenTelemetry）：采集/处理 OpenTelemetry 指标、追踪、日志并发送到 CloudWatch、X-Ray、Managed Prometheus 等；部署为 **DaemonSet** 时在每个节点运行一份，负责节点/Pod 级遥测。
- **IRSA（IAM Roles for Service Accounts）**：把 Kubernetes **ServiceAccount** 映射到 **IAM Role**：EKS 配置 **OIDC provider**，IAM role 的 trust policy 用 `:sub` 条件限定命名空间/ServiceAccount；Pod 用 WebIdentity token 换临时 AWS 凭证。Q298 的 IRSA 方案需要 OIDC provider + 最小权限 `CloudWatchAgentServerPolicy`。
- 对比 **Pod Identity**：不需要每集群 OIDC provider，但需要 EKS Pod Identity Agent add-on + EKS Auth API 可达。

#### 16. CloudWatch Agent Sidecar / ADOT Sidecar 什么场景用？
应用跑在 ECS/EKS/Fargate、需要从**同一个 Pod/任务内部**采集应用指标或日志，又不想在每个节点装 agent 时用 sidecar。典型：Q282 的 Fargate JVM 指标从 9404 端口采集，用 CloudWatch agent sidecar 或 ADOT sidecar + target tracking/step scaling。

#### 17. HPA vs VPA（Vertical Pod Autoscaler）
- **HPA（Horizontal Pod Autoscaler）**：调**Pod 副本数**（横向扩缩），依据 CPU/内存/自定义指标。
- **VPA（Vertical Pod Autoscaler）**：调 **Pod 的 CPU/内存 requests/limits**（纵向扩缩），必要时重建 Pod；适合 requests 设置不合理导致 HPA 误判的场景（Q162 新应用部署即扩到最大 Pod 无流量 → VPA）。
- **Cluster Autoscaler**：调**节点数**（节点容量不够时加节点）；三者层次不同。

#### 18. SQS 的两种队列：Standard vs FIFO
| 特性 | Standard | FIFO |
|---|---|---|
| 投递语义 | 至少一次（可能重复） | 恰好一次（去重） |
| 顺序 | 尽力而为，不保证顺序 | 按 Message Group ID 严格有序 |
| 吞吐 | 近乎无限 | 低于 Standard（可通过批处理提升） |
| 去重 | 无内置去重 | 5 分钟去重间隔（DeduplicationId / content-based） |
| 典型用途 | 高吞吐解耦、可接受重复/乱序 | 订单/金融等必须顺序与去重的场景 |

> EventBridge DLQ 只支持 **Standard**，不支持 FIFO（Q237 的坑）。

#### 19. Kinesis Enhanced Fan-Out、ParallelizationFactor、ReportBatchItemFailures
- **Enhanced Fan-Out（EFO）**：给每个注册消费者**专用 2 MiB/s 每分片吞吐**（SubscribeToShard 推送），延迟更低；共享模式是多个消费者共享每分片 2 MiB/s 轮询。
- **ParallelizationFactor**：Lambda Kinesis event source mapping 参数，允许每个分片同时处理多个批次（最多 10），提高并发/降低积压延迟（Q217）。
- **ReportBatchItemFailures**：Lambda 可返回失败消息 ID/序列号列表，只重试失败项，避免整批重试导致重复；用于 SQS、Kinesis、DynamoDB Streams 等 event source mapping（Q168）。

#### 20. awsfirelens 是什么？
- ECS 任务的 **FireLens 日志驱动**：用 Fluent Bit/Fluentd 作为日志路由 sidecar/容器，把任务日志转发到 CloudWatch Logs、S3、Firehose、OpenSearch 或第三方；
- `awsfirelens` 是任务定义里的 `logDriver`，需配 Fluent Bit 配置（来源、匹配、目标）。
- 对比 `awslogs`：直接发 CloudWatch Logs；Q478 选 `awslogs` → CloudWatch Logs subscription filter → Firehose → S3 的组合（不是 awsfirelens）。

---

#### 四、存储、备份与数据保护

#### 21. AWS Backup 是什么？
- 托管**集中备份服务**：用备份计划/规则按标签/资源纳管 EBS、EC2、RDS、Aurora、DynamoDB、EFS、S3、FSx 等；
- 恢复点存放在 **Backup Vault**，支持跨区域/跨账户复制、生命周期、审计；
- **Vault Lock**（Governance/Compliance 模式）防删除/防改保留期；
- 支持 Restore Testing 定期验证恢复；
- 跨账户复制需目标账户 vault access policy 允许源账户 + KMS key policy 授权（Q271），不是 S3 复制替代品。

#### 22. FSx for NetApp ONTAP 的技术和业务目的？
- **技术**：AWS 托管的 NetApp ONTAP 文件系统，支持 **SMB（Windows）+ NFS（Linux）+ iSCSI** 多协议；提供 Snapshot、SnapMirror 跨区域复制、FlexClone、去重/压缩、加密等企业 NAS 功能。
- **业务目的**：把依赖 NetApp 功能/多协议共享存储的本地 Windows/Linux 应用**低改造迁移上云**；用 **SnapMirror** 做跨区域 DR 复制（Q266 需要 SMB+NFS 共享存储 + pilot light 灾备 → FSx for ONTAP）。

#### 23. S3 Batch Operations 能做什么？有对应 single operations 吗？
- **批量操作**：基于 manifest 对海量对象执行：复制（Copy）、批量复制（Batch Replication）、恢复归档、修改 Storage Class、加标签/ACL、Object Lock 保留/法律保留、**调用 Lambda** 执行自定义操作等；需要 IAM role + 完成报告。
- **没有单独的“single operations”来批量执行**；单个对象操作就是普通 S3 API/控制台（PutObject/CopyObject/DeleteObject/PutObjectTagging/RestoreObject 等）。Batch Operations 是为“按清单对大量对象批量、可追踪、可重试”设计（Q219/Q213/Q479）。
- 存量对象复制、失败复制重试、批量删除重复（通过 Lambda）都用它。

#### 24. S3 流水线“通用制品”是什么？制品桶策略是什么？
- **通用制品（artifact）**：CodePipeline/CodeBuild 在阶段间传递的文件/压缩包，例如源码 zip、构建输出 jar/war、测试报告、CloudFormation 模板、Lambda 部署包、`imagedefinitions.json` 等；放在 S3 artifact bucket。区别于 **CodeArtifact 的包依赖**和 **ECR 的容器镜像**。
- **制品桶策略**：S3 bucket policy，允许流水线服务角色/跨账户目标角色读/写制品；跨账户还必须配 **customer managed KMS key policy** 允许解密（Q121）。

---

#### 五、CI/CD、制品仓库与容器镜像

#### 25. CodePipeline 的 QUEUED / PARALLEL / SUPERSEDED 三种执行模式
| 模式 | 行为 | 适用场景 |
|---|---|---|
| **QUEUED** | 当前执行结束后再顺序执行新请求，排队不丢失 | 主分支生产发布，必须等前一次测试/部署完成（Q410） |
| **PARALLEL** | 多个执行同时运行 | PR 验证，希望快速反馈（Q410） |
| **SUPERSEDED** | 新执行开始时，取消（supersede）正在运行的旧执行 | 快速迭代只关心最新一次构建/PR 结果；不适合必须完成的发布 |

#### 26. CodeArtifact 的 Domain 是什么？
- CodeArtifact 的**顶层管理容器**：多个 repositories 属于同一个 domain，共享 KMS 密钥、域名/资源策略和包空间规则；
- 可跨账户共享 domain/repository（domain policy 或 repository policy）；
- Q262：在共享服务账户建 **domain**，各团队在自己账户建 repository，共享仓做 upstream；
- 对下游：domain 是组织内包管理的治理边界。

#### 27. Repository policy + Package origin controls 是什么？
- **Repository policy**：CodeArtifact 仓库的资源策略，控制**跨账户**谁可以读/发布该仓库的包。
- **Package origin controls**：控制包**从哪里进入仓库**的三个开关（ALLOW/BLOCK）：
  - `PUBLISH`：是否允许直接发布新包；
  - `EXTERNAL_UPSTREAM`：是否允许从公共外部仓库引入；
  - `INTERNAL_UPSTREAM`：是否允许从内部上游仓库引入。
- 目的：防依赖混淆/供应链污染；Q468 要求只从本地 on-prem 仓库获得包 → `EXTERNAL_UPSTREAM=BLOCK`、`INTERNAL_UPSTREAM=ALLOW`、`PUBLISH=ALLOW`。

#### 28. ECR enhanced scanning vs basic scanning
| | Basic scanning | Enhanced scanning |
|---|---|---|
| 引擎 | ECR 基础扫描 | Amazon Inspector |
| 触发 | 推送镜像时扫描 | 推送时 + 持续/定期重新扫描 |
| 范围 | OS 软件包（基础 CVE） | OS + 编程语言包/依赖，漏洞信息更丰富 |
| 场景 | 简单按推送扫描 | 要求定期持续扫描、详细漏洞报告（Q312） |

#### 29. Patch Manager 的 BaselineOverride 是什么意思？
- Patch baseline 规定“批准/拒绝哪些补丁、按 OS 分类”。
- `AWS-RunPatchBaseline` 文档支持 `BaselineOverride` 参数：执行补丁扫描/安装时，**临时用一个自定义 patch baseline 覆盖默认基线**。
- Q333：自定义基线可以同时包含**默认 OS 仓库 + 公司自定义仓库**；运行时用 `BaselineOverride` 指定它，不必维护两个基线来回切换。

---

#### 六、EKS 默认配置与其他常见 AWS 默认值

#### 30. EKS 的 172.17.0.0/16 是什么？还有类似默认配置吗？
- Q396 的 **`172.17.0.0/16`** 是 EKS 节点上 Docker/CNI 本地网络默认网段；**VPC 子网不能与它重叠**，否则节点加入集群失败（NodeCreationFailure）。
- 另一个常考默认值：EKS **Kubernetes Service ClusterIP 网段**，如果创建集群时未指定 `serviceIpv4Cidr`，AWS 会分配 **`10.100.0.0/16` 或 `172.20.0.0/16`** 之一（创建后不可改，且不能与 VPC/连接网络重叠）。
- EKS 的 Pod 使用 **VPC CNI** 时直接从 VPC 子网分配 IP，**没有固定的 Pod CIDR**；安全组/子网 IP 数量会限制可调度 Pod 数。
- 其他常考默认值：
  - EKS 控制面日志（API/audit/authenticator/controllerManager/scheduler）默认**关闭**，需手动开启；
  - EKS API endpoint 默认**公网可访问**，需配置私有访问/限制 CIDR；
  - EKS Pod Identity Agent 需**额外安装 add-on**；IRSA 需创建 OIDC provider；
  - CoreDNS、kube-proxy、VPC CNI 默认作为 add-on 安装；EBS CSI driver 在新版集群通常需自行安装；
  - S3 新桶：默认阻止公共访问、SSE-S3 默认加密、Bucket owner enforced（ACL 禁用），版本控制默认关闭；
  - EC2：basic monitoring 默认 5 分钟（detailed 1 分钟需开），默认安全组默认仅允许同组自访问，终止保护默认关闭；
  - CloudTrail：管理事件默认记录、数据事件默认不开且额外计费，Event history 90 天，日志完整性校验默认关闭；
  - CloudWatch Logs 默认永不过期；SQS 默认 visibility timeout 30 秒、消息保留默认 4 天（最大 14 天）；
  - Lambda 默认超时 3 秒（最大 15 分钟）、默认内存 128 MB；异步调用默认重试 2 次；
  - Organizations 默认给 root 附 `FullAWSAccess` SCP；新账户自动有 `OrganizationAccountAccessRole`；
  - ECR 默认关闭推送时扫描；CodePipeline/Config/GuardDuty/Security Hub 等需要显式启用；Config recorder 默认未开启。
- 记忆方法：**“默认关闭/需手动开启”**的多是：CloudTrail data events、EKS control plane logging、EKS private endpoint、EBS CSI、ECR scan on push、Config recorder、VPC Flow Logs、detailed monitoring。**“默认自带”**的多是：S3 BPA/SSE-S3、Organizations FullAWSAccess、新账户 OrganizationAccountAccessRole、VPC CNI/kube-proxy/CoreDNS。

---

#### 七、术语补充与缩写解释（针对 StatefulSet / ADOT / IRSA / ONTAP / KMS / CNI 等）

#### 31. StatefulSet、DaemonSet、Deployment、Sidecar 到底什么区别？
Kubernetes 里“谁负责管 Pod”的不同控制器/模式：

| 名称 | 作用 | 类比 | 典型用途 |
|---|---|---|---|
| **Deployment** | 管理无状态 Pod 的副本数、滚动更新 | 一排可互换的客服 | Web 前端、无状态 API |
| **StatefulSet** | 给**有状态应用**管理 Pod：稳定的 Pod 名称（如 `db-0`、`db-1`）、固定顺序启停、每个 Pod 独立持久卷（PVC） | 有编号、有固定储物柜的座位 | 数据库、Kafka、ZooKeeper、Elasticsearch |
| **DaemonSet** | 保证**每个节点（worker node）上运行一份 Pod** | 每台服务器装一个监控探头 | 节点级监控 agent、日志收集器、CNI、kube-proxy |
| **Sidecar（边车）** | 和业务容器放在**同一个 Pod** 里一起运行的辅助容器；共享网络（localhost）和卷 | 每个业务员配一个随身助手 | 应用指标采集、日志转发、Envoy/ADOT/CloudWatch agent sidecar |

- **“节点”是什么**：EKS 集群里的 **worker node**，即运行 Pod 的 EC2 实例（或受支持的节点环境）。DaemonSet 的“每个节点一个”指每台 EC2 worker node 上跑一个 agent Pod，用来采集该节点上的所有 Pod/主机指标；不是每个业务 Pod 一个。
- **为什么监控 agent 不用 StatefulSet**：监控 agent 不需要 `agent-0/agent-1` 的稳定身份和独立持久卷，而是希望**每个节点都覆盖**；用 StatefulSet 不能保证每节点覆盖，也不适合。Q298 的 A 选项错误。
- **Sidecar 什么时候用**：想让采集器和业务 Pod **同生共死、按业务副本数扩缩**，并从应用本地端口抓指标时用 sidecar（Q282 的 CloudWatch agent sidecar / ADOT sidecar）。

#### 32. ADOT 是什么的缩写？
- **ADOT = AWS Distro for OpenTelemetry**，AWS 支持的 OpenTelemetry 发行版。
- **OpenTelemetry（OTel）** 是开源可观测性标准/框架，统一采集 **Metrics（指标）、Traces（追踪）、Logs（日志）**。
- **ADOT Collector** 是 OpenTelemetry Collector 的 AWS 发行版：接收/抓取遥测数据，处理（过滤/批处理）后发到 CloudWatch、X-Ray、Amazon Managed Prometheus、S3 等。
- **ADOT sidecar**：Collector 作为 business Pod 的 sidecar 运行，只服务这个 Pod；**ADOT Collector DaemonSet**：Collector 部署为 DaemonSet，**每个节点一份**，服务该节点上所有 Pod/主机指标。

#### 33. IRSA、HPA、VPA 分别是什么缩写？
| 缩写 | 英文全称 | 中文 | 作用 |
|---|---|---|---|
| **IRSA** | **IAM Roles for Service Accounts** | 服务账户的 IAM 角色 | 把 Kubernetes **ServiceAccount** 绑定到 IAM Role：EKS 用 OIDC provider + trust policy（`:sub` 限定命名空间/ServiceAccount），Pod 用 WebIdentity token 换取临时 AWS 凭证 |
| **HPA** | **Horizontal Pod Autoscaler** | 水平 Pod 自动扩缩容 | 根据 CPU/内存/自定义指标调整 **Pod 副本数** |
| **VPA** | **Vertical Pod Autoscaler** | 垂直 Pod 自动扩缩容 | 根据历史/实时用量调整 Pod 的 **CPU/memory requests/limits**（可能重启 Pod） |

补充：
- 与 IRSA 对比的是 **EKS Pod Identity**：用 Pod Identity Agent + EKS Auth API 发凭证，不需要每集群 OIDC provider。
- 与 HPA/VPA 对比的是 **Cluster Autoscaler**：调整 **节点数量**（节点容量不够时扩容节点）。

#### 34. awsfirelens 的 Fluent Bit / Fluentd 是什么？awsfirelens 是 log driver 吗？
- **Fluentd**（Ruby 编写）和 **Fluent Bit**（C 编写、轻量）都是开源**日志收集/转发器**：从输入采集日志，做解析/过滤/格式化后发到多个目的地（CloudWatch Logs、S3、Firehose、OpenSearch、第三方）。
- **awsfirelens 是 ECS/Fargate 任务定义里的一个 log driver 名称**（`logDriver: "awsfirelens"`）：
  - 它让 ECS 把容器日志交给同任务里的 **FireLens 日志路由器容器**（Fluent Bit 或 Fluentd）；
  - 该路由器再根据配置（`firelensConfiguration` + Fluent Bit 配置）把日志发到 CloudWatch Logs/S3/Firehose/OpenSearch 等；
  - **awsfirelens 不是 Fluent Bit 本身**，它是 ECS 与 FireLens 路由容器之间的日志驱动接口。
- 对比 `awslogs` driver：直接把日志发到 CloudWatch Logs。

#### 35. NetApp ONTAP 是 NetBIOS 协议吗？ONTAP 是什么缩写？NetApp 是什么？
- **NetApp**：一家企业级存储厂商（NetApp, Inc.）的公司名。
- **ONTAP**：NetApp 的**存储操作系统/数据管理软件**（早期叫 Data ONTAP）。历史缩写是 **Open Network Technology for Appliance Products**（现代 NetApp 通常直接把它当产品名使用，不再强调缩写）。
- 它支持多种协议：**SMB/CIFS（Windows 文件共享）**、**NFS（Linux 文件共享）**、iSCSI、FC/NVMe 等；还提供 Snapshot、SnapMirror 复制、FlexClone、去重压缩等。
- **不是 NetBIOS**：NetBIOS 是早期 Windows 局域网名称/会话协议，常与 SMB 一起出现；ONTAP 是存储操作系统，和 NetBIOS 不是一回事。
- **AWS 上的产品**：**Amazon FSx for NetApp ONTAP**，把 ONTAP 能力托管到 AWS，适合需要 SMB+NFS 多协议共享存储、SnapMirror 跨区 DR 的企业应用（Q266）。

#### 36. 为什么跨账户要用 customer managed KMS key policy？不能用 AWS managed key 或 S3 managed key 吗？
分三种加密方式：

| 加密方式 | 密钥谁管理 | 跨账户控制的限制 |
|---|---|---|
| **SSE-S3**（S3 managed key） | S3 内部托管（AES-256），没有 KMS key policy | 无法通过 KMS key policy 做跨账户授权；跨账户访问只能靠 S3 bucket policy，且无法自定义 KMS 权限/审计/轮换 |
| **SSE-KMS + AWS managed key**（如 `aws/s3`） | AWS 管理密钥策略；**不能修改 key policy**，不能跨账户共享 | 跨账户角色拿不到 `kms:Decrypt` 授权；无法满足跨账户制品加密/解密 |
| **SSE-KMS + customer managed key（CMK）** | 客户管理 key policy、权限、轮换 | 可以在 key policy 中允许**目标账户角色**执行 `kms:Decrypt`，配合 bucket policy 实现跨账户读取（Q121） |

所以：
- **S3 managed key / SSE-S3** 没有可编辑的 KMS key policy，不能按“跨账户角色”精细授权；
- **AWS managed KMS key**（`aws/s3`、`aws/ebs` 等）的 key policy 由 AWS 管理、不能改，也不能跨账户共享；
- 需要**跨账户加密/解密**（如 CodePipeline 制品、跨账户 S3/KMS、EBS/RDS）时必须创建 **customer managed KMS key**，在 key policy 里显式授权目标账户/角色 `kms:Decrypt`/`kms:GenerateDataKey`，同时调用方 IAM 策略也要允许这些 KMS 动作；S3 侧还要 bucket policy 允许 S3 读取。

#### 37. OS 包基础 CVE、OS 仓库是什么？
- **CVE = Common Vulnerabilities and Exposures**：公开的漏洞编号（如 `CVE-2024-xxxxx`），记录已公开的安全漏洞。
- **OS 包（OS package）**：操作系统发行版提供的软件包，如 Amazon Linux 的 RPM 包、Ubuntu 的 deb 包（openssl、glibc、kernel 等）。
- **基础 CVE 扫描（basic scanning）**：按已安装 OS 包的版本匹配已知 CVE 漏洞库，检查操作系统层的已知漏洞；ECR Basic scanning 主要针对 OS 包，推送时扫描一次。
- **OS 仓库（OS repository）**：操作系统软件包源/仓库（如 Amazon Linux 的 yum repo、Ubuntu apt repo、RHEL Satellite repo）。
  - Patch Manager 的 **Patch Baseline** 从配置的 OS 仓库中选择/批准补丁；
  - 企业也可以有自己的**自定义补丁仓库**（内部应用补丁），并与默认 OS 仓库一起放进一个自定义 baseline（Q333）；
  - `BaselineOverride` 是运行时指定使用哪份自定义基线。

#### 38. VPC CNI 的 CNI 是什么？
- **CNI = Container Network Interface**：Kubernetes/CNCF 定义的容器网络插件接口标准。
- **Amazon VPC CNI plugin**：EKS 默认网络插件，为每个 Pod 从 VPC 子网分配一个**真实 VPC IP**（通过 ENI 辅助 IP），使 Pod 像 VPC 内资源一样直接使用 VPC 路由、安全组、VPC 流日志。
- 因此：
  - Pod IP 来自 VPC 子网，子网 IP 数量/实例 ENI 与 IP 限额会影响**节点可运行 Pod 数**；
  - 节点需要能访问 EC2 API 来给 ENI 分配 IP（节点 IAM role 权限）；
  - 这也是为什么“VPC 子网与节点本地 `172.17.0.0/16` 重叠”会导致 EKS 节点加入异常（Q396）。

#### 39. Pod Identity Agent add-on、EBS CSI add-on、Config Recorder 是什么？
- **EKS Pod Identity Agent add-on**：运行在 EKS 节点上的 DaemonSet/附加组件，提供本地凭证端点；Pod 的 SDK 向它请求凭证，Agent 通过 **EKS Auth API** 使用 Pod Identity association 换取 IAM Role 临时凭证。使用 Pod Identity 必须安装它，且节点能访问 EKS Auth API。
- **EBS CSI add-on（Amazon EBS CSI driver）**：EKS 的 CSI 存储驱动附加组件（Container Storage Interface，容器存储接口），负责动态创建/挂载/卸载 EBS 卷，让 PVC/PV 能使用 EBS；没有它，EBS 卷不能作为 Kubernetes 持久卷正常使用。
- **AWS Config Recorder（配置记录器）**：AWS Config 的核心组件，负责监控账户中支持资源类型的配置变化、收集配置项和关系、形成配置历史；**默认未开启**，需要按账户/区域启用并指定 IAM role。

#### 40. SQS 的 visibility timeout 是什么意思？
- 消费者从 SQS 收到消息后，消息进入 **in-flight** 状态，在 **visibility timeout（可见性超时）** 期间**其他消费者看不到这条消息**，防止重复处理；
- 默认 30 秒，最大 12 小时；
- 如果消费者在超时前没删除消息（处理失败/崩溃/太慢），超时后消息重新变为可见，可能被重新投递；
- 处理完成后要 `DeleteMessage`；处理时间长的任务需要延长 visibility timeout 或使用 `ChangeMessageVisibility` 心跳续期；
- 注意：**不是**消息保留期（message retention period，默认 4 天，最大 14 天）。

#### 41. EC2 basic monitoring 5 分钟 / detailed monitoring 1 分钟是数据频度吗？
- **是的**，指 CloudWatch 接收 EC2 **内置指标**的采样/发布间隔（数据粒度）：
  - **Basic monitoring**：免费，默认 **5 分钟**一个数据点；
  - **Detailed monitoring**：付费开启，**1 分钟**一个数据点，告警响应更快。
- 注意：
  - 这不包括内存、磁盘使用率等 OS 级指标，那些需要安装 **CloudWatch agent** 采集自定义指标；
  - 自定义指标可以用 `PutMetricData` 按秒级/分钟级发送；
  - 与 EC2 状态检查（status check）和 CloudWatch alarm 的 `Period` 是两个概念：采集频度是原始数据点间隔，alarm 的 Period 是统计窗口。

---

*来源参考：[NetApp ONTAP 概念](https://docs.netapp.com/us-en/ontap/pdfs/sidebar/Learn_about_ONTAP.pdf)、[EKS Kubernetes Network Config](https://docs.aws.amazon.com/eks/latest/APIReference/API_KubernetesNetworkConfigResponse.html)、[IAM 策略求值](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)。*

---

#### 八、三个细节补充：OIDC `:sub`、HPA 为什么会扩到最大、FireLens 路由容器

#### 42. IRSA trust policy 里的 `:sub` 是什么缩写？
- `:sub` 是 OIDC / JWT token 里的 **subject（主体标识）** 声明（claim），不是 subscribe 或 subtract。
- 一个 OIDC token 常见声明：
  - `iss` = issuer（签发者，EKS 集群 OIDC provider URL）
  - `aud` = audience（受众，IRSA 里是 `sts.amazonaws.com`）
  - **`sub` = subject**：这个 token 代表的身份标识。IRSA 投影的 Kubernetes ServiceAccount token 中，`sub` 的值形如：
    `system:serviceaccount:<namespace>:<service-account-name>`
- Trust policy 中条件：
  ```json
  "Condition": {
    "StringEquals": {
      "oidc.eks.<region>.amazonaws.com/id/<cluster-id>:sub":
        "system:serviceaccount:default:my-sa",
      "oidc.eks.<region>.amazonaws.com/id/<cluster-id>:aud":
        "sts.amazonaws.com"
    }
  }
  ```
  作用：只有这个命名空间/这个 ServiceAccount 签发的 token 才能 AssumeRole 到该 IAM Role，避免集群里其他 ServiceAccount 冒用该角色。

#### 43. 为什么 `requests` 设置过低会导致 HPA 一部署就扩到最大？
HPA 计算副本数的核心公式（以 CPU 利用率为例）：

```text
期望副本数 = ceil(当前副本数 × 当前指标值 / 期望指标值)
CPU 利用率 = 实际 CPU 使用量 / Pod 的 CPU requests
```

HPA 默认目标通常是“平均 CPU 利用率 80%”，注意**分母是 Pod 的 CPU requests，不是 limits，也不是节点总 CPU**。

- 假设 Pod 的 `requests.cpu = 10m`（0.01 核），但应用启动时实际用 CPU 50m：
  - 利用率 = 50m / 10m = **500%**；
  - 目标 80%；
  - 期望副本数 = ceil(当前副本数 × 500% / 80%) ≈ 当前 × 6.25；
  - 连续计算后很快撞到 `maxReplicas`，**看起来一部署就扩到最大**。
- 即使没有用户流量，应用启动/JVM预热/初始化也可能消耗一些 CPU；requests 太低会把这种正常消耗放大成几百个百分点利用率。
- **VPA** 的作用是根据历史/实时用量调整 requests/limits，使 requests 更贴近真实需求；正确设置 requests 后，HPA 的利用率才有意义，不会因分母过小误扩。

#### 44. FireLens 路由容器是什么？
- 在 ECS/Fargate 任务定义里，除了业务容器，再添加一个 **FireLens 容器**（通常用 AWS for Fluent Bit 镜像，或 Fluentd 镜像），并给它配置 `firelensConfiguration`。
- 业务容器的日志驱动设为 `awsfirelens`，ECS 会把业务容器的 stdout/stderr 交给这个同任务内的 FireLens 容器。
- FireLens 容器负责：解析日志、过滤、批量缓冲，再路由到 CloudWatch Logs、S3、Firehose、OpenSearch、第三方日志平台；因此称为 **日志路由器（log router）**。
- 它和业务容器运行在同一个 ECS 任务里（共享网络/卷），需要由 task IAM role 具备目标日志服务的写入权限；与 `awslogs` 直接写 CloudWatch Logs 相比，它支持更灵活的多目的地/自定义解析。

---

*来源：[EKS IRSA / OIDC 文档](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)、[Kubernetes HPA 算法](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)、[AWS FireLens](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html)。*

---

#### 九、补充：投影 Token 与 Kubernetes requests / limits

#### 45. “投影 token”是什么？为什么叫“投影”？英文是什么？
- 英文常写 **projected token**，完整叫 **projected service account token**（也写作 bound service account token / projected volume token）。
- Kubernetes 的 **Projected Volume（投射卷）** 可以把多个来源（ConfigMap、Secret、Downward API、ServiceAccountToken）**动态投射（挂载）**到 Pod 的文件系统里。
- IRSA 使用的就是 **ServiceAccountTokenProjection**：
  - kubelet 通过 Kubernetes TokenRequest API 为 Pod 申请一个 **短期、指定受众（audience）** 的 JWT token；
  - 这个 token 被写入 Pod 内的文件（例如 `/var/run/secrets/eks.amazonaws.com/serviceaccount/token`，或默认 ServiceAccount token 路径），而不是长期存放在 Secret 里；
  - token 有过期时间，kubelet 会自动续期/刷新。
- **为什么叫“投影”**：它不是 Pod 自己生成的静态文件，而是 Kubernetes 控制面/kubelet 把“外部身份令牌”以**动态挂载视图**的形式投射进 Pod，像把外部数据投影到 Pod 的卷里。类似投影卷也能把 ConfigMap/Secret 的当前内容投射成文件。
- IRSA 流程：Pod 启动 → 读取投影 token 文件 → 调 `sts:AssumeRoleWithWebIdentity`（带 token 和 role ARN）→ STS 校验 OIDC issuer、`aud`、`sub` → 返回临时 AWS 凭证。这里 token 的 `sub` 就是 `system:serviceaccount:<namespace>:<sa>`。

#### 46. requests / limits 分别代表什么业务或技术指标？
它们不是业务 KPI（如 QPS、延迟），而是 Kubernetes 的**容器资源声明参数**（CPU、内存等）：

| 参数 | 含义 | 技术作用 | 设置依据 |
|---|---|---|---|
| **requests** | 容器**申请/保证**的资源量（调度预留） | 调度器按节点可分配资源决定 Pod 放哪台节点；CPU request 是 CPU 份额/HPA 利用率的分母；内存 request 影响调度和 QoS | 按应用**稳态/正常**资源需求设（如平均 CPU、工作集内存）；不是峰值 |
| **limits** | 容器**最多可以使用**的上限 | 硬上限：CPU 超限被节流（throttle）；内存超限会被 OOMKilled | 按可接受峰值 + 余量设，或 requests=limits 获得 Guaranteed QoS |

- **CPU**：`requests.cpu: 200m` = 0.2 vCPU，`limits.cpu: 1` = 最多 1 vCPU；HPA 的 CPU 利用率 = 实际使用 / requests，所以 requests 过低会让 HPA 利用率被放大（见第 43 节），requests 过高则浪费调度容量。
- **内存**：`requests.memory: 256Mi` 是调度预留，`limits.memory: 512Mi` 是 OOM 硬上限；内存不是可压缩资源，超 limits 会直接杀容器。
- **怎么定**：看监控中的 CPU 使用率、内存 working set（CloudWatch Container Insights、Prometheus、Metrics Server）或让 **VPA** 给出推荐值；再结合压测/峰值设置 limits。requests/limits 属于容量规划参数，间接影响成本、稳定性和延迟，但不是业务指标本身。



---

## 3.5 知识库 96 考点全覆盖检查与缺口补全




### 知识库 96 个知识点 × 复习强化覆盖全检
> 全量检查 `知识库拆分/01–06` 的 **96 个知识点**（每个领域 16 个），逐条核对 `复习强化/` 中全部 Markdown 文档（01–13）是否对其核心机制有说明；不是抽检。
>
> 判定标准：
> - ✅ **已说明**：有专门段落/流程讲解核心机制，能支撑做题判断；
> - 🟡 **部分说明**：只在错题解析、速查表、脑图或某个子点中出现，核心知识点未系统展开；
> - ❌ **未说明**：几乎没有解释（仅出现名称或只在题目选项里出现）。

> **补充说明**：10 个未说明和 38 个部分说明的知识点，已按“问题→机制→判断→易错”的脉络完整补充到 `Part 3.5（缺口补全精讲）` / `.html`。



#### 一、总览
| 状态 | 数量 | 占比 |
|---|---:|---:|
| ✅ 已说明 | 48 | 50.0% |
| 🟡 部分说明 | 38 | 39.6% |
| ❌ 未说明 | 10 | 10.4% |

**结论：96 个知识点里，48 个已说明、38 个仅部分说明、10 个未说明。** 10 个完全未说明的知识点是必须补的缺口；38 个部分说明的可以先补最关键的子知识点。

#### 二、96 个知识点逐条全检表

#### 01_SDLC自动化（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | CodePipeline 流水线编排 | ✅ 已说明 | 01/02/07/10/13：编排与执行分工、执行模式、阶段动作/runOrder、跨账户 | Manual Approval/Chatbot/Input Transformer 细节略少 |
| 2 | CodeBuild 构建与测试自动化 | ✅ 已说明 | 02/03/07/10/13：buildspec、构建/测试、ECR 登录、KMS 加密、service role | reports、VPC 配置、privilegedMode 细节未展开 |
| 3 | CodeDeploy 部署与生命周期钩子 | ✅ 已说明 | 02/07/10/13：AppSpec hooks、标签组 OR/AND、部署配置、回滚 | 无重大缺口 |
| 4 | CodeDeploy 与 Auto Scaling 组集成 | 🟡 部分说明 | 01/02/07 + 06 Q152 仅讲“发布中扩容拿上次成功修订” | 缺 launch/termination lifecycle hook、ASG 扩缩挂起、蓝绿复制组、Instance Refresh 细节 |
| 5 | 流水线自动化测试分层 | 🟡 部分说明 | 11/06 Q364 + 01 讲负载测试/CodeBuild 门禁 | 缺单元/集成/验收/UI/SAST/DAST、退出码、reports、覆盖率门禁 |
| 6 | 蓝绿金丝雀滚动与全量部署 | ✅ 已说明 | 01/02/07/10/13：蓝绿/滚动/金丝雀/全量、切 ALB target group、回滚 | Linear/流量权重细节可补 |
| 7 | 可变与不可变部署模式 | ❌ 未说明 | 只在 03 的“无题目知识点清单”出现名称 | 缺就地 vs 不可变、Golden AMI、Instance Refresh、MinHealthyPercentage/Checkpoint、状态外置、EFS/ElastiCache |
| 8 | Elastic Beanstalk 部署策略 | ❌ 未说明 | 只在 Q364/06 作为错误选项提到 Elastic Beanstalk | 缺 All at once/Rolling/Rolling additional batch/Immutable/Traffic Splitting/Swap URL/.ebextensions |
| 9 | ECS 部署控制器与断路器 | 🟡 部分说明 | 06 Q452 + 03/07 讲 CodeDeploy ECS 蓝绿 canary | 缺 minimumHealthyPercent/maximumPercent、deployment circuit breaker、native blue/green、告警回滚细节 |
| 10 | SAM 与 Lambda 别名渐进部署 | 🟡 部分说明 | 06 Q256 + 03 讲 CodeUri/sam deploy | 缺 Lambda version/alias/weighted routing/AutoPublishAlias/DeploymentPreference/Before-Allow-Traffic hooks/回滚 |
| 11 | CodeArtifact 制品仓库 | ✅ 已说明 | 02/07/10/13：domain/repo/upstream、repo policy、package origin controls、token | 无重大缺口 |
| 12 | Amazon ECR 容器镜像仓库 | ✅ 已说明 | 02/07/10/13：pull-through cache、basic/enhanced scanning、repo policy、endpoint | 生命周期策略/不可变标签细节略少 |
| 13 | Git 分支策略与 Trunk-based 开发 | ✅ 已说明 | 03 详细 + 01/02：main/testing/feature/PR、PARALLEL/QUEUED | Feature flag/GitFlow/语义化版本细节略少 |
| 14 | 源码仓库与 CodeConnections 集成 | 🟡 部分说明 | 03/11/06 Q16/Q69/Q106 讲 EventBridge 触发与分支保护 | 缺 CodeConnections Connection/Host/Full Clone/触发器过滤/审批规则模板/PR 构建细节 |
| 15 | 跨账户流水线与审批门禁 | ✅ 已说明 | 09/10/12/02/06 Q121/Q464：跨账户角色、制品桶、KMS、审批 | 无重大缺口 |
| 16 | 基础设施变更流水线与回滚 | 🟡 部分说明 | 02/06 Q58 讲 change set+Manual Approval | 缺 CAPABILITY_IAM/CAPABILITY_NAMED_IAM、ContinueUpdateRollback、UPDATE_ROLLBACK_FAILED、模板/制品版本 |

#### 02_配置管理与IaC（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | CloudFormation 模板与栈 | ✅ 已说明 | 02/07/10：模板/栈、Change Set、Deletion/Stack Policy、依赖与回滚 | Mappings/Conditions/Outputs/内在函数细节略少 |
| 2 | 变更集与嵌套栈 | 🟡 部分说明 | 02/06 Q58 讲 Change Set | 缺嵌套栈、Export/ImportValue 跨栈引用、替换标记与变更集预览 |
| 3 | CloudFormation StackSets | ✅ 已说明 | 02/07/10：service-managed/self-managed、自动部署、并发/容错 | 无重大缺口 |
| 4 | CloudFormation 自定义资源、宏与模块 | ✅ 已说明 | 02/07/10/13：Custom Resource、预签名 URL、Macro、Module | 无重大缺口 |
| 5 | cfn-init 与 cfn-signal 实例引导 | ✅ 已说明 | 03/02/07/10/11：Init metadata、cfn-init/hup/signal、WaitOnResourceSignals | 无重大缺口 |
| 6 | UpdatePolicy 与 Auto Scaling 组更新 | ✅ 已说明 | 03/02/07/10/11：UpdatePolicy、RollingUpdate、WaitOnResourceSignals、超时 | 无重大缺口 |
| 7 | 配置漂移检测与治理 | ✅ 已说明 | 01/02/07/10：CFN drift vs AWS Config、只读不自动修、Config remediation | 只读属性/漂移修复边界可补 |
| 8 | AWS CDK 与 CDK Pipelines | ❌ 未说明 | 只在 Q390 题干提到 CDK，未解释原理 | 缺 Construct/L1-L3、synth、bootstrap/CDKToolkit、self-mutation、Stage/Wave、跨账户 asset |
| 9 | Systems Manager Automation 与 State Manager | ✅ 已说明 | 02/07/10/13：Automation runbook、State Manager 关联、维护窗口、execution role | 无重大缺口 |
| 10 | AppConfig 配置与功能开关 | ❌ 未说明 | 只在 03 无题目考点清单出现名称 | 缺 Application/Environment/Configuration Profile、Feature Flag、Validator、部署策略/烘焙/告警回滚、AppConfig Agent |
| 11 | Parameter Store 与 Secrets Manager | ✅ 已说明 | 02/07/10/13/03：层级参数、SecureString、自动轮换、保留路径 | 无重大缺口 |
| 12 | Golden AMI 与 EC2 Image Builder | ✅ 已说明 | 10/13/07/11：image recipe→AMI、container recipe→ECR、组件/分发/定时 pipeline | 无重大缺口 |
| 13 | IaC 测试与合规校验 | ❌ 未说明 | 复习强化中无对应解释 | 缺 cfn-lint/Checkov/cfn-nag/cfn-guard/cdk-nag/taskcat/validate-template 的分工 |
| 14 | CloudFormation Hooks 与主动控制 | ✅ 已说明 | 02/07/10/13：Hooks 类型、Guard/Lambda、FailureMode、仅 CFN 路径 | 无重大缺口 |
| 15 | Service Catalog 自助交付 | ✅ 已说明 | 02/07/10/13：产品/版本/组合、受控模板、Portfolio/Constraint 略少 | constraints/tag options/共享细节可补 |
| 16 | Organizations 与 Control Tower 账户工厂 | ✅ 已说明 | 02/07/10/09：OU/landing zone/controls/Account Factory/CfCT/AFT | 无重大缺口 |

#### 03_弹性云方案（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | 多可用区与多区域架构 | 🟡 部分说明 | 01/07/10/03 提及 Multi-AZ、Route 53、Aurora Global 等 | 缺系统化的 AZ/Region 隔离、复制、DNS/流量切换决策表 |
| 2 | Route 53 路由策略与区域切换 | 🟡 部分说明 | 01/07/10/03 提及 failover/latency/zonal shift/ARC | 缺 Weighted/Geolocation/Geoproximity/Multivalue/Calculated Health Check/ARC routing control 细节 |
| 3 | 负载均衡跨区与后端故障恢复 | 🟡 部分说明 | 06 Q274/Q359/Q157 + 01/02 提及 ELB health check/zonal shift | 缺 Cross-Zone LB 开关、deregistration delay、slow start、502/503/504 排查 |
| 4 | EC2 Auto Scaling | 🟡 部分说明 | 03/01/06 Q73/Q165 讲 warm pool/lifecycle hook | 缺 Target Tracking/Step/Scheduled/Predictive、cooldown、Instance Refresh 细节 |
| 5 | Application Auto Scaling 与 Lambda 并发 | 🟡 部分说明 | 06 Q211/Q282 提及 step/target tracking 与 RDS Proxy | 缺 Scalable Target/RegisterScalableTarget/PutScalingPolicy、reserved/provisioned concurrency、账户配额 |
| 6 | ECS 与 EKS 容器弹性 | 🟡 部分说明 | 13/06/07/01：HPA/VPA、Cluster Autoscaler、Fargate JVM 指标 | 缺 ECS Service Auto Scaling/Capacity Provider、Karpenter、节点整合 |
| 7 | 无服务器弹性与异步调用 | ✅ 已说明 | 02/07/10/13/03：RDS Proxy、ReportBatchItemFailures、Lambda 内存/S3 前缀 | 死信队列/异步重试细节略少 |
| 8 | SQS 与 SNS 队列背压 | 🟡 部分说明 | 13/02/07/10 讲 SQS Standard/FIFO/visibility | 缺 SNS fan-out/message filtering/DLQ/长轮询/背压设计 |
| 9 | 缓存与 CDN 加速 | 🟡 部分说明 | 11/06 Q421/Q400 + 01 提及 CloudFront/Origin Shield/TTL | 缺 Cache-Aside、缓存键/签名访问、thundering herd、ElastiCache 模式 |
| 10 | CloudFront 源组故障转移 | 🟡 部分说明 | 11/06 Q421 选项解析提 origin failover | 缺 Origin Group/主备源/failover criteria/connection attempts/timeouts/OAC |
| 11 | Aurora 与 DynamoDB 数据层弹性 | 🟡 部分说明 | 06 Q255/Q400 + 07 提及 Aurora Global/DynamoDB Global Tables | 缺 Aurora Replica/RDS Multi-AZ/Read Replica/PITR/Backup Vault 细节 |
| 12 | 数据库故障转移与切换演练 | 🟡 部分说明 | 06 Q255 解析 Aurora Global + Route 53 failover | 缺 RDS Multi-AZ Reboot with Failover、Promotion Tier、failover-db-cluster、read replica promote、端点切换 |
| 13 | S3 跨区域复制与多区域接入点 | ✅ 已说明 | 01/02/07/10/11/06：CRR/RTC/MRAP/Batch/删除标记/KMS/切换 API | 无重大缺口 |
| 14 | AWS Backup 跨区域跨账户备份 | ✅ 已说明 | 13/06/07/10/03：备份计划/Vault/复制/Vault Lock/恢复点 | 组织备份策略细节略少 |
| 15 | Elastic Disaster Recovery 灾备复制 | ❌ 未说明 | 只在 03 无题目考点清单出现名称 | 缺 Replication Agent、Staging Area Subnet、持续块级复制、时间点恢复、Drill、Failback |
| 16 | 故障隔离与混沌工程 | 🟡 部分说明 | 03/11/06 Q375 讲 FIS experiment 集成 | 缺 Bulkhead/Cell architecture、限流、熔断、超时重试、停止条件/演练 |

#### 04_监控与日志（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | CloudWatch 指标与维度 | 🟡 部分说明 | 13/06 Q195/Q300 提及 metrics/dimension | 缺 Namespace/Dimension/Statistic/Percentile/High-Resolution/Metric Math/数据保留系统讲解 |
| 2 | CloudWatch 告警与复合告警 | 🟡 部分说明 | 06 Q141/Q288 解析 alarm 参数；03 提及 | 缺 Composite Alarm、TreatMissingData、DatapointsToAlarm/EvaluationPeriods 系统讲解 |
| 3 | CloudWatch 代理与自定义指标 | 🟡 部分说明 | 13/01/06 Q300/Q157 讲内存→agent、NetworkIn 频率 | 缺统一 Agent 配置/文件/StatsD/collectd/procstat/Parameter Store 配置/PutMetricData |
| 4 | CloudWatch 异常检测 | ✅ 已说明 | 01/02/07/10/13 讲 anomaly detection + WAF/Lookout | band/排除时段细节略少 |
| 5 | CloudWatch 指标流 | ✅ 已说明 | 03/11/06/01/02 详细 Metric Stream→Firehose | 无重大缺口 |
| 6 | CloudWatch Logs 与 Logs Insights | ✅ 已说明 | 13/06/01/02 讲 Log Group/Stream/Metric/Subscription Filter | Logs Insights 查询语法/命令细节略少 |
| 7 | 实时日志处理管道 | ✅ 已说明 | 13/01/06 Q478/Q62 + 02/10：Subscription Filter/Firehose/S3 | 无重大缺口 |
| 8 | 日志加密与敏感数据保护 | ✅ 已说明 | 03/11/13/07/10 Q355：data protection policy/自定义 identifier/Unmask | Logs KMS key 关联服务权限细节略少 |
| 9 | CloudTrail 与组织跟踪 | ✅ 已说明 | 02/07/10/13/06：组织跟踪、data events、90 天、Athena | 无重大缺口 |
| 10 | X-Ray 与 OpenTelemetry | ✅ 已说明 | 13/06 Q43/07/10：X-Ray daemon、ADOT、OTel | 采样规则/服务地图细节略少 |
| 11 | 容器可观测性与托管 Prometheus | ✅ 已说明 | 13/06 Q298/Q282/07/10：ADOT、IRSA、AMP、CloudWatch agent sidecar | Managed Grafana 细节略少 |
| 12 | 集中日志与跨账户归档 | 🟡 部分说明 | 02/09/10/03 提 Log Archive/集中日志；06 Q478 讲日志管道 | 缺跨账户订阅 Destination/目标授权/S3 Object Lock/KMS/Athena/OpenSearch 组织架构 |
| 13 | 跨账户可观测性与仪表盘 | 🟡 部分说明 | 03 Q243 详细 S3+Athena+QuickSight；02/07 提跨账户 | 缺 OAM sink/link/Monitoring Account/Source Account/跨区域 dashboard 共享 |
| 14 | SLI SLO 与业务指标监控 | ❌ 未说明 | 复习强化无 SLI/SLO 解释（仅零散指标词） | 缺 SLI/SLO/错误预算/燃烧率/EMF/自定义业务指标/仪表盘 |
| 15 | 日志保留导出与成本优化 | 🟡 部分说明 | 06 Q479 + 03/01/13 提及日志导出/保留/Athena | 缺 Retention 策略、Export Task、Infrequent Access、Parquet、Firehose 转换、S3 lifecycle/Athena 分区细节 |
| 16 | 健康检查与合成监控 | 🟡 部分说明 | 03/13/06 Q416 讲 Synthetics Canary；01 提 ALB health check | 缺 Route 53 Health Check/Calculated Health Check/Target Group Health Check/Failover 组合 |

#### 05_事件响应（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | EventBridge 事件驱动响应 | ✅ 已说明 | 01/02/07/10/11/13：规则、目标、DLQ、跨账户事件总线 | Archive/Replay/Scheduler/Input Transformer 细节略少 |
| 2 | AWS Health 事件集成 | ✅ 已说明 | 13/02/07/10/06 Q123：AWS Health vs Trusted Advisor/EventBridge | 组织视图/Health API 细节略少 |
| 3 | Kinesis 事件流处理 | ✅ 已说明 | 13/01/10/06 Q217/Q168：EFO、ParallelizationFactor、ReportBatchItemFailures | Partition Key/Shard/重放细节略少 |
| 4 | Lambda 与 Step Functions 修复编排 | ✅ 已说明 | 03/11/07/10：状态机、retry/catch、Parallel、Standard/Express、任务幂等 | 人工审批回调/Map 细节略少 |
| 5 | Config 规则自动修复 | ✅ 已说明 | 01/02/07/10/13：规则/修复配置/Automation/自动重试/合规包 | 无重大缺口 |
| 6 | Run Command 与 Session Manager | 🟡 部分说明 | 02/07/10/13 提 Run Command/Session Manager/hybrid activation | 缺 Session Manager 端口转发/会话日志/默认 Host Management/Targets/MaxConcurrency/MaxErrors/输出 S3 |
| 7 | 告警到工单与聊天自动化 | 🟡 部分说明 | 13 提 Chatbot；06 Q79 讲 EventBridge pattern | 缺 SNS subscription/message filtering、AWS Chatbot、Incident Manager response plan/升级/工单集成 |
| 8 | 事故分级与运行手册 | ❌ 未说明 | 只在 03 无题目考点清单出现名称 | 缺 OpsCenter/OpsItem、Incident Manager、Severity、Response Plan、Timeline、Post-Incident Analysis |
| 9 | 自愈与故障转移 | 🟡 部分说明 | 06 Q414/Q157/Q359 + 01/10 提 EC2 recover/ASG health check | 缺 ASG replace unhealthy/health check type/grace period、数据库故障转移、DNS 切换、自愈闭环 |
| 10 | 根因分析与故障定位 | 🟡 部分说明 | 06 Q357 + 13 提 DevOps Guru/Performance Insights | 缺 CloudTrail Event History/VPC Flow Logs/X-Ray service map/Config timeline 排错顺序 |
| 11 | ECS 与 EKS 故障排查 | 🟡 部分说明 | 13/07/06 Q396/Q332：CIDR/Pod Identity/ALB grace period | 缺 stoppedReason/CannotPullContainerError/ResourceInitializationError/Exit 137/CrashLoopBackOff/Pod Pending/控制面日志 |
| 12 | Auto Scaling 活动与生命周期排查 | ✅ 已说明 | 03/11/06 Q73/Q165：warm pool、lifecycle hook、AMI 丢失、scaling activity | standby/缩容保护/心跳超时细节略少 |
| 13 | Trusted Advisor 与服务配额监控 | ✅ 已说明 | 03/11/13/02/07：Trusted Advisor、RefreshTrustedAdvisorCheck、EventBridge、Service Quotas | 无重大缺口 |
| 14 | 安全事件响应 | ✅ 已说明 | 02/07/10/11/06 Q432/Q480：GuardDuty/Security Hub/Macie/自动遏制 | Detective/证据保全细节略少 |
| 15 | 变更失败回滚 | 🟡 部分说明 | 06 Q58/Q452/Q152/Q155 + 07 提部署/栈回滚 | 缺自动回滚/告警触发回滚/上一稳定版本/特性开关/数据库兼容性系统说明 |
| 16 | 灾难恢复演练与事后复盘 | ❌ 未说明 | 只在 03 无题目考点清单出现名称 | 缺 Backup&Restore/Pilot Light/Warm Standby/Multi-Site、RTO/RPO、Resilience Hub、Game Day、Blameless Postmortem |

#### 06_安全与合规（16 个）
| # | 知识点 | 状态 | 复习强化中的依据 | 缺口 / 备注 |
|---:|---|---|---|---|
| 1 | IAM 最小权限与角色设计 | ✅ 已说明 | 12/01/02/07/09：策略层次、SCP、权限边界、ABAC、PassRole | 无重大缺口 |
| 2 | 跨账户访问与信任策略 | ✅ 已说明 | 09/12/02/01/07：trust policy、AssumeRole、资源策略、ExternalId | 无重大缺口 |
| 3 | IAM Identity Center 与身份联合 | 🟡 部分说明 | 13/09/02/07/06 Q270：permission sets、delegated admin | 缺外部 IdP/SAML/SCIM/属性访问控制/MFA/Identity Source 配置细节 |
| 4 | IAM Access Analyzer 访问分析 | 🟡 部分说明 | 01/06 Q186/07/02 提 Access Analyzer 找已用服务 | 缺 External Access/Zone of Trust/Unused Access/Policy Validation/Policy Generation/自定义策略检查 |
| 5 | Secrets Manager 凭证轮换 | ✅ 已说明 | 03/11/13/10/07 Q433：轮换 Lambda/托管轮换/Parameter Store 保留路径 | 四步轮换细节/createSecret 等可补 |
| 6 | KMS 与 ACM 加密管理 | 🟡 部分说明 | 13/07/10 Q121/Q239：KMS key policy/CMK/跨账户解密 | 缺 ACM 证书签发/续期、KMS Grants、多区域密钥、信封加密细步骤 |
| 7 | S3 数据保护与公开访问控制 | ✅ 已说明 | 01/02/07/10/13：BPA/ACL/默认加密/TLS/KMS/版本控制/Object Lambda | MFA Delete 细节略少 |
| 8 | Macie 敏感数据发现 | 🟡 部分说明 | 06 Q169 + 02/07/13：用途/成本优化 | 缺 Discovery Job、托管/自定义 identifier、Allow List、Policy Findings、多账户管理 |
| 9 | 策略即代码与持续合规 | ✅ 已说明 | 01/02/07/10/13：Config 规则/合规包/组织规则/修复/Security Hub/SCP | 无重大缺口 |
| 10 | Security Hub 多账户集中与自动化 | ✅ 已说明 | 02/07/10/06 Q133/Q170：聚合 findings、标准评分、委派管理员 | Automation Rules/Central Configuration/ASFF 细节略少 |
| 11 | 安全组与网络 ACL 设计 | ✅ 已说明 | 03/13/10/07：有状态/无状态、Allow/Deny、PrivateLink/S3 endpoint | 无重大缺口 |
| 12 | WAF、Shield 与 Network Firewall | 🟡 部分说明 | 02/07/10/13/06 Q8：Firewall Manager/WAF | 缺 Shield Standard/Advanced、Network Firewall 规则组/检查 VPC 流量细节 |
| 13 | 流水线供应链安全 | ❌ 未说明 | 13 只在某处出现词，无系统说明 | 缺 GitHub OIDC→STS、AssumeRoleWithWebIdentity、sub 条件、制品签名 AWS Signer/cosign、不可变仓库/依赖代理 |
| 14 | 漏洞扫描与 Inspector | ✅ 已说明 | 02/07/10/13/06 Q312/Q238：ECR enhanced/basic scanning、Inspector | Suppression rules/Inspector score 细节略少 |
| 15 | 审计与取证 | 🟡 部分说明 | 03/13/06 Q60/Q320：CloudTrail org trail + Athena、S3 access logs | 缺 CloudTrail Lake/Event Data Store/SQL、S3 Object Lock、日志验证、EBS 快照取证、证据链 |
| 16 | 补丁基线与 Patch Manager | ✅ 已说明 | 01/02/07/10/13/06 Q333/Q47/Q118：Patch Baseline/Maintenance Window/BaselineOverride | 无重大缺口 |

#### 三、完全未说明的 10 个知识点（必须补学）
下面逐个按 KB 的 L4/L5 内容整理成速学卡；它们就是当前复习强化里没有解释的缺口。

#### 可变与不可变部署模式（01_SDLC自动化）
- **KB L4**：就地更新、替换式更新、不可变实例、实例刷新、黄金镜像、状态外置、共享存储
- **速学解释**：**核心区别**：就地更新是修改/替换现有实例（CodeDeploy in-place、SSM Run Command）；不可变是烘焙新 AMI（或新容器镜像）后替换整批实例（ASG Instance Refresh、CloudFormation 替换式更新、Beanstalk Immutable）。**前提**：状态要外置（会话放 ElastiCache/DynamoDB，文件放 S3/EFS，数据库独立），因为实例随时会被替换。**易错**：EBS 卷绑定单 AZ，多实例跨 AZ 共享文件选 EFS；滚动更新不一定不可变，关键看是否就地修改。
- **原缺口**：缺就地 vs 不可变、Golden AMI、Instance Refresh、MinHealthyPercentage/Checkpoint、状态外置、EFS/ElastiCache

#### Elastic Beanstalk 部署策略（01_SDLC自动化）
- **KB L4**：一次性、滚动、滚动加额外批次、不可变、流量拆分、蓝绿交换 URL、.ebextensions、平台钩子
- **速学解释**：**六种策略**：All at once（最快但停机）、Rolling（分批、容量下降）、Rolling with additional batch（先补一批保持容量）、Immutable（新实例健康后并入、失败只终止新实例）、Traffic Splitting（按百分比放量+评估期）、Blue/Green（克隆环境交换 URL）。**易错**：Immutable 同一环境替换实例；Blue/Green 两套独立环境换域名，数据库要解耦，否则删旧环境删库。
- **原缺口**：缺 All at once/Rolling/Rolling additional batch/Immutable/Traffic Splitting/Swap URL/.ebextensions

#### AWS CDK 与 CDK Pipelines（02_配置管理与IaC）
- **KB L4**：构造层级、合成、引导、工具包栈、自变更、阶段与波次、跨账户资产
- **速学解释**：**CDK**：用 TypeScript/Python 等定义基础设施，`cdk synth` 最终生成 CloudFormation 模板（不是绕过 CFN）。**层次**：L1 原生资源、L2 便捷封装、L3 模式化组合。**首次使用**：`cdk bootstrap` 在账户/区域创建 CDKToolkit 栈（S3 暂存桶、ECR 仓库、部署角色）。**CDK Pipelines**：流水线定义变化时 **Self-Mutation** 自变更；跨账户要在目标账户 bootstrap 并信任工具账户，资产通过 S3/ECR 发布；用 Stage/Wave 组织部署顺序。
- **原缺口**：缺 Construct/L1-L3、synth、bootstrap/CDKToolkit、self-mutation、Stage/Wave、跨账户 asset

#### AppConfig 配置与功能开关（02_配置管理与IaC）
- **KB L4**：应用、环境、配置文件、功能开关、验证器、部署策略、烘焙时间、告警回滚、AppConfig 代理
- **速学解释**：**结构**：Application → Environment → Configuration Profile；配置来源可为托管配置存储、S3、Parameter Store、Secrets Manager。**两类配置**：自由格式 / Feature Flag。**验证器**：JSON Schema 或 Lambda，不通过不发布。**部署策略**：一次性/线性/金丝雀，按百分比/间隔/烘焙时间（Bake Time）放量；环境可绑定 CloudWatch alarm，部署/烘焙期告警自动回滚。应用通过 AppConfig Agent 或 Lambda Extension 拉取并本地缓存。**区别**：Config 负责受控发布+回滚，Parameter Store 负责存储，State Manager 负责节点期望状态。
- **原缺口**：缺 Application/Environment/Configuration Profile、Feature Flag、Validator、部署策略/烘焙/告警回滚、AppConfig Agent

#### IaC 测试与合规校验（02_配置管理与IaC）
- **KB L4**：静态检查、安全扫描、策略断言、合成阶段拦截、多区域集成测试
- **速学解释**：**工具分工**：`cfn-lint` 查模板语法/资源属性/最佳实践；`Checkov`、`cfn-nag` 查安全合规（公开桶、开放 SG、未加密卷等）；`cfn-guard` 用策略即代码写自定义规则，可在流水线校验；`cdk-nag` 在 CDK 合成阶段报错；`taskcat` 做多区域多场景集成测试。**流程**：CDK 先 synth 再对生成模板跑检查；`validate-template` API 仅做模板校验。**易错**：语法（cfn-lint）≠安全（Checkov/cfn-nag）≠自定义策略断言（cfn-guard）。
- **原缺口**：缺 cfn-lint/Checkov/cfn-nag/cfn-guard/cdk-nag/taskcat/validate-template 的分工

#### Elastic Disaster Recovery 灾备复制（03_弹性云方案）
- **KB L4**：复制代理、暂存区子网、持续块级复制、时间点恢复、演练启动、恢复实例、故障回切
- **速学解释**：**AWS DRS**：给源服务器（on-prem/其他云/EC2）安装 **AWS Replication Agent**，把数据**持续块级复制**到 AWS 暂存区子网（Staging Area Subnet）的 Replication Server 与低成本 EBS 卷。**恢复**：用 launch template 按启动模板拉起 Recovery Instance，可选最新状态或某个时间点（Point-in-Time，勒索软件/数据损坏场景）；**Drill** 演练可在不中断复制时启动演练实例；故障解除后 **Failback** 回切。定位：秒级 RPO / 分钟级 RTO，持续复制成本高于 AWS Backup；应用层一致性需自行验证。
- **原缺口**：缺 Replication Agent、Staging Area Subnet、持续块级复制、时间点恢复、Drill、Failback

#### SLI SLO 与业务指标监控（04_监控与日志）
- **KB L4**：服务质量指标、目标值、错误预算、燃烧率、嵌入指标格式、仪表盘
- **速学解释**：**SLI** = 服务质量指标（可测量值），如可用性=成功请求/总请求、延迟=低于阈值的请求占比；**SLO** = 目标值+时间窗口+统计口径；**SLA** = 对客户的合同承诺。**Error Budget** = (1 - SLO 目标) × 总请求；**Burn Rate** = 错误预算消耗速率，多窗口多燃烧率告警可提前预警。业务指标（每分钟订单数、支付成功率）可用 **Embedded Metric Format（EMF）**从日志提取为自定义指标，再配仪表盘/告警。**区别**：SLI 测量值，SLO 内部目标，SLA 外部承诺。
- **原缺口**：缺 SLI/SLO/错误预算/燃烧率/EMF/自定义业务指标/仪表盘

#### 事故分级与运行手册（05_事件响应）
- **KB L4**：运维事项、事故生命周期、严重度、响应计划、时间线、复盘
- **速学解释**：**OpsCenter/OpsItem**：管理运维事项（状态、严重度、来源、关联资源），可按 **Runbook（SSM 文档）**自动收集诊断信息；**Incident Manager**：事故响应战情室，记录时间线、影响范围、参与人、沟通记录，支持严重度分级、Response Plan、事后分析。**事故分级（SEV1…）** 按影响面/业务损失决定通知范围与响应时限；运行手册可是自动化 SSM 文档，也可是人工文档。**区别**：OpsCenter 偏事项/工单，Incident Manager 偏事故响应流程。
- **原缺口**：缺 OpsCenter/OpsItem、Incident Manager、Severity、Response Plan、Timeline、Post-Incident Analysis

#### 灾难恢复演练与事后复盘（05_事件响应）
- **KB L4**：备份恢复、指示灯、暖备、多活、恢复目标、故障注入、无指责复盘
- **速学解释**：**四种 DR 策略**（RTO 与成本递增）：Backup and Restore（最便宜最慢）→ Pilot Light（只保留核心数据/配置）→ Warm Standby（缩小版生产在跑）→ Multi-Site Active/Active（多活）。**演练**：先定义范围、成功标准、停止条件；用 AWS FIS/Game Day 做故障注入；AWS Resilience Hub 评估弹性并给建议。**复盘**：无指责（Blameless Postmortem），输出时间线、根因、影响、带负责人的行动项并跟踪闭环。**易错**：RTO = 恢复所需时长；RPO = 可容忍的数据丢失量。
- **原缺口**：缺 Backup&Restore/Pilot Light/Warm Standby/Multi-Site、RTO/RPO、Resilience Hub、Game Day、Blameless Postmortem

#### 流水线供应链安全（06_安全与合规）
- **KB L4**：OIDC 联合、短期凭证、信任条件、制品签名、不可变仓库、依赖代理
- **速学解释**：**为什么**：避免长期密钥泄露和依赖投毒。**OIDC 联合**：GitHub Actions/其他 CI 通过 OIDC 向 STS 调 `AssumeRoleWithWebIdentity` 获得短期凭证；IAM role trust policy 用 OIDC issuer + `:sub` 条件限定具体仓库/分支（如 `repo:org/repo:ref:refs/heads/main`），不用长期 access key。**制品完整性**：制品桶开版本控制 + KMS 加密，桶策略只允许流水线角色写；部署前验证签名（AWS Signer / cosign）。**依赖安全**：CodeArtifact 做依赖代理、package origin controls、不可变版本/版本校验，防依赖混淆/投毒。**区别**：OIDC 解决身份与短期凭证，签名解决制品完整性，是不同威胁。
- **原缺口**：缺 GitHub OIDC→STS、AssumeRoleWithWebIdentity、sub 条件、制品签名 AWS Signer/cosign、不可变仓库/依赖代理

#### 四、部分说明的 38 个知识点（按优先补强排序）
这些不是完全没提，而是只在错题解析/速查表里出现，或只讲了其中一小部分；建议在 `08_六天冲刺计划` 的错题复盘中边做边补。
| 领域 | 知识点 | 现有依据 | 主要缺口 |
|---|---|---|---|
| 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | 01/02/07 + 06 Q152 仅讲“发布中扩容拿上次成功修订” | 缺 launch/termination lifecycle hook、ASG 扩缩挂起、蓝绿复制组、Instance Refresh 细节 |
| 01_SDLC自动化 | 流水线自动化测试分层 | 11/06 Q364 + 01 讲负载测试/CodeBuild 门禁 | 缺单元/集成/验收/UI/SAST/DAST、退出码、reports、覆盖率门禁 |
| 01_SDLC自动化 | ECS 部署控制器与断路器 | 06 Q452 + 03/07 讲 CodeDeploy ECS 蓝绿 canary | 缺 minimumHealthyPercent/maximumPercent、deployment circuit breaker、native blue/green、告警回滚细节 |
| 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | 06 Q256 + 03 讲 CodeUri/sam deploy | 缺 Lambda version/alias/weighted routing/AutoPublishAlias/DeploymentPreference/Before-Allow-Traffic hooks/回滚 |
| 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | 03/11/06 Q16/Q69/Q106 讲 EventBridge 触发与分支保护 | 缺 CodeConnections Connection/Host/Full Clone/触发器过滤/审批规则模板/PR 构建细节 |
| 01_SDLC自动化 | 基础设施变更流水线与回滚 | 02/06 Q58 讲 change set+Manual Approval | 缺 CAPABILITY_IAM/CAPABILITY_NAMED_IAM、ContinueUpdateRollback、UPDATE_ROLLBACK_FAILED、模板/制品版本 |
| 02_配置管理与IaC | 变更集与嵌套栈 | 02/06 Q58 讲 Change Set | 缺嵌套栈、Export/ImportValue 跨栈引用、替换标记与变更集预览 |
| 03_弹性云方案 | 多可用区与多区域架构 | 01/07/10/03 提及 Multi-AZ、Route 53、Aurora Global 等 | 缺系统化的 AZ/Region 隔离、复制、DNS/流量切换决策表 |
| 03_弹性云方案 | Route 53 路由策略与区域切换 | 01/07/10/03 提及 failover/latency/zonal shift/ARC | 缺 Weighted/Geolocation/Geoproximity/Multivalue/Calculated Health Check/ARC routing control 细节 |
| 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | 06 Q274/Q359/Q157 + 01/02 提及 ELB health check/zonal shift | 缺 Cross-Zone LB 开关、deregistration delay、slow start、502/503/504 排查 |
| 03_弹性云方案 | EC2 Auto Scaling | 03/01/06 Q73/Q165 讲 warm pool/lifecycle hook | 缺 Target Tracking/Step/Scheduled/Predictive、cooldown、Instance Refresh 细节 |
| 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | 06 Q211/Q282 提及 step/target tracking 与 RDS Proxy | 缺 Scalable Target/RegisterScalableTarget/PutScalingPolicy、reserved/provisioned concurrency、账户配额 |
| 03_弹性云方案 | ECS 与 EKS 容器弹性 | 13/06/07/01：HPA/VPA、Cluster Autoscaler、Fargate JVM 指标 | 缺 ECS Service Auto Scaling/Capacity Provider、Karpenter、节点整合 |
| 03_弹性云方案 | SQS 与 SNS 队列背压 | 13/02/07/10 讲 SQS Standard/FIFO/visibility | 缺 SNS fan-out/message filtering/DLQ/长轮询/背压设计 |
| 03_弹性云方案 | 缓存与 CDN 加速 | 11/06 Q421/Q400 + 01 提及 CloudFront/Origin Shield/TTL | 缺 Cache-Aside、缓存键/签名访问、thundering herd、ElastiCache 模式 |
| 03_弹性云方案 | CloudFront 源组故障转移 | 11/06 Q421 选项解析提 origin failover | 缺 Origin Group/主备源/failover criteria/connection attempts/timeouts/OAC |
| 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | 06 Q255/Q400 + 07 提及 Aurora Global/DynamoDB Global Tables | 缺 Aurora Replica/RDS Multi-AZ/Read Replica/PITR/Backup Vault 细节 |
| 03_弹性云方案 | 数据库故障转移与切换演练 | 06 Q255 解析 Aurora Global + Route 53 failover | 缺 RDS Multi-AZ Reboot with Failover、Promotion Tier、failover-db-cluster、read replica promote、端点切换 |
| 03_弹性云方案 | 故障隔离与混沌工程 | 03/11/06 Q375 讲 FIS experiment 集成 | 缺 Bulkhead/Cell architecture、限流、熔断、超时重试、停止条件/演练 |
| 04_监控与日志 | CloudWatch 指标与维度 | 13/06 Q195/Q300 提及 metrics/dimension | 缺 Namespace/Dimension/Statistic/Percentile/High-Resolution/Metric Math/数据保留系统讲解 |
| 04_监控与日志 | CloudWatch 告警与复合告警 | 06 Q141/Q288 解析 alarm 参数；03 提及 | 缺 Composite Alarm、TreatMissingData、DatapointsToAlarm/EvaluationPeriods 系统讲解 |
| 04_监控与日志 | CloudWatch 代理与自定义指标 | 13/01/06 Q300/Q157 讲内存→agent、NetworkIn 频率 | 缺统一 Agent 配置/文件/StatsD/collectd/procstat/Parameter Store 配置/PutMetricData |
| 04_监控与日志 | 集中日志与跨账户归档 | 02/09/10/03 提 Log Archive/集中日志；06 Q478 讲日志管道 | 缺跨账户订阅 Destination/目标授权/S3 Object Lock/KMS/Athena/OpenSearch 组织架构 |
| 04_监控与日志 | 跨账户可观测性与仪表盘 | 03 Q243 详细 S3+Athena+QuickSight；02/07 提跨账户 | 缺 OAM sink/link/Monitoring Account/Source Account/跨区域 dashboard 共享 |
| 04_监控与日志 | 日志保留导出与成本优化 | 06 Q479 + 03/01/13 提及日志导出/保留/Athena | 缺 Retention 策略、Export Task、Infrequent Access、Parquet、Firehose 转换、S3 lifecycle/Athena 分区细节 |
| 04_监控与日志 | 健康检查与合成监控 | 03/13/06 Q416 讲 Synthetics Canary；01 提 ALB health check | 缺 Route 53 Health Check/Calculated Health Check/Target Group Health Check/Failover 组合 |
| 05_事件响应 | Run Command 与 Session Manager | 02/07/10/13 提 Run Command/Session Manager/hybrid activation | 缺 Session Manager 端口转发/会话日志/默认 Host Management/Targets/MaxConcurrency/MaxErrors/输出 S3 |
| 05_事件响应 | 告警到工单与聊天自动化 | 13 提 Chatbot；06 Q79 讲 EventBridge pattern | 缺 SNS subscription/message filtering、AWS Chatbot、Incident Manager response plan/升级/工单集成 |
| 05_事件响应 | 自愈与故障转移 | 06 Q414/Q157/Q359 + 01/10 提 EC2 recover/ASG health check | 缺 ASG replace unhealthy/health check type/grace period、数据库故障转移、DNS 切换、自愈闭环 |
| 05_事件响应 | 根因分析与故障定位 | 06 Q357 + 13 提 DevOps Guru/Performance Insights | 缺 CloudTrail Event History/VPC Flow Logs/X-Ray service map/Config timeline 排错顺序 |
| 05_事件响应 | ECS 与 EKS 故障排查 | 13/07/06 Q396/Q332：CIDR/Pod Identity/ALB grace period | 缺 stoppedReason/CannotPullContainerError/ResourceInitializationError/Exit 137/CrashLoopBackOff/Pod Pending/控制面日志 |
| 05_事件响应 | 变更失败回滚 | 06 Q58/Q452/Q152/Q155 + 07 提部署/栈回滚 | 缺自动回滚/告警触发回滚/上一稳定版本/特性开关/数据库兼容性系统说明 |
| 06_安全与合规 | IAM Identity Center 与身份联合 | 13/09/02/07/06 Q270：permission sets、delegated admin | 缺外部 IdP/SAML/SCIM/属性访问控制/MFA/Identity Source 配置细节 |
| 06_安全与合规 | IAM Access Analyzer 访问分析 | 01/06 Q186/07/02 提 Access Analyzer 找已用服务 | 缺 External Access/Zone of Trust/Unused Access/Policy Validation/Policy Generation/自定义策略检查 |
| 06_安全与合规 | KMS 与 ACM 加密管理 | 13/07/10 Q121/Q239：KMS key policy/CMK/跨账户解密 | 缺 ACM 证书签发/续期、KMS Grants、多区域密钥、信封加密细步骤 |
| 06_安全与合规 | Macie 敏感数据发现 | 06 Q169 + 02/07/13：用途/成本优化 | 缺 Discovery Job、托管/自定义 identifier、Allow List、Policy Findings、多账户管理 |
| 06_安全与合规 | WAF、Shield 与 Network Firewall | 02/07/10/13/06 Q8：Firewall Manager/WAF | 缺 Shield Standard/Advanced、Network Firewall 规则组/检查 VPC 流量细节 |
| 06_安全与合规 | 审计与取证 | 03/13/06 Q60/Q320：CloudTrail org trail + Athena、S3 access logs | 缺 CloudTrail Lake/Event Data Store/SQL、S3 Object Lock、日志验证、EBS 快照取证、证据链 |

#### 五、已说明的 48 个知识点
其余 48 个知识点在 `01/02/03/07/09/10/12/13` 中有专门解释或完整机制说明，详见上面的全检表。

#### 六、建议：下一步怎么补
1. 先把本文“三、完全未说明的 10 个知识点”读完，并各做 1 道相关题（如果题库有对应题）或口述一遍；
2. 对 🟡 38 个知识点，优先补高频/高得分权重的：`CodeDeploy 与 ASG 集成`、`流水线自动化测试分层`、`变更集与嵌套栈`、`Linux/容器` 之外的 `CloudWatch 告警/指标/代理`、`集中日志/跨账户可观测性`、`ECS/EKS 故障排查`、`KMS/ACM`、`Macie`、`WAF/Shield/Network Firewall`、`IAM Identity Center/Access Analyzer`、`审计与取证`；
3. 其中“原缺口”列就是对应知识库条目的 L4/L5 子点，复习时回 `知识库拆分/` 对应文件核对即可。

---

*全检范围：`知识库拆分/01_SDLC自动化.xlsx` 至 `知识库拆分/06_安全与合规.xlsx` 的 96 个知识点；对照 `复习强化/` 下 01–13 共 13 个 Markdown 文档。*

---

### 知识库缺口补全精讲：把 10 个未说明 + 38 个部分说明的考点接回主脉络

> 来源：`Part 3.5（96 考点覆盖全检）` 发现 96 个知识点中 10 个未说明、38 个仅部分说明。这份文档不再堆名词，而是按“**这个知识点为什么存在 → 它在解决什么矛盾 → 怎么运作 → 考试怎么判断 → 和什么容易混**”逐个串起来。
>
> 阅读建议：每篇先读粗体的“问题/矛盾”，再读机制和选择；遇到错题时把具体题号套回这篇的逻辑，而不是背选项。

---

#### 一、Domain 1：SDLC 自动化

**先看这个领域的脉络**：代码从提交到上线要经过“源码/分支 → 编排 → 构建测试 → 制品 → 部署 → 回滚/变更管理”。每个知识点都在这条链上回答一个矛盾：**怎么让发布更快、更安全、可回滚，同时不把状态和风险绑死在机器上**。

#### 1. 可变 vs 不可变部署：为什么要替换实例而不是改实例？

**矛盾**：直接登录旧机器改代码/配置（可变/就地更新）很快，但会形成“每台机器配置都不一样”的雪花服务器，出问题不知道回滚到哪，还容易漂移。完全替换机器/镜像（不可变）可重复、可回滚，但必须先把状态移出机器。

**机制**：
- **就地更新（Mutable）**：CodeDeploy in-place、SSM Run Command、配置管理工具直接改现有实例；适合简单小改动，但回滚靠反向脚本/上一版本重新部署，状态容易污染。
- **不可变部署（Immutable）**：先烘焙新的 AMI（EC2 Image Builder/Golden AMI）或新容器镜像，然后启动新实例、健康检查通过后再替换旧的（ASG **Instance Refresh**、CloudFormation 替换式更新、Elastic Beanstalk Immutable、ECS/EKS 滚动新任务）。失败时只需保留旧实例，回滚自然。
- **不可变的前提**：应用实例必须无状态，状态外置：会话放 ElastiCache/DynamoDB，文件放 S3/EFS，数据库独立。**EBS 卷只属于单个 AZ**，多实例跨 AZ 共享文件要选 EFS。
- **Instance Refresh** 可调 MinHealthyPercentage、Checkpoint、跳过匹配实例，并支持失败自动回滚。
- **易混**：滚动更新既可以是可变也可以是不可变，关键看是否“就地修改”；不可变部署替换的是计算层，数据层仍需单独备份/复制。

#### 2. Elastic Beanstalk 部署策略：六种方式为什么并存？

**矛盾**：同一个应用，要么要求最快上线、要么要求不中断、要么要求失败少影响用户；不同策略是在“停机时间、容量、成本、回滚速度”之间取不同平衡。

- **All at once**：一次性替换所有实例，最快但有短暂停机，回滚需重新部署。
- **Rolling**：按批次替换；期间总容量下降，但无额外成本。
- **Rolling with additional batch**：先扩容一批新实例，保证容量不下降，成本更高。
- **Immutable**：在临时 ASG 启动全新实例，健康后并入原 ASG；失败只需终止新实例，回滚快，但部署时间更长、成本更高。
- **Traffic Splitting**：把指定百分比流量导向新版本，在 Evaluation Time 内观察，适合渐进发布。
- **Blue/Green**：克隆新环境，健康后交换环境 URL（CNAME swap）；新旧环境各自独立，数据库必须与应用环境解耦（否则删旧环境会连带删数据库）。
- 配置/扩展用 `.ebextensions`、平台钩子 `.platform`，容量用 Saved Configuration，后台任务用 Worker Environment。
- **易混**：Rolling 按批次替换；Immutable 是同环境内整批新实例；Blue/Green 是两套独立环境换域名；Traffic Splitting 按百分比导流。

#### 3. CodeDeploy 与 Auto Scaling 组集成：为什么扩容的新实例会和线上版本不一致？

**矛盾**：ASG 会根据负载随时扩缩，CodeDeploy 负责把应用版本装到实例上；两种自动化撞在一起，最容易出现“发布窗口内扩出来的机器跑了旧版本”。

**机制**：
- 部署组关联 ASG 后，CodeDeploy 在 ASG 上注册**启动生命周期钩子**：新实例先完成部署（或验证通过）才进入 InService，失败则实例被终止重新拉起。
- **关键陷阱**：如果部署正在进行时 ASG 扩出新实例，新实例拿到的是**上一次成功修订（Last Successful Revision）**，不是正在发布的版本；就会新旧版本混跑。官方建议：发布期间**挂起 ASG 的扩缩进程（Suspend Processes）**，或发布结束后再补一次部署。
- **终止生命周期钩子**：缩容时先执行 ApplicationStop 等钩子，再终止实例，让服务优雅下线。
- 蓝绿模式下 CodeDeploy 可以自动复制原 ASG 作为替换环境，然后切换流量/目标组。
- **和 UserData 区别**：UserData 只负责首次启动脚本，且不会回传部署结果；生命周期钩子能把“部署是否成功”纳入实例是否投入服务的判断。
- 实操排错：扩容失败先看 Scaling Activity/StatusMessage，再看实例是否满足部署组标签、网络是否可达 CodeDeploy endpoint、实例 profile 权限、钩子脚本日志。

#### 4. 流水线自动化测试分层：为什么测试要分层，而不是全放一个阶段？

**矛盾**：测试越接近真实环境越可信，但越慢越贵；要求每次提交都跑端到端测试会拖垮反馈速度。所以按“速度 vs 真实度”分层，越早越快，越晚越真实，并作为部署门禁。

| 层级 | 验证什么 | 哪里跑 |
|---|---|---|
| 单元测试 | 单个函数/类逻辑，无需部署 | CodeBuild，分钟级快速反馈 |
| 集成测试 | 服务/API/数据库/队列真实交互 | CodeBuild 部署到测试环境后调用 |
| 验收/UI 测试 | 业务流程与页面 | 部署测试环境后，Lambda action 或测试框架 |
| 安全扫描 | SAST/DAST、镜像扫描、依赖漏洞 | CodeBuild/CodePipeline 门禁；ECR scanning/Inspector |
| 负载/容量测试 | 吞吐/延迟/崩溃点 | CodeBuild 或 Distributed Load Testing；与冒烟测试分开 |
| 覆盖率/报告 | 测试质量趋势 | CodeBuild `reports` 段上传 JUnit/Cucumber/JaCoCo/Cobertura |
| 退出码门禁 | 是否允许进入下一阶段 | **CodeBuild 以命令退出码判定成败**，非零即失败 |

- 并行加速可用构建矩阵/构建图；生产发布前用 Manual Approval 或 Lambda action 校验测试结果。
- **易错**：压测验证“容量上限”，混沌实验验证“故障恢复能力”，两者目的不同；Load test 不是单元测试。

#### 5. ECS 部署控制器与断路器：发布失败时怎么自动止损？

**矛盾**：ECS 发布要兼顾“保留足够在线任务”和“允许新任务启动验证”；如果新版本代码/镜像坏了，不能靠人盯着回滚。

- **滚动更新参数**：`minimumHealthyPercent` 决定发布时至少保留多少运行任务（保可用性），`maximumPercent` 决定最多允许同时运行多少任务（保发布并发/启动新版本）。
- **部署断路器（Deployment Circuit Breaker）**：开启后，如果新任务反复启动失败或健康检查不稳定，ECS 自动回滚到上一次成功部署；它判断的是**任务能否达到稳定状态**。
- **告警回滚**：CloudWatch alarm 关联 service deployment，当业务指标（延迟/错误率）恶化时触发回滚；它判断的是**业务指标**，可与断路器同时开启。
- **CodeDeploy 蓝绿**：生产/测试两个监听器和两个目标组；生命周期钩子包含 AfterAllowTestTraffic；流量先到测试监听器验证，再切生产。
- **ECS 原生蓝绿/渐进**：支持烘焙时间（bake time）等新能力与 Lambda 生命周期钩子；钩子失败自动回滚。
- **易错**：`minimumHealthyPercent` 和 `maximumPercent` 是相对期望任务数的百分比，不是固定实例数量；它们不是部署策略本身。

#### 6. SAM 与 Lambda 别名渐进部署：为什么不能直接用 `$LATEST` 发线上？

**矛盾**：Lambda 的 `$LATEST` 是可变的——每次更新代码就立刻影响全部调用方，无法灰度也无法精确回滚。

- **Version（版本）**：发布时生成的不可变代码+配置快照；**Alias（别名）** 是指向某个版本的命名指针（如 `prod`），可配置 **Routing Config（加权路由）** 把 90% 流量指旧版本、10% 指新版本。
- **客户端应调用别名 ARN**，不要调用 `$LATEST`；这样发布时只切别名权重。
- **SAM**：`AutoPublishAlias` 自动创建新版本并把别名切过去；`DeploymentPreference` 可配置 Canary/Linear/AllAtOnce、EvaluationPeriod、**BeforeAllowTraffic/AfterAllowTraffic 钩子**，并可绑定 CloudWatch alarm 失败自动回滚；SAM 底层仍生成 CloudFormation 和 CodeDeploy 部署。
- **易错**：`$LATEST` 不能固定版本；权重路由是 alias 的 RoutingConfig，不是 API Gateway stage canary（后者是另一层）。

#### 7. 源码仓库与 CodeConnections 集成：项目怎么从 GitHub/GitLab 触发流水线？

**矛盾**：代码可能不在 AWS 内（GitHub/GitLab/Bitbucket），“仓库 → 流水线”需要身份连接、事件触发和分支权限，不能把长期凭据写进脚本。

- **AWS CodeCommit**：原生 Git 仓库；分支保护不是靠“给 feature 分支加 Allow”，而是在 IAM 策略**显式 Deny** `codecommit:GitPush`/`PutFile` 到受保护主分支（条件引用分支名）；审批规则模板（approval rule template）用于限制合并 PR。
- **AWS CodeConnections**（旧称 CodeStar Connections）：把外部 Git 源连接到 AWS 的托管连接资源（Connection/Host）；CodePipeline source action 使用 connection ARN，不再维护 webhook secret。
- **触发**：CodeCommit 事件可由 EventBridge 规则匹配分支推送/PR 事件 → Lambda/CodePipeline；外部仓库可由 CodeConnections/webhook 或 CodePipeline V2 pull request trigger 触发；分支过滤用 `Trigger`/branch filter。
- **构建细节**：需要完整 Git 历史时启用 **Full Clone**；PR 验证可让 CodeBuild 以 PR 事件触发构建；PR 与主分支使用不同流水线/触发条件（Q410：PR PARALLEL，主分支 QUEUED）。
- **易错**：流水线不启动，先看触发器是否存在（EventBridge 规则/连接/webhook/分支过滤），不要先怀疑服务角色只读权限（那只导致执行失败而不是完全无触发，Q16）。

#### 8. 基础设施变更流水线与回滚：为什么要 Change Set + 人工审批？

**矛盾**：CloudFormation 更新可能替换/删除生产资源（如替换 RDS、删旧资源）；直接 `UpdateStack` 风险大，需要预览、审批和失败回滚。

**机制**：
- **Change Set**：先提交新模板生成变更集，列出对每个资源是 Add/Modify/Remove、是否 Replacement；审批通过后 `ExecuteChangeSet` 才真正执行。
- **Capabilities**：模板包含 IAM 资源需声明 `CAPABILITY_IAM`/`CAPABILITY_NAMED_IAM`；含宏/嵌套转换需 `CAPABILITY_AUTO_EXPAND`，否则执行会被拒。
- **流水线编排**：CodePipeline 调 CodeBuild 测试/打包 → CodePipeline CloudFormation action 创建 change set（不自动执行）→ Manual Approval → 执行 change set → 调 CodeDeploy 部署应用（Q58）。
- **失败回滚**：栈默认更新失败回滚到上一稳定状态；如果状态是 `UPDATE_ROLLBACK_FAILED`，可排查后 `ContinueUpdateRollback`，跳过无法恢复的资源（`ResourcesToSkip`），修复后再继续；模板/制品版本保存在源码库/S3，确保可重复。
- **易错**：Change Set 只是预览，不执行就无效；审批要在 ExecuteChangeSet 之前；不要用直接 UpdateStack 绕过审批。

---

#### 二、Domain 2：配置管理与 IaC

**脉络**：IaC 的目标是“可重复、可审查、可治理”，不只是写模板。CloudFormation 管声明式执行，CDK 提升开发效率，AppConfig 管运行时配置发布，测试工具和 Hooks 管“变更前把风险拦住”。

#### 9. 变更集与嵌套栈：大模板怎么拆、跨栈怎么引用？

- **Change Set**：预览资源变更（Add/Modify/Remove/Replacement），避免盲目更新；与“嵌套栈”是两个概念（Change Set 是变更预览，嵌套栈是模板组织方式）。
- **嵌套栈（Nested Stack）**：父栈用 `AWS::CloudFormation::Stack` 引用子模板 URL，传入参数，子栈输出可被父栈 `GetAtt`；把大系统拆成有独立生命周期的子模块（网络、数据库、应用），但共享栈操作/回滚，父栈删除会删子栈（受删除策略影响）。
- **跨栈引用**：用 `Export` 输出 + `Fn::ImportValue` 引用；缺点是导出值被其他栈引用时不能随意修改/删除（要更新所有引用者），强耦合。
- **对比**：嵌套栈解决“模板太大/职责拆分”，StackSets 解决“同一模板跨多个账户/区域”，Change Set 解决“我要先看这次改什么”。
- **易错**：Export 只能在同区域引用；嵌套栈不是跨账户部署机制。

#### 10. AWS CDK 与 CDK Pipelines：它和 CloudFormation 是什么关系？

**矛盾**：直接写 YAML 模板繁琐、难复用，CDK 让开发者用编程语言生成模板，但仍走 CloudFormation 的部署模型。

- **Construct 层级**：L1 是原生 CloudFormation 资源（`Cfn*`）；L2 是高层便捷封装（如 Bucket、Function）；L3 是模式化组合（如 CDK Pipelines、ECS patterns）。
- **`cdk synth`**：在本地把代码合成 CloudFormation 模板；**它不会部署**。
- **`cdk bootstrap`**：首次在目标账户/区域创建 **CDKToolkit 栈**（S3 暂存桶、ECR 仓库、部署角色等），用于存放 CDK 资产。
- **CDK Pipelines**：流水线本身也用 CDK 定义；**Self-Mutation** 指流水线先检测自己的定义是否变化，若有变化先更新流水线再继续；用 Stage/Wave 编排跨账户顺序/并行；跨账户部署需在目标账户 bootstrap 并信任工具账户，资产通过 S3/ECR 发布。
- **易错**：CDK 最终生成 CloudFormation 模板，不是绕过 CloudFormation 的另一套引擎；没 bootstrap 会缺资产桶/角色导致部署失败。

#### 11. AppConfig 配置与功能开关：为什么不直接改 Parameter Store 或重新部署？

**矛盾**：应用需要“改配置不重新发版”，但又怕配错导致全量事故；需要验证、渐进放量、监控、回滚的一套配置生命周期。

- **三级结构**：Application → Environment → Configuration Profile；配置内容可以托管在 AppConfig，也可以引用 S3、Parameter Store、Secrets Manager。
- **两类配置**：自由格式（JSON/YAML/文本）和 **Feature Flag**（功能开关）。
- **Validator**：JSON Schema 或 Lambda 校验器，不通过直接阻止发布。
- **部署策略**：一次性、线性（如每 30 秒放 50%）、金丝雀等；带 **Bake Time（烘焙时间）** 观察；环境可关联 CloudWatch alarm，部署/烘焙期告警自动回滚。
- **运行时**：应用通过 **AppConfig Agent** 或 Lambda Extension 拉取并本地缓存；避免每次请求都去 API。
- **对比**：Parameter Store 是“参数存储”，不是受控发布/回滚；State Manager 是维持实例期望状态（脚本/软件），不是应用配置放量；AppConfig 管配置变更的发布风险。
- **易错**：AppConfig 不是 Secrets Manager，不负责密钥轮换；配置发布失败回滚由部署策略+alarm 实现。

#### 12. IaC 测试与合规校验：工具这么多，各在哪一层？

**矛盾**：模板语法错、资源属性写错、安全配置不安全、组织策略不合规是四类不同问题；一个工具不能全包，要把它们放在流水线不同阶段。

| 工具 | 检查什么 | 位置/时机 |
|---|---|---|
| **cfn-lint** | 模板语法、资源属性合法性、最佳实践 | 提交前/本地、CI 最先跑（快） |
| **Checkov / cfn-nag** | 静态安全检查：公开桶、开放 SG、未加密卷等 | CI 阶段/PR 门禁 |
| **cfn-guard** | 用策略即代码写自定义断言（组织规则） | CI 或 CloudFormation Hook；失败阻断 |
| **cdk-nag** | CDK 合成阶段检查 CDK 生成模板 | CDK 项目 `synth` 时 |
| **taskcat** | 多区域/多场景集成测试 | 发布前较慢的集成测试阶段 |
| **validate-template API** | 只有模板语法/结构校验 | 快速预检，不能替代安全/策略检查 |

**组织方式**：流水线顺序一般 `cfn-lint / cdk-nag`（快速语法）→ `Checkov / cfn-nag`（安全）→ `cfn-guard`（组织策略断言）→ 部署到测试环境 → `taskcat`/集成测试 → 生产审批。**易错**：cfn-lint 通过不代表安全合规；cfn-guard 不是运行时 Config 规则。

---

#### 三、Domain 3：弹性云方案

**脉络**：稳定性问题分四个层次：**AZ 内故障（多 AZ）、区域级故障（多 Region/DR）、实例/服务扩缩（ASG/ECS/EKS/Serverless）、依赖故障（缓存/队列/数据库/限流熔断）**。先用隔离和冗余把爆炸半径缩小，再用扩缩与背压应对容量波动。

#### 13. 多可用区与多区域架构：多 AZ 和多 Region 分别在防什么？

- **AZ 隔离**：一个 Region 内多个 AZ 是独立机房/电力/网络故障域；Multi-AZ 解决单 AZ 故障，成本较低：LB 跨 AZ 分发、RDS Multi-AZ 同步备用、ASG 跨 AZ、Aurora 存储跨 3 AZ 复制。
- **多 Region**：解决区域级灾难、全球低延迟、数据驻留/合规；复制是异步的（S3 CRR、Aurora Global Database、DynamoDB Global Tables、AWS Backup 跨区复制），切换靠 Route 53 failover/latency/Global Accelerator/应用逻辑。
- **选择依据**：RTO/RPO 要求越高、越倾向多 Region 主动-主动（成本/复杂度最高）；单 Region 多 AZ 是大多数高可用基线；Data corruption 需要时间点恢复（Backup/PITR）而不是仅复制。
- **关系**：多 Region 的复制通常建立在多 AZ 基础上；不要以为 Multi-AZ 能防 Region 级灾难。

#### 14. Route 53 路由策略与区域切换：DNS 层怎么选流量？

**矛盾**：DNS 是用户到应用的第一跳，选错策略会导致延迟/单点/无法故障转移；不同策略表达不同业务意图。

| 策略 | 逻辑 | 场景 |
|---|---|---|
| Simple | 单记录默认 | 单端点 |
| Weighted | 按权重拆分 | A/B/灰度、蓝绿小流量 |
| Latency | 按用户到 Region 网络延迟选最近记录 | 多区域低延迟主动-主动 |
| Failover | 主记录健康检查失败切备记录 | 主备 DR |
| Geolocation | 按用户地理位置（国家/洲） | 数据驻留/本地内容 |
| Geoproximity | 按地理距离 + Bias 调整流量 | 精细区域流量分配 |
| Multivalue Answer | 返回多个健康记录给客户端轮询（类似 DNS 负载均衡） | 简单多节点、不替代 ELB |
| Alias | 指向 AWS 资源（ALB/CloudFront/S3 API） | 云资源别名、支持 apex |

- **Health Check**：端点健康检查、**Calculated Health Check**（组合多个检查）、CloudWatch alarm health check；可关联 Route 53 failover。TTL 影响缓存切换速度（失败切换受 TTL 影响）。
- **ARC zonal shift / routing control**：应用恢复控制器做 AZ/单元格级流量转移（如 Q274 把某 AZ 流量移走）；zonal shift 作用于支持的 ALB/NLB 等资源，routing control 用于更大范围流量切换。
- **易混**：Route 53 failover 是 DNS 层（TTL/健康检查）；ALB target group 切换是应用入口层；Global Accelerator 是 anycast IP/入口层，不是 DNS 记录策略。

#### 15. 负载均衡跨区与后端故障恢复：为什么开了 LB 还会 502/503/504 或流量不均？

**矛盾**：LB 只把请求发给它认为健康的目标；健康判断、跨 AZ 分发、连接优雅退出、应用健康与实例状态不一致，都会造成“LB 正常但用户体验差”。

- **跨可用区负载均衡（Cross-Zone Load Balancing）**：ALB 在负载均衡器级总是开启，可在**目标组级关闭**；NLB 默认关闭。未开启时每个 AZ 只分配本 AZ 目标，AZ 间实例数不均会造成倾斜（同时跨 AZ 数据费不同）。
- **健康检查**：HealthyThreshold/UnhealthyThreshold/Interval/Timeout；健康目标才进轮转；但 LB 健康检查只“摘除”，不会“替换”实例——替换需要 **ASG 健康检查类型 = ELB**（Q359：应用错误但 ASG 认为 EC2 健康，因为用的是 EC2 健康检查）。
- **注销延迟（Deregistration Delay）**：实例被摘除前等待在途请求完成，避免滚动发布断开连接；**Slow Start** 让新目标逐步升温。
- **502 Bad Gateway**：目标返回无效/损坏响应；**503 Service Unavailable**：没有健康目标；**504 Gateway Timeout**：目标处理超时（后端慢/超时设置）。
- **Zonal Shift**：AWS 应用恢复控制器把流量从故障 AZ 移走；Q274 关闭 target group 的跨区负载均衡（让各 AZ 本地流量）+ zonal shift，避免故障 AZ 继续接收跨区流量。
- **Auto Scaling 健康检查类型**：EC2（只看实例系统状态）vs ELB（应用/LB 健康检查）；要让应用出错实例被替换，必须用 ELB 健康检查类型。

#### 16. EC2 Auto Scaling：扩容、替换、刷新到底谁负责？

- **启动模板（Launch Template）**：实例配置（AMI、实例类型、安全组、UserData、IAM profile、EBS 映射），ASG 引用。
- **扩缩策略**：**Target Tracking**（保持某指标目标，如平均 CPU 50%）、**Step Scaling**（按阈值分档扩缩）、**Scheduled Scaling**（已知时间点）、**Predictive Scaling**（预测负载提前扩）；冷却时间（Cooldown）防止频繁抖动。
- **健康检查与替换**：ASG 定期检查实例；类型 EC2 或 ELB；不健康时终止并替换（注意 Grace Period 给启动时间）。
- **生命周期钩子**：Launch（实例 pending:wait）让你先做初始化/许可证/数据处理再 InService；Terminate 让缩容前优雅停服；心跳超时（Heartbeat Timeout）后默认继续或放弃。
- **Warm Pool**：提前准备已初始化实例，缩短冷启动；Stopped 比 Running 省钱；从 warm pool 取实例可配合 lifecycle hook。
- **Instance Refresh**：用新启动模板批量替换 ASG 实例，适合不可变部署/AMI 更新；有 MinHealthyPercentage、Checkpoint、Skip Matching、失败回滚。
- **Standby / Scale-in Protection**：Standby 把实例移出服务但不终止（排查/打补丁）；Scale-in Protection 防止缩容删掉正在处理任务的实例。
- **易错**：ASG 只负责“实例数量/替换”，不负责容器 Pod 级别扩缩；EC2 health check 不检查应用是否正常（要 ELB health check）。

#### 17. Application Auto Scaling 与 Lambda 并发：谁在扩、扩什么？

**矛盾**：Lambda 是按请求触发的无服务器，不是“实例数”，它面临的是**并发上限与冷启动**；其他服务（ECS 服务、DynamoDB、Aurora、Spot Fleet）需要由 Application Auto Scaling 统一扩缩。

- **Application Auto Scaling**：先注册 **Scalable Target**（服务/资源 ID、min/max capacity），再 `PutScalingPolicy` 配置 Target Tracking/Step/Scheduled；与 EC2 Auto Scaling 是不同服务（一个扩目标资源容量，一个扩 EC2 实例数）。
- **Lambda 并发**：
  - **Account/Region 并发配额**：默认账户级上限，需申请提升；
  - **Reserved Concurrency（预留并发）**：给函数预留上限/容量，阻止其他函数占用；设置为 0 可停用函数；它是上限也是预留；
  - **Provisioned Concurrency（预置并发）**：提前初始化执行环境，消除冷启动，用于延迟敏感 API；
  - 异步调用队列/重试和事件源映射并发影响吞吐；`ReportBatchItemFailures` 配合 SQS/Kinesis 做部分批次失败重试。
- **数据库连接耗尽**：Lambda 并发上升会创建大量数据库连接 → **RDS Proxy** 池化复用连接、可选 reader endpoint、最大连接百分比（Q211/Q465）。
- **易错**：Reserved Concurrency 不是“预留资源保证一定会被用”，而是限制/隔离该函数并保证它最多用这么多；Provisioned Concurrency 才有预热实例；Application Auto Scaling 扩 Lambda 的是 provisioned concurrency，不是函数副本。

#### 18. ECS 与 EKS 容器弹性：Pod 扩缩与节点扩缩是两层

- **ECS Service Auto Scaling**：对 ECS 服务设置 min/max task 和目标指标（CPU、内存、ALBRequestCountPerTarget 等）；**Capacity Provider** 管理底层容量（FARGATE、FARGATE_SPOT、EC2 ASG），Fargate Spot 便宜但可被回收。
- **EKS 三层扩缩**：
  1. **HPA（Horizontal Pod Autoscaler）**：调 Pod 副本数，按 CPU/内存/自定义指标；分母是 requests；
  2. **VPA（Vertical Pod Autoscaler）**：调 Pod requests/limits，消除 requests 不准确导致 HPA 误判（Q162）；
  3. **Cluster Autoscaler / Karpenter**：Pod 调度不下时扩容节点，空闲时缩容；Karpenter 可更快按 Pod 需求选择实例类型、整合节点。
- **Fargate vs EC2**：Fargate 无节点，不用管理节点扩缩；EKS Fargate 需用 sidecar/受支持的采集方式。
- **指标采集**：CloudWatch agent sidecar 抓 JVM 9404 端口 / ADOT sidecar→Prometheus；指标驱动 step/target tracking。
- **易错**：HPA/VPA/Cluster Autoscaler 不是互相替代；HPA 不修 requests 过低；ECS 的 ALBRequestCountPerTarget 与 Service Auto Scaling 联动。

#### 19. SQS 与 SNS 队列背压：为什么需要队列缓冲与死信？

**矛盾**：上游流量突发 vs 下游处理能力有限；同步调用会让请求堆积/雪崩，直接丢消息会丢业务。

- **SQS 队列**：生产者和消费者解耦；消息在队列中等待，消费者按自己的速度拉取；队列本身就是**背压缓冲**。
  - **Standard**：高吞吐、至少一次、尽力有序、可能重复；靠幂等消费 + DLQ；
  - **FIFO**：按 Message Group 严格有序、5 分钟去重（DeduplicationId 或 content-based）、恰好一次语义，吞吐低于 Standard；顺序/去重需要付出代价。
  - **Visibility Timeout**：消费者收到后消息暂时不可见；未删除/超时后重新可见；默认 30 秒最大 12 小时；处理完 `DeleteMessage`，长任务需延长/续期。
  - **DLQ（死信队列）**：设置 `maxReceiveCount`，消息被多次失败后转 DLQ，避免无限重试；也方便排查。
  - **长轮询**：`WaitTimeSeconds` 减少空轮询和成本；**延迟队列**可延后投递。
- **SNS 发布/订阅**：主题 fan-out 到多个 SQS 队列/Lambda/HTTP/Email；**Message Filtering** 让订阅者按消息属性只收需要的类别；SNS+SQS 组合实现解耦广播 + 缓冲。
- **扩缩消费者**：用队列深度（ApproximateNumberOfMessagesVisible / Kinesis lag）扩消费者，但注意 Lambda 并发上限和下游 DB 连接（用 RDS Proxy）。
- **易错**：SQS 标准队列不保证顺序；FIFO 的 MessageGroupId 决定哪些消息保序；EventBridge DLQ 只支持 standard SQS（不是 FIFO）。

#### 20. 缓存与 CDN 加速：TTL、缓存键、缓存穿透怎么理解？

**矛盾**：数据库/源站扛不住重复请求；缓存能降延迟降负载，但缓存一致性/过期/雪崩是代价。

- **缓存模式**：**Cache-Aside**（应用先读缓存，miss 读 DB 再回填）、Read-Through、Write-Through/Write-Behind；TTL 决定一致性与命中率平衡；热点 key 需过期抖动/互斥重建，避免 **Thundering Herd（缓存击穿/惊群）**。
- **缓存键**：CloudFront/缓存系统按 URL path + query string + headers/cookies（按需配置）作为缓存键；键设计错会导致命中率低或缓存污染/数据泄露。
- **ElastiCache**：Redis（数据结构/持久化/复制/集群）vs Memcached（简单内存缓存）；用于会话、热点数据、限流计数器等。
- **CloudFront**：全球边缘节点缓存静态/动态内容；**Origin Shield** 增加一层区域集中缓存，减少源站回源并提升可用性（Q421）；TTL 按 Cache Behavior；签名 URL/Cookie 做私有内容；OAC 限制 S3 仅 CloudFront 可访问；源故障转移用 Origin Group。
- **易错**：CDN 缓存的是 HTTP 响应，不是数据库查询结果；ElastiCache 是 VPC 内缓存，不是全球 CDN；缓存失效/版本化 URL 比逐条 purge 更常见。

#### 21. CloudFront 源组故障转移：和 Route 53 failover 有什么不同？

- **Origin Group**：在一个 CloudFront distribution 内定义 Primary Origin + Secondary Origin；配置 **Failover Criteria**（哪些 HTTP 状态码如 500/502/503/504 视为失败）、连接尝试次数/超时；主源失败时 CloudFront 自动切到备源。
- **多区域 S3 源**：主桶某区 + DR 桶另一区，配合 S3 跨区复制；CloudFront 通过 Origin Group 在同一域名下切换，避免 DNS 传播延迟。
- **OAC（Origin Access Control）**：限制 S3 桶只允许 CloudFront 服务主体访问，替代旧 OAI；比公开桶安全。
- **对比 Route 53**：Route 53 failover 是 DNS 级（客户端缓存 TTL、切换需要重新解析）；CloudFront Origin Group 是 CDN 边缘回源级（对用户透明、更快）；Global Accelerator 是 anycast IP 入口负载均衡。
- **易错**：Origin Group 是同一个 distribution 内主备源，不是多分发 + 延迟路由（Q421 的多分发方案运维更重）。

#### 22. Aurora 与 DynamoDB 数据层弹性：复制、HA、备份不是同一件事

- **RDS Multi-AZ**：主实例同步复制到另一 AZ 的 standby；故障自动 failover，standby 平时不服务读；解决 AZ 级 HA。
- **Read Replica**：异步复制，用于读扩展；不是自动故障转移目标（可手动/某些 engine 提升）；跨区域读副本用于 DR/读就近。
- **Aurora**：存储跨 3 AZ 多副本（6 份）；一个 writer + 多个 reader（可跨 AZ），故障时 reader 可被提升（Promotion Tier 控制优先级）；**Aurora Global Database** 跨 Region 异步复制，用于 DR（Global failover/switchover）。
- **DynamoDB**：由服务跨 AZ 复制；**Global Tables** 做多 Region 多主（active-active）复制，解决全球读写与区域 DR；需注意冲突合并策略。
- **备份**：PITR 连续备份（Amazon DynamoDB/RDS 保留期），AWS Backup 跨账户/区域复制 + Vault Lock；备份防误删/勒索，复制防区域故障，二者不同。
- **易错**：Multi-AZ 不是读扩展；Read Replica 不是自动 HA；Global Tables 是多主异步，与 DynamoDB Streams 不同。

#### 23. 数据库故障转移与切换演练：为什么“演练”不能只停实例？

- **RDS Multi-AZ**：`Reboot with Failover` 主动把主实例切到 standby，用来验证应用重连/端点切换；端点 DNS 自动指向新主。
- **Aurora**：reader 有 Promotion Tier（tier 0/1/…，优先级高先提升）；`failover-db-cluster` 触发 cluster 故障转移；应用应使用 **cluster endpoint**（写）和 **reader endpoint**（读），而不是写死实例 endpoint。
- **Aurora Global Database**：**Switchover（计划内切换，控制数据丢失）** vs **Failover（区域故障紧急提升二级区域）**；完成后应用切到新区域 endpoint，DNS/Route 53 可做流量切换。
- **跨区域 read replica**：可手动 promote 为独立主库；RPO 取决于异步复制延迟。
- **演练要点**：先确认 RTO/RPO、数据同步状态、DNS TTL、连接池重连；不要在生产随机重启主库；用 Health Check/Route 53 failover + 数据库切换联合演练；验证回切方案。
- **易错**：failover 是故障触发，switchover 是计划内；应用连接 endpoint 才不会因实例更换而断。

#### 24. Elastic Disaster Recovery（AWS DRS）：和 AWS Backup 区别是什么？

**矛盾**：传统 backup 恢复慢（小时级），关键业务需要秒级 RPO、分钟级 RTO 把整台服务器在另一区/账户拉起来；但又不想长期维持完整热备。

- **复制**：在源服务器（本地/其他云/EC2）安装 **AWS Replication Agent**，持续把磁盘块级变化复制到 AWS 的 **Staging Area Subnet**（暂存区子网）里的 Replication Server，写入低成本 EBS 卷。
- **恢复**：恢复时按 **Launch Template** 配置启动 **Recovery Instance**；可选最新状态或某个 **Point-in-Time**（应对勒索软件/逻辑损坏）；启动后应用接管。
- **Drill**：演练模式在不中断持续复制的情况下启动演练实例，验证可用性；故障解除后可 **Failback** 回原环境。
- **对比**：AWS Backup 是基于时间点备份/恢复（RTO 较长、成本低）；DRS 持续块级复制，RTO 分钟级，适合整机迁移/DR；两者可配合（DRS 日常复制 + Backup 长期留存）。
- **易错**：DRS 不是数据库级复制（应用一致性需自行保证/脚本）；它不是 S3 CRR/AWS Backup 的同义词。

#### 25. 故障隔离与混沌工程：系统怎么在依赖故障时不一起死？

**矛盾**：分布式系统里故障是常态；如果一个依赖变慢/不可用导致所有线程池/连接池占满，故障会级联放大。

- **隔离与稳定模式**：
  - **Bulkhead（舱壁）**：把不同依赖/租户的线程池/连接池隔离，故障不扩散；
  - **Cell-Based Architecture**：把用户/数据分到独立 cell（全栈分片），一个 cell 故障不影响其他；
  - **Timeout**：给每个调用设上限，避免无限等待；
  - **Retry + Backoff + Jitter**：对暂时性错误重试，指数退避和抖动避免重试风暴；
  - **Circuit Breaker**：连续失败后熔断快速失败，恢复后再探测；
  - **Rate Limiting / Load Shedding**：保护系统不过载。
- **混沌工程 / AWS FIS**：用 experiment template 定义 **action**（延迟、丢包、CPU 压力、AZ 故障等）、目标资源、持续时间、**Stop Condition**（CloudWatch alarm 达标就停止，防止测试本身造成事故）；Game Day 验证假设；CodePipeline 集成可通过 Lambda action 调 `StartExperiment`（Q375）。
- **易错**：FIS 是注入故障验证韧性，不是常规部署工具；没有 stop condition 的混沌实验很危险；重试不能替代超时/熔断。

---

#### 四、Domain 4：监控与日志

**脉络**：两条数据流：**Metrics（数值指标）→ 告警/仪表盘/自动扩缩**，**Logs（事件记录）→ 查询/转发/归档**；再叠加 **Traces（X-Ray/OTel）** 定位调用链，**Synthetic** 做主动检查，**CloudTrail** 单独做 API 审计。先把“数据从哪来、去哪、怎么用”分清。

#### 26. CloudWatch 指标与维度：一个指标到底怎么被唯一确定？

- **Namespace**：指标所属服务的命名空间（如 `AWS/EC2`、自定义 namespace）——隔离不同来源。
- **Metric + Dimensions**：指标名 + 维度键值对定位时间序列；如 EC2 的 `InstanceId`、AutoScalingGroupName；维度太少无法下钻，太多导致指标爆炸（成本）。
- **Statistic/Period**：Average、Sum、Minimum、Maximum、SampleCount、Extended Statistics（p99）；Period 是聚合时间窗口。
- **高分辨率**：标准 60 秒；高分辨率 1 秒；明细监控（Detailed Monitoring）EC2 为 1 分钟（Basic 5 分钟）。
- **指标数学（Metric Math）**：在告警/仪表盘中组合多个指标，如错误率=错误数/请求数。
- **数据保留**：粒度越细保留越短（大致 1 分钟点 15 天、5 分钟 63 天、1 小时 455 天；高分辨率更短），长期要看 S3/指标流归档。
- **易错**：CloudWatch 不会自动采集 EC2 内存/磁盘（需 agent）；指标维度选择影响聚合与告警匹配。

#### 27. CloudWatch 告警与复合告警：为什么 M of N 和缺失数据这么重要？

**矛盾**：单个数据点抖动不代表故障，不能一超标就告警；数据缺失可能是监控断线，也可能是服务空载，必须定义怎么处理。

- **Alarm State**：OK / ALARM / INSUFFICIENT_DATA；评价周期 `EvaluationPeriods` + `DatapointsToAlarm`（M of N，例如 12 个 1 小时点里 3 个超标）；`Period` 与 `Statistic`；Q141 就是 3 out of 12 + EC2 stop。
- **TreatMissingData**：`missing`（维持状态/视为缺失）、`notBreaching`（不触发）、`breaching`（按超标）、`ignore`；Q141 要求缺数据继续运行→notBreaching；绝不能选 breaching。
- **告警动作**：SNS、EC2 stop/terminate/recover、Auto Scaling、SSM OpsItem/Incident；动作按状态变化触发。
- **复合告警（Composite Alarm）**：用 AND/OR/AT_LEAST 组合多个子告警，抑制维护窗口/关联告警，减少噪声；适合“错误率高 AND 延迟高”等组合条件。
- **易错**：Alarm 的 Period 是统计窗口，不等于 EC2 指标采集频度；TreatMissingData 与 EvaluationPeriods 配置错会导致漏报/误停实例。

#### 28. CloudWatch 代理与自定义指标：为什么不能只靠默认指标？

**矛盾**：EC2 默认只给 CPU/网络等虚拟化层指标，看不到内存、磁盘使用率、进程数；业务还需要自定义指标（订单数、队列深度等）。

- **CloudWatch Agent（统一 agent）**：采集 OS 指标（内存、磁盘、swap、网络）、日志（logs 收集）、procstat（进程监控）；支持 StatsD/collectd 协议。配置文件来自本地或 **SSM Parameter Store**（`AmazonCloudWatch-` 参数）；EC2 需实例 profile 权限，on-prem 也能装。
- **自定义指标**：通过 `PutMetricData` 发送，带 namespace/dimensions/unit/StorageResolution；可由 Lambda/应用/日志 Metric Filter 生成。
- **区别**：agent 是“采集器”，把数据送 CloudWatch；`PutMetricData` 是 API；Metric Filter 是“从日志生成指标”；EC2 detailed monitoring 只是让内置指标变 1 分钟，不采内存。
- **易错**：Q300 要 NetworkIn（默认指标，60 秒需要 detailed）+ memory（agent）；不要以为开了 detailed monitoring 就有内存。

#### 29. 集中日志与跨账户归档：日志怎么跨账户汇聚且不被业务管理员删掉？

**矛盾**：每个业务账户各自保留日志，安全团队无法统一审计，业务管理员还可能删日志掩盖问题；需要独立日志归档账户 + 不可篡改保留。

**典型架构**：
1. **Log Archive Account**：专用账户，S3 桶开启版本控制、**Object Lock**（WORM 防删/防改）、KMS 加密、生命周期；桶策略只允许写入、禁止业务账户改删。
2. **CloudWatch Logs 跨账户订阅**：源账户日志组设置 **Subscription Filter** → 目标账户的 **Destination**（或 Kinesis Data Firehose/Stream）；目标账户 Destination policy/KMS 授权来源账户写入；Firehose 再写 S3。
3. **CloudTrail organization trail**：管理账户创建，自动覆盖所有成员账户，投递到 Log Archive 的 S3（可同时 CloudWatch Logs）。
4. **集中查询**：Athena 查询 S3、OpenSearch 搜索、Security Lake；注意 KMS key policy 允许各账户加密/解密。
5. **CloudWatch 跨账户 observability（OAM）** 是另一种：不复制日志/指标，中心账户直接查询源账户数据（下节）。
- **易错**：跨账户订阅失败先查 Destination policy/KMS；集中日志不是 CloudWatch 跨账户查询（后者不落同一个桶）。

#### 30. 跨账户可观测性与仪表盘：OAM、QuickSight 各自解决什么？

- **CloudWatch Cross-Account Observability（OAM）**：中心 **Monitoring Account** 创建 **Sink**；各 **Source Account** 创建 **Link** 关联 sink ARN，共享指定指标、日志组、X-Ray traces；中心可直接建 cross-account dashboard/alarm/Logs Insights 查询，数据不复制；常配 Organizations/StackSets 批量接线。
- **CloudWatch 跨区域/跨账户 Dashboard**：仪表盘可添加不同账户/区域的小部件；Dashboard Sharing 可给无 AWS 账户用户只读分享。
- **QuickSight + Athena + S3**：面向 BI/管理层报表/长期趋势，不是实时运维监控（Q243）；需要数据先落 S3/Glue 编目，Athena 查询，QuickSight 可视化。
- **集中日志归档 vs 跨账户观测**：归档是“复制到中心账户保存”，OAM 是“中心账户直接查源数据”；两者常并存。
- **易错**：OAM 是 CloudWatch 数据共享，不是 CloudTrail/Config 聚合器；QuickSight 不是看实时指标告警的默认服务。

#### 31. SLI / SLO 与业务指标监控：可靠性怎么量化？

- **SLI（Service Level Indicator）**：可测量的服务质量指标，例如可用性=成功请求数/总请求数；延迟=响应时间低于阈值的请求占比；吞吐/错误率等。它必须从用户视角定义。
- **SLO（Service Level Objective）**：内部目标，含指标、目标值、时间窗口、统计口径（如 30 天可用性 99.9%）。**SLA** 是对外合同的承诺（通常低于内部 SLO，留缓冲）。
- **Error Budget**：允许的不可靠预算 = 1 - SLO；预算消耗完说明发布需暂停/优先稳定性。
- **Burn Rate**：预算消耗速率；多窗口多燃烧率告警（如 1 小时消耗过快 + 6 小时持续消耗）比静态阈值更早发现重大故障。
- **业务指标**：订单/分钟、支付成功率等；可用 **Embedded Metric Format（EMF）** 把结构化日志直接变成 CloudWatch 自定义指标（不必写 Metric Filter 解析日志），再配 dashboard/alarm。
- **易错**：SLI 是测量、SLO 是目标、SLA 是合同；EMF 是日志结构化发指标的方式，不是日志存储。

#### 32. 日志保留导出与成本优化：日志越来越贵怎么治？

**矛盾**：日志量随时间线性涨，CloudWatch Logs 存储/查询按量收费；全部保留和全部查询很贵，全删又不满足审计/排障。

- **保留策略（Retention）**：每个 Log Group 设置 retention（默认 **Never expire**，会无限增长；按合规/排障需要设 7/30/90 天等）。
- **导出任务（Export Task）**：把历史日志导出到 S3（异步、有 12 小时限制? 主要是一次性/批量归档）；实时流走 **Subscription Filter → Firehose → S3**。
- **S3 分层**：Firehose 可做 Lambda 转换（如 gzip/Parquet），S3 生命周期转 Infrequent Access/Glacier/过期删除。
- **云日志类**：CloudWatch Logs **Infrequent Access** 存储类适合偶尔查询、降低存储成本（部分功能受限）。
- **查询成本**：Athena + 压缩/列式 Parquet + **分区投影**减少扫描量；CloudWatch Logs Insights 控制扫描时间范围/字段。
- **源头减量**：调整日志级别、过滤无用日志、采样、指标化汇总（metric filter/EMF）替代全文日志。
- **易错**：Retention 只影响 CloudWatch Logs 内保留，不会自动导出到 S3；Export Task 不是实时；日志导出到 S3 仍要自己管生命周期/加密/权限。

#### 33. 健康检查与合成监控：为什么需要 LB/Route53/Synthetics 多层检查？

**矛盾**：不同检查看到的故障面不同：DNS 层不知道后端应用是否正常、LB 健康检查不知道完整用户旅程、指标告警是事后被动；需要分层主动探测。

- **Route 53 Health Check**：从全球检查点探测端点（HTTP/HTTPS/TCP）、**Calculated Health Check** 合并子检查、CloudWatch Alarm Health Check（由指标阈值驱动）；和 failover 路由搭配做区域切换。
- **Target Group Health Check**：ALB/NLB 对每个 target 的 path/port/expected status/interval/timeout/healthy/unhealthy threshold；不健康目标被摘除。
- **ASG 健康检查类型**：ELB（使用 LB 健康判断）会在应用不健康时替换实例；EC2 只看虚拟化层。
- **CloudWatch Synthetics Canary**：定时运行脚本模拟浏览器用户旅程/API 调用/断言；输出 pass/fail、延迟、截图/日志/harness；可配 alarm；用于部署后切流量前验证/回滚（Q416）。
- **易错**：ALB health check 不模拟多步业务；Route 53 Health Check 不替代 LB；Canary 不等于负载测试（负载测试看容量极限，Canary 看功能可用性）。

---

#### 五、Domain 5：事件响应

**脉络**：先“发现异常”（监控/告警）→ 判断并分级（Incident/OpsCenter）→ 编排响应（Runbook/Automation/Step Functions）→ 修复/回滚/自愈 → 根因与复盘/演练。事件响应题的核心是**在压力下按流程、最小权限、可审计地恢复服务**。

#### 34. Run Command 与 Session Manager：远程运维为什么不再需要堡垒机和 SSH key？

**矛盾**：SSH 到机器需要开放入站端口、管理密钥、开公网/堡垒机；机器可能在私网/本地机房，且需要批量操作。

- **Run Command**：用 SSM Document 在目标（实例 ID/标签/资源组）批量执行命令；控制 **MaxConcurrency/MaxErrors**、超时、输出到 S3/CloudWatch Logs；一次性执行，不维持状态。
- **Session Manager**：无需堡垒机/入站端口/SSH key 的交互 shell（浏览器/CLI）；支持**端口转发**（`AWS-StartPortForwardingSession` 等文档）；会话日志可送 S3/CloudWatch Logs 审计；权限由 IAM 控制。
- **核心依赖**：SSM Agent 出站连接 + instance profile（EC2）或 Hybrid Activation（on-prem）；**Default Host Management Configuration** 可自动把账户内 EC2 纳管。
- **对比**：State Manager 负责按计划维持关联状态；Automation 是多步骤 runbook；Patch Manager 专门打补丁；Inventory 收集清单。
- **易错**：Run Command/Session Manager 不能用来“调度补丁”（用 Patch Manager/Maintenance Window）；Session Manager 不能批量推补丁（Q118 错项）；访问端口转发不等于开放安全组入站。

#### 35. 告警到工单与聊天自动化：告警从 CloudWatch 到人/系统怎么闭环？

**矛盾**：告警产生不等于有人处理；通知渠道太多会淹没在聊天/邮箱里；需要过滤、升级、工单记录和可追踪。

- **SNS**：主题订阅协议（Email/SMS/HTTP/HTTPS/Lambda/SQS）；**Subscription Message Filtering** 按消息属性筛选，让不同团队只收自己关心的告警；SNS 是 fan-out 广播。
- **AWS Chatbot**：把 SNS/EventBridge 消息接入 Slack/Microsoft Teams，支持通道内审批/命令（受权限约束）。
- **Incident Manager**：Response Plan 定义联系人与**升级策略（Escalation）**、通知渠道；与 CloudWatch Alarm/EventBridge 集成创建 Incident。
- **工单/变更**：EventBridge → Lambda 调 ServiceNow/Jira API；OpsCenter OpsItem 记录状态/严重度/关联资源；EventBridge 规则可以做事件路由与归档重放。
- **易错**：SNS 直接发邮件给多人没有过滤/升级/Owner；Chatbot 需要 IAM 权限与配置；订阅筛选靠消息属性，不是 SQL。

#### 36. 事故分级与运行手册：为什么要分级、要 Runbook？

**矛盾**：不同故障的影响面和紧急度不同，统一按最高级别响应会浪费资源，按最低级别会让重大事故没人管；响应要靠预先定义的角色/流程，而不是临场发挥。

- **OpsCenter / OpsItem**：记录运维事项的状态、严重度、来源、关联资源；可配置 runbook 自动收集诊断信息；适合日常运维事项/工单。
- **Incident Manager**：面向事故响应，记录事故时间线（Timeline）、影响范围、参与人、沟通记录；支持 **Severity** 分级、**Response Plan** 自动通知/升级、事后分析；偏“战情室”流程。
- **运行手册（Runbook）**：自动步骤可用 SSM Automation 文档（可审批/条件/调 API）；人工步骤文档需包含负责人、验证标准、回滚路径。事故等级决定通知范围/响应时限（如 SEV1 全公司/立即）。
- **易错**：OpsCenter 是事项管理，Incident Manager 是事故响应；Runbook 不是只写“重启服务”，要有验证和回滚；事故严重度按业务影响不是按技术难度。

#### 37. 自愈与故障转移：什么该自动恢复，什么不能盲目重启？

**矛盾**：自动恢复减少 MTTR，但如果反复重启坏的实例/主库会扩大故障（例如 OOM 循环、数据不一致），需要健康判断与隔离。

- **实例自愈**：ASG 健康检查类型 ELB + Replace Unhealthy 自动替换不健康实例（注意 health check grace period 让启动慢的应用不被误杀）；EC2 底层硬件故障用 **CloudWatch StatusCheckFailed_System + EC2 Auto Recovery**（保留实例/EBS），不使用 ASG 时也能恢复。
- **应用/服务自愈**：ECS 部署断路器/health check 重启任务；Lambda 异步重试/DLQ；Step Functions 重试/补偿；EventBridge→Lambda/SSM Automation 根据告警/事件修复。
- **数据库/区域自愈**：Aurora/RDS Multi-AZ 自动 failover；Route 53 failover 到健康区域；Aurora Global Database 手动/自动化提升；S3 多区域接入点切换。
- **安全自愈**：GuardDuty finding→EventBridge→Lambda 隔离/终止；Config 发现不合规→SSM Automation 修复。
- **护栏**：健康检查阈值/Grace Period、断路器、alarm rollback、幂等（重复事件不重复执行）、停止条件；避免无限重启循环。
- **易错**：ASG 健康检查用 EC2 不会替换应用挂掉的实例；EC2 Auto Recovery 只适合实例/硬件级故障，不能修复应用配置错误。

#### 38. 根因分析与故障定位：排错顺序怎么建立？

**矛盾**：故障现象（延迟高/5xx）只是一层；原因可能在 API 变更、配置、网络、依赖、容量、权限；没有数据链会靠猜。

- **先看变更/事件**：CloudTrail Event History/org trail 查谁改了什么 API；AWS Health 查区域服务事件；CloudFormation/Config 时间线查配置变化。
- **再看链路/指标**：CloudWatch 指标/告警、X-Ray/OpenTelemetry service map 找慢环节；Container Insights/Prometheus 看容器资源；Lambda metrics/logs。
- **网络**：VPC Flow Logs 看 ACCEPT/REJECT、五元组/源目的/端口；Route 53/TG 健康检查；安全组/NACL。
- **应用日志**：CloudWatch Logs Insights 按 trace id/请求 id 关联；日志 metric filter；错误聚合。
- **数据库**：Performance Insights、RDS/Aurora 指标、慢查询/锁；DevOps Guru 主动异常检测 + 建议（Q357）。
- **排错顺序**：确认影响范围（单 AZ/单服务/全区域）→ 最近变更（配置/部署/权限）→ 健康检查/依赖状态 → 指标/日志/trace 定位 → 修复并验证/回滚。
- **易错**：只看监控指标不看变更；把相关性当根因；忽略配额/依赖限流。

#### 39. ECS 与 EKS 故障排查：为什么 Pod/Task 起不来？

**ECS 排错**：
- Service Events + 任务 **stoppedReason**；停止原因：`EssentialContainerExited`、**Exit Code 137**（OOM/内存超限被杀）、`CannotPullContainerError`（镜像不存在/权限/网络/ECR endpoint）、`ResourceInitializationError`（ENI/SSM/网络接口失败）、任务启动超时。
- ALB health check 失败：检查 security group（ALB→task 端口）、target group path/port/健康检查 grace period；任务反复启停先给 grace period（Q332）。
- 服务事件：无法放置任务（CPU/内存不足）、IAM 角色权限、CloudWatch Logs 驱动配置、Fargate 平台版本/capacity。

**EKS 排错**：
- **Pod Pending**：调度失败（CPU/内存 requests 不足、nodeSelector/affinity/taints、PVC 未绑定）；Describe Pod events。
- **CrashLoopBackOff**：应用启动失败/配置错误/依赖不可达；看容器日志/events；Exit 137 OOMKilled。
- **ImagePullBackOff**：镜像地址/权限/ECR access；私有仓库需要 imagePullSecrets/IRSA/Pod Identity。
- **节点加入失败**：VPC 子网与 `172.17.0.0/16` 重叠（Q396）；节点 IAM role/安全组/VPC DNS；控制面日志（API/audit/authenticator/controllerManager/scheduler）默认未开启，需要时手动启用。
- **访问权限**：控制面通过 EKS access entries / aws-auth ConfigMap 映射 IAM role/K8s user；跨账户部署角色要配置 access entry（Q125）；Pod 级 AWS 权限用 Pod Identity/IRSA，不是节点角色。
- **可观测性**：Container Insights、ADOT/CloudWatch agent sidecar、EKS control plane logs、Prometheus。

#### 40. 变更失败回滚：为什么回滚不只是“部署上一版”？

**矛盾**：代码可回滚，但数据库 schema、已写入的数据、外部副作用、消费者消息不一定能回滚；不设计回滚的发布等于没有退路。

- **部署层回滚**：CodeDeploy 自动回滚（失败/告警触发）到 Last Known Good Revision；ECS deployment circuit breaker/health check 回滚；CloudFormation stack rollback/continue update rollback；Beanstalk 回滚；蓝绿保留旧环境直接切回。
- **发布与发布解耦**：Feature Flag/AppConfig 开关先关功能止血，不一定回滚部署；路由权重切回。
- **数据库向后兼容**：迁移采用 expand-contract（先加新列/双写，再迁移，最后删旧列），保证旧代码和新代码同时能工作；避免不可逆数据迁移；大版本升级要有回退路径。
- **状态/队列**：幂等消费、DLQ 保留失败消息、Saga/补偿事务、事件版本兼容。
- **验证**：回滚后检查健康检查/关键业务指标；记录回滚原因；云上不要手工改 prod 绕过流水线，防止漂移。
- **易错**：只有“重新部署旧版本”不是完整回滚方案；回滚不应依赖手动登录每个实例。

#### 41. 灾难恢复演练与事后复盘：备份存在 ≠ 能恢复

**矛盾**：恢复目标（RTO/RPO）和成本成正比；平时不演练，真故障时发现备份不可用/权限缺失/步骤错误；复盘若变成追责，大家会隐瞒真相。

- **四种 DR 策略**（RTO/成本递增）：Backup & Restore（最便宜最慢）→ Pilot Light（只保留核心数据/配置/预置镜像）→ Warm Standby（缩小版生产持续运行）→ Multi-Site Active/Active（多活，最高可用最高成本）。
- **RTO** = 恢复所需最长可接受时间；**RPO** = 最多可容忍的数据丢失量；选择策略时先定 RTO/RPO，再算成本。
- **演练**：定义范围、成功标准、停止条件/回滚；用 AWS FIS 注入故障（延迟/实例终止/AZ 故障）；Game Day；**AWS Resilience Hub** 评估应用弹性并给建议；演练后用 CloudWatch/指标/日志验证恢复时间和数据恢复点。
- **事后复盘（Blameless Postmortem）**：无指责地还原时间线、影响、根因（技术/流程/组织）、做得好的地方、可执行改进项（有 Owner/截止日期）并跟踪闭环。
- **易错**：有备份不等于可恢复（要恢复演练）；RTO/RPO 是业务指标，不是技术指标；DR 演练不应影响真实用户，要有停止条件。

---

#### 六、Domain 6：安全与合规

**脉络**：安全题围绕五个问题：**身份是谁（IAM/Identity Center/联邦）→ 能做什么（策略/SCP/边界）→ 资源怎么保护（KMS/SG/WAF/Macie）→ 怎么持续发现与响应（Inspector/GuardDuty/Config/Security Hub）→ 怎么审计与取证（CloudTrail/日志/Object Lock）**。供应链安全是“代码进入生产前”的信任链。

#### 42. IAM Identity Center 与身份联合：为什么不让每个人在每个账户建 IAM 用户？

**矛盾**：100 个 AWS 账户、几百员工，逐账户建 IAM 用户/密钥不可管理，离职删账号也容易漏，跨账户权限组合复杂。

- **外部 IdP + 联邦**：公司 IdP（Okta/Azure AD 等）通过 **SAML 2.0** 做身份认证；**SCIM** 自动把用户/组同步到 Identity Center（入职/离职自动预置/取消预置），减少手工。
- **Permission Set**：在 Identity Center 定义一组权限（对应 AWS 托管/自定义策略），分配到用户/组和账户/OU；Identity Center 在各账户创建对应 IAM Role；用户登录 Access Portal 或 CLI/控制台 SSO 获取临时凭证。
- **属性访问控制**：可把用户属性/session tags 传给 IAM 做 ABAC；**MFA** 在 Identity Center 统一强制。
- **组织管理**：Identity Center 在管理账户启用或委派管理员到独立账户（Q270）；permission set 用 `AWSSSOMemberAccountAdministrator` 管理成员账户；`DirectoryAdministrator` 偏目录/用户管理，不满足最小权限。
- **对比**：Cognito 面向外部客户应用；IAM Identity Center 面向内部 workforce；单个 AWS 账户内服务角色仍由 IAM role 承担。
- **易错**：Identity Center 不是“每个账户各自建用户”；权限集分配不改变 IAM 策略求值模型，只是角色生成器；委派管理员要在管理账户注册。

#### 43. IAM Access Analyzer：怎么知道权限“过大/不必要”？

**矛盾**：策略写太宽有风险，写太窄又影响功能；人工审查成百上千资源策略不现实。

- **External Access Analyzer**：分析资源策略/角色信任策略，找出可被**信任区域（Zone of Trust）之外**访问的资源（S3 桶、KMS、SQS/SNS、IAM role、RDS snapshot、ECR 等）；发现的是“外部可访问”，不是运行时攻击。
- **Unused Access Analyzer**：分析 IAM role/user/权限/访问密钥的实际使用，找出长时间未使用的权限/凭证，帮助最小权限和清理。
- **Policy Validation**：检查 IAM 策略语法、JSON 结构、安全最佳实践（过度权限、通配符等）。
- **Policy Generation**：基于 CloudTrail 活动历史自动生成最小权限策略草案。
- **Custom Policy Checks / Access Previews**：自定义策略断言检查（拒绝特定权限组合）；Access Preview 在修改资源策略前预览外部访问影响。
- **Archive Rules**：将已知可接受的 finding 归档，减少噪声。
- **注意**：Access Analyzer 只分析/建议，不自动修改权限；它也不是“用户活跃排行”（Q320）；Q186 用它的已使用服务清单来做 SCP allow-list。
- **易错**：External Access 关注“谁能从外部访问”，Unused Access 关注“内部权限/凭证是否闲置”，二者不同。

#### 44. KMS 与 ACM：加密密钥和 TLS 证书不是同一件事

**KMS**：
- **CMK（Customer Managed Key）** 是你控制的密钥；**AWS managed key** 由服务生成管理，key policy 不能改、不能跨账户共享。
- **Key Policy** 是 KMS 的根授权（资源策略）：决定谁能用密钥；默认 key policy 可允许账户 root 通过 IAM 策略委派；跨账户必须 key policy 显式授权目标账户/角色，配合调用方 IAM `kms:Decrypt`/`GenerateDataKey`。
- **Envelope Encryption**：用 KMS 生成/加密 **Data Key**，再用 Data Key 加密大数据；避免每次加密大数据都调用 KMS。
- **Grants**：临时给某个 principal 使用密钥的细粒度授权（可撤销）；**Multi-Region Key** 可在多区域复制同一密钥材料，解密跨区域数据；自动轮换（CMK 密钥材料）由 KMS 管理。
- **S3 SSE-S3 vs SSE-KMS**：SSE-S3 用 S3 管理密钥，无 KMS key policy；SSE-KMS 用 CMK 控制权限、审计与跨账户授权。

**ACM（AWS Certificate Manager）**：
- 提供/管理 **TLS 证书**（公有证书用于 ALB/API Gateway 等，CloudFront 证书需签在 us-east-1；私有 CA 给内部服务）；支持 DNS/Email 验证、自动续期；导入证书需自己负责续期。
- **ACM 管证书**（HTTPS 身份），**KMS 管加密密钥**；不要混淆。

**易错**：跨账户无法用 AWS managed key / SSE-S3 key policy 授权；KMS key policy 改错导致“IAM 有权限但 KMS 拒绝”；证书过期是 TLS 问题不是 KMS。

#### 45. Amazon Macie：怎么知道 S3 里有没有敏感数据？

**矛盾**：S3 数据湖对象海量，靠人工抽查发现 PII/密钥/信用卡不现实；但扫描全部数据成本很高，需要范围控制。

- **Automated Sensitive Data Discovery**：对选定 S3 桶做敏感数据发现；使用**托管数据标识符（Managed Data Identifiers）**识别 PII/财务/凭证等类别，也支持**自定义数据标识符**（正则/关键词/自定义），以及**Allow List（允许列表）**排除误报；
- **Findings**：分两类：**Sensitive Data Findings**（对象里发现敏感数据）和 **Policy Findings**（桶安全配置风险，如公开访问、未加密、跨账户共享）；可发 EventBridge/Security Hub。
- **多账户管理**：Security/管理账户通过 Organizations 成为 Macie delegated administrator，统一管理成员账户；可按组织统计。
- **成本优化**：按扫描数据量计费，所以 Q169 排除 CloudTrail 日志桶、按标签/前缀/对象大小/修改时间筛选发现任务范围。
- **对比**：Inspector 扫漏洞、GuardDuty 检测威胁、Config 检查配置规则、Macie 发现 S3 内容敏感数据；Macie 不删文件，响应由 EventBridge/Lambda 做。

#### 46. WAF、Shield 与 Network Firewall：三种网络防护层怎么分工？

**矛盾**：攻击发生在不同层：L3/L4 DDoS、L7 Web 攻击（SQLi/XSS）、VPC 内东西向流量；单一服务无法覆盖。

- **AWS WAF（L7）**：Web ACL 关联 ALB/API Gateway/CloudFront/AppSync；规则：托管规则组（OWASP 等）、**Rate-Based Rules**（按 IP/header 计数限速）、IP Set、自定义规则；日志送 CloudWatch Logs/S3/Firehose（WAF log group 名必须 `aws-waf-logs-` 前缀）；可配合 Firewall Manager 组织级统一管理。
- **AWS Shield**：**Standard** 自动防护 L3/L4 DDoS（免费内置）；**Shield Advanced** 付费，提供增强 DDoS 防护、DDoS Response Team、费用保护、健康检查感知、组织级自动响应；不是 WAF（不做应用层规则）。
- **AWS Network Firewall（VPC 层）**：在 VPC 边界做有状态/无状态规则组、Suricata 兼容 IPS/IDS、TLS 检查/域名过滤；用于检查进出 VPC、跨 VPC/on-prem 流量；与 WAF（Web 应用入口）和 SG/NACL（实例/子网）不同层。
- **Firewall Manager**：跨账户统一管理 WAF/Shield/SG/NACL/DNS Firewall 策略，自动关联新资源（Q8）。
- **易错**：WAF 不能防 DDoS 容量攻击；Shield 不做 SQL 注入拦截；Network Firewall 不替代安全组。

#### 47. 流水线供应链安全：怎么防密钥泄露、制品被篡改、依赖被投毒？

**矛盾**：CI/CD 是特权路径——能改代码/推镜像就可能改生产；长期 access key、未验证的第三方依赖/制品都是攻击入口。

- **身份与短期凭证（OIDC Federation）**：GitHub Actions/GitLab 等通过 OIDC 向 AWS STS 调 `AssumeRoleWithWebIdentity`，不再放长期 AWS access key；IAM Role trust policy 用 OIDC provider + **`:sub` 条件**限定具体仓库/分支（如 `repo:org/repo:ref:refs/heads/main`），并限制 `aud`。
- **制品完整性**：S3 artifact bucket 开版本控制 + KMS 加密 + 桶策略只允许流水线角色写；制品签名（AWS Signer / cosign）且部署前验证签名；不可变版本/标签防覆盖。
- **依赖安全**：CodeArtifact 做依赖代理、**package origin controls**（限制外部源/内部源/发布）、版本不可变策略；防止 **dependency confusion/依赖投毒**；CodeBuild/ECR 镜像扫描减少漏洞。
- **最小权限**：CodeBuild/CodePipeline role 只给必要动作；分离构建/部署角色；跨账户部署用目标角色 trust + 条件。
- **区别**：OIDC 解决“身份认证和短期凭证”，签名解决“制品完整性”，两者防的威胁不同，不能互相替代。
- **易错**：GitHub OIDC 不是把 IAM 用户 access key 放进 GitHub Secrets；trust policy 的 Principal 是 OIDC provider（不是整个 AWS 账户），并用 `:sub`/`:aud` 条件限制仓库与分支。

#### 48. 审计与取证：出事后怎么证明“谁做过什么”，以及证据怎么保全？

**矛盾**：运行时日志可能被篡改/删除，证据链不完整无法追责/满足合规；取证要尽量不污染原环境。

- **CloudTrail**：管理事件/数据事件；**CloudTrail Lake/Event Data Store** 支持对日志做 SQL 查询、长期留存（比 Athena 自管更整合）；**Log File Validation** 校验日志未被篡改；组织跟踪集中投递。
- **不可变留存**：S3 **Object Lock**（WORM）防止删除/覆盖；版本控制 + MFA Delete；日志归档账户桶策略禁止业务账户删改；KMS 加密保护。
- **分析**：Athena 查 S3 日志（分区投影）；CloudWatch Logs Insights；VPC Flow Logs 看网络连接；OpenSearch 搜索。
- **取证快照**：被入侵的 EC2/EBS 先把 EBS 卷做**快照**并复制到隔离的取证账户，挂载到干净实例只读分析；保留内存/日志/元数据，记录证据链/哈希/时间线；不要直接在原实例删证据。
- **其他**：GuardDuty/Detective 调查；Security Hub 聚合；Config 配置时间线补充资源变更；AWS Health 事件；S3 server access logs 对象访问明细。
- **易错**：CloudTrail 不是资源配置历史（Config）；删除原实例前先取证；Object Lock 合规模式连管理员也不能删；CloudTrail Lake 的 SQL 查询与 Athena 查询 S3 不同但要能选对场景。

---

#### 结语：怎么用这份补全材料

1. 先看 `Part 3.5（96 考点覆盖全检）` 找到自己最陌生的知识点；
2. 在本文按领域读到对应小节，先理解“矛盾/机制”，再看考试判断；
3. 回到 `06_错题选项逐项解析` 或 `11_新增错题补充` 做对应题，用“为什么这个选项不满足机制/约束”解释；
4. 仍不清楚的缩写回到 `Part 3.4（概念答疑）` 查术语；
5. 考前只保留 `05_复习脑图`、`08_六天冲刺计划` 和每篇的“易错/对比”句。

*配套：`Part 3.5（96 考点覆盖全检）`、`Part 3.4（概念答疑）`、`Part 4.3（旧 132 错题逐题解析）`、`Part 3.7（AWS 设计背景与文档索引）`。*



---

## 3.6 新考点评估与学习材料（2026-12-29 快照）




### 未覆盖新考点评估与学习材料（读懂版）

> 2026-12-29 更新：14 个原“仅在未作答题目出现”的新考点种子题已全部完成，知识点覆盖达到 **91/91**。种子题结果：**5 对**（Q156、Q416、Q355、Q243、Q15）/ **9 错**（Q112、Q80、Q375、Q341、Q73、Q265、Q182、Q433、Q320）。新增错题讲解见 `archive/11_新增错题补充_2026-12-29.md（历史快照）`；累计 132 道错题逐项解析见 `Part 4.3（旧 132 错题逐题解析）`。
>
> 本文档按“先讲场景和原理，再给选择规则”重写，避免只背结论。

#### 一、结论：为什么要先补这 14 个考点

- 477 题题库对应 91 个有题目的知识点；初始复盘时已作答 239 题只覆盖了 77 个，有 **14 个知识点只在未作答题里出现**（共 19 题）。
- 也就是说，如果只做已做过的题，这 14 个点永远不会被检验；它们会在考试中以“完全没见过的题”出现。
- 现在 14 个点各做了 1 道种子题，覆盖达到 91/91；但种子题本身 5 对 / 9 错，说明“见过”不等于“会做”，错题要回到 06/11 按选项复盘。
- 另有 5 道同考点备选题在 2026-12-29 时仍未作答：**Q196、Q165、Q337、Q86、Q60**；2027-01-01 已全部完成，可作为二刷验证题。
- 知识库还有 5 个没有任何题目的考点（只能看知识库）：可变与不可变部署模式、AppConfig 配置与功能开关、Elastic Disaster Recovery 灾备复制、事故分级与运行手册、灾难恢复演练与事后复盘。

#### 二、14 个新考点：按领域读懂

#### 01_SDLC自动化

#### 1. Git 分支策略与 Trunk-based 开发（Q156）
**场景**：团队从一个人写代码变成多人协作，要用测试分支和生产分支自动部署。
**原理**：Git 模型本身支持分支和合并；GitHub/CodeCommit 用 `main` 分支放生产代码、`testing` 分支放测试代码、`feature` 分支开发新功能，通过 Pull Request 合并；S3 版本控制不是 Git 分支模型，也没有 PR。
**选择规则**：看到“多人协作 + 分支 + PR + 测试/生产环境”→ CodeCommit/Git 分支策略；PR 流水线用 PARALLEL，主分支用 QUEUED（Q410）。
**易错点**：不要用“多个 S3 桶 + Lambda 推进版本”冒充分支策略。

#### 02_配置管理与IaC

#### 2. UpdatePolicy 与 Auto Scaling 组更新（Q112）
**场景**：CloudFormation 改了 UserData，但实例里的 Apache 启动失败，栈却显示 `UPDATE_COMPLETE`，ALB 标记全部 unhealthy。
**原理**：CloudFormation 控制面只看到“EC2/ASG 资源更新 API 成功”，看不到实例内脚本是否成功。所以要让实例执行 `cfn-signal` 回传 SUCCESS/FAILURE，并在 ASG 资源加 `UpdatePolicy: AutoScalingRollingUpdate + WaitOnResourceSignals`，CloudFormation 才会等信号；脚本失败则栈更新失败/回滚。
**选择规则**：题干出现“UserData 失败但栈成功/ALB unhealthy，要让栈失败或等待”→ cfn-signal + WaitOnResourceSignals；CloudWatch alarm 或 ASG lifecycle hook 不会让 CloudFormation 栈等待。

#### 3. cfn-init 与 cfn-signal 实例引导（Q80、Q196）
**场景**：配置文件和基础设施代码一起放在源码控制里；模板改了配置后，要尽快同步到所有实例；或者改了 UserData 但已运行的实例没更新。
**原理**：
- `AWS::CloudFormation::Init` metadata 里放配置文件/安装步骤；
- `cfn-init` 在实例启动时按 metadata 执行；
- `cfn-hup` 常驻实例，监听 metadata 变化并重放；
- `cfn-signal` 回传成功/失败给 CloudFormation；
- UserData 只在首次启动执行，改模板不会让运行中实例重跑。
**选择规则**：配置随源码走 + 启动时应用 → CloudFormation Init metadata + cfn-init；模板更新后同步运行中实例 → cfn-hup 或 SSM State Manager Association（Q196 的另一个正确动作）。
**易错点**：launch template 里放配置但不配 cfn-init/cfn-hup 不会自动更新旧实例；SSM Resource Data Sync 是同步清单数据，不是下发配置。

#### 03_弹性云方案

#### 4. 故障隔离与混沌工程 / AWS FIS（Q375）
**场景**：在 CodePipeline 里集成故障注入实验（FIS experiment template）。
**原理**：AWS Fault Injection Service（FIS）是故障注入服务，实验模板描述要注入的故障；CodePipeline 没有原生 `AWS FIS` action 类型，所以用 **Lambda action** 调用 `fis:StartExperiment`，给 Lambda 最小启动权限，作为流水线的一个阶段。
**选择规则**：pipeline 集成 Lambda 调用 FIS；EventBridge Scheduler 是异步的、CodeBuild 太重、导出模板到 S3 没意义。

#### 04_监控与日志

#### 5. CloudWatch 指标流 / Metric Streams（Q341）
**场景**：把多个应用的性能和自定义指标转换后存到 S3，并自动包含以后新增的指标。
**原理**：CloudWatch **metric stream** 是**指标**的持续推送通道，目标可以是 Firehose/S3/第三方；可按 namespace/metric 过滤并自动包含新指标；Firehose 挂 Lambda 做转换，再送 S3。
**选择规则**：指标 → Metric Stream → Firehose → Lambda → S3；**Metric Filter** 是日志生成指标；**Subscription Filter** 是转发日志。
**易错点**：不要选 Logs subscription filter（处理日志）；也不要只做 metric filter（只是生成指标，不是导出指标流）。

#### 6. 健康检查与合成监控 / CloudWatch Synthetics（Q416）
**场景**：每次部署后，要把流量切到新版本之前验证关键用户旅程和 API 端点，失败自动回滚。
**原理**：CloudWatch **Synthetics Canary** 是按计划运行的 Node.js/Python 脚本，模拟浏览器操作、API 调用和断言；失败可触发 CloudWatch alarm；ECS/CodeDeploy 部署可用 alarm 做回滚。
**选择规则**：主动模拟完整用户旅程/API → Canary；ALB health check 只探单个 target 的 HTTP/TCP，覆盖不了多步业务；X-Ray 是追踪分析，不是主动探测。

#### 7. 日志加密与敏感数据保护（Q355）
**场景**：日志里有员工号 `Emp-XXXXXX`，工程师有日志读取权限但不能看到员工号，要尽量少运维。
**原理**：CloudWatch Logs **data protection policy** 支持自定义 data identifier（正则 `Emp-\d{6}`）自动 mask 新写入日志；授权人员需要 `logs:Unmask` 才能解掩码，因此给工程师 IAM Deny `logs:Unmask`。
**选择规则**：CloudWatch Logs data protection policy + 自定义 data identifier + Deny `logs:Unmask`；不要写 Lambda 重写/转存 S3+Macie（运维高）；KMS 加密不等于内容脱敏；已有日志不追溯。

#### 8. 跨账户可观测性与仪表盘（Q243）
**场景**：应用有 API 可拉 workload metrics，要审计、分析、可视化。
**原理**：EventBridge 定时 → Lambda 调 API → 存 S3；Glue crawler 编目 S3 数据；Athena 建视图查询；QuickSight datasets/analysis 做仪表盘。S3 便宜可长期留原始 metrics；Athena 无服务器 SQL；QuickSight 做 BI。
**选择规则**：ACE（定时 Lambda→S3；Glue crawler→Athena views；QuickSight dashboard）；不要 DynamoDB stream 或 CloudWatch custom widget 调 Lambda 查 Athena。

#### 05_事件响应

#### 9. Auto Scaling 活动与生命周期排查（Q73、Q165）
**场景**：新实例启动前要从 S3 下载处理大量数据，启动慢，想省成本并缩短就绪时间（Q73）；ASG 用的自定义 AMI 被删，扩容失败（Q165）。
**原理**：
- Warm Pool 可预先准备实例；**Stopped** 状态实例比 Running 便宜；
- `autoscaling:EC2_INSTANCE_LAUNCHING` lifecycle hook 让实例在完成应用准备前保持 pending，应用就绪后再 CompleteLifecycleAction。
- AMI 被删：从仍在运行的实例创建新 AMI → 新 launch template 使用新 AMI → 更新 ASG launch template。
**选择规则**：Q73 选“Stopped warm pool + launching lifecycle hook”；不要 Running（成本高）、不要只增大 max、不要 Standby。Q165 不要从公共 AMI 重建（丢应用），也不需要先把 desired=0。

#### 10. Lambda 与 Step Functions 修复编排（Q265、Q337）
**场景**：每条记录是多步顺序处理，每步 ≤5 分钟，一步失败不想从头重跑（Q265）；S3 写对象要并行执行多个处理任务（Q337）。
**原理**：Step Functions 用状态机把步骤拆成 state；每个 state 有 retry/catch 和持久化状态，失败只需重试失败 state；`Parallel` state 并行分支；Standard 工作流长时/恰好一次（最长 1 年），Express 高吞吐短时（≤5 分钟、至少一次）。EventBridge 规则可**直接**启动 Step Functions，不需要中间 Lambda。
**选择规则**：Q265 选 Step Functions tasks + Lambda；不要 Kinesis 解耦、单体容器；Q337 选 EventBridge 直接启动状态机 + Parallel（A/D）。

#### 11. Trusted Advisor 与服务配额监控（Q182）
**场景**：多个团队共享账户，资源接近服务配额时要通过第三方 API 告警，开发量最少。
**原理**：Trusted Advisor 提供服务配额/最佳实践检查；定期 Lambda 调用 `RefreshTrustedAdvisorCheck` 刷新检查；EventBridge 规则匹配 Trusted Advisor 事件 → Lambda 通知第三方 API。
**选择规则**：Trusted Advisor + RefreshTrustedAdvisorCheck + EventBridge；不是 AWS Health Dashboard（服务事件/维护通知）、不是 Config 自定义规则、不是自己遍历资源。

#### 06_安全与合规

#### 12. Secrets Manager 凭证轮换（Q433）
**场景**：所有员工通过 Parameter Store 读取密钥/参数；密钥每 60 天自动轮换；应用需要 ElastiCache Redis 口令。
**原理**：Parameter Store 没有内置自动轮换；Secrets Manager 有 rotation Lambda 模板（ElastiCache Redis 有专用模板）或托管轮换；应用可继续通过 Parameter Store 保留路径 `/aws/reference/secretsmanager/<secret-name>` 引用 Secrets Manager 中的密钥。
**选择规则**：密钥存 Secrets Manager + rotation Lambda 模板 + 60 天 + rotation window；不要把密钥创建在 Parameter Store，不要自己写 Lambda 轮换（除非题目要求自定义）。

#### 13. 安全组与网络 ACL 设计（Q15、Q86）
**场景**：
- Q15：实例不能访问互联网，但启动时要下载应用制品；
- Q86：20 个团队、各自账户、VPC 都是同一个 CIDR `192.168.0.0/22`，微服务之间必须 HTTPS 私网互通。
**原理**：
- 安全组是实例/ENI 级、**有状态**、只 Allow；NACL 是子网级、**无状态**、支持 Allow/Deny、按编号匹配，返回流量需放行临时端口；
- 无公网访问 S3：把制品放 S3，建 **S3 gateway VPC endpoint** + 路由表 prefix list，实例用 IAM instance profile 读 S3；NAT/IGW 都会给公网路径，不合规；
- CIDR 重叠导致 VPC peering/Transit Gateway 路由冲突：用 **AWS PrivateLink**（每个 VPC 建 NLB + VPC endpoint service，其他账户建 endpoint 并订阅，用 endpoint DNS 通信）。
**选择规则**：Q15 选 C（S3 gateway endpoint + instance profile）；Q86 选 B（NLB + PrivateLink endpoints）。

#### 14. 审计与取证（Q60、Q320）
**场景**：分析 S3 视频访问模式（Q60）；组织内所有账户找 top 使用用户和角色（Q320）。
**原理**：
- S3 server access logging 记录对象访问明细，日志落 S3，Athena 建外部表用 SQL 分析（Q60）；不需要 Aurora/Lambda 每个事件处理。
- CloudTrail organization trail 由管理账户创建，投递到 S3；Athena 建带 partition projection 的表查询 `userIdentity` 等字段 → 全组织 top users/roles（Q320）。
**选择规则**：S3 访问模式 → server access logs + Athena；全组织 API 使用排行 → CloudTrail org trail + Athena；不是 Access Analyzer unused access（分析权限使用，不是活跃排行）、不是 Organizations service access report。

---

#### 三、19 道专项题答案与理由（完整题干见主工作簿 `15_新考点专项题`）

| 题号 | 考点 | 答案 | 一句话理由 |
|---|---|---|---|
| Q156 | Git 分支策略 | A | CodeCommit main 生产、testing 测试、feature+PR；S3 不是 Git |
| Q112 | UpdatePolicy | A | cfn-signal + WaitOnResourceSignals 让栈等 UserData 结果 |
| Q80 | cfn-init/hup | D | CloudFormation Init metadata + cfn-init 启动 + cfn-hup 轮询 |
| Q196 | cfn-init/SSM State Manager | BE | 运行中实例不重跑 UserData：用 cfn-init/hup 或 State Manager |
| Q375 | FIS 混沌 | C | CodePipeline 无原生 FIS action，用 Lambda action 调 StartExperiment |
| Q341 | Metric Streams | A | 指标流→Firehose→Lambda 转换→S3，自动包含新指标 |
| Q416 | Synthetics | D | Canary 模拟用户旅程，失败 alarm 触发 ECS 回滚 |
| Q355 | Logs 数据保护 | A | data protection policy 正则 mask + Deny logs:Unmask |
| Q243 | 跨账户可观测性 | ACE | 定时 Lambda→S3；Glue crawler→Athena；QuickSight dashboard |
| Q73 | ASG warm pool | A | Stopped 预热池 + launching lifecycle hook，应用就绪再放行 |
| Q165 | ASG 故障排查 | ABE | 从运行实例建新 AMI → 新 launch template → 更新 ASG |
| Q265 | Step Functions | D | 多步骤拆 state，失败只重跑失败步骤 |
| Q337 | Step Functions/EventBridge | AD | EventBridge 直接触发状态机；Standard/异步 Express + Parallel |
| Q182 | Trusted Advisor 配额 | B | 定时 RefreshTrustedAdvisorCheck + EventBridge 事件 → Lambda 通知第三方 |
| Q433 | Secrets Manager 轮换 | D | Secrets Manager rotation Lambda 模板 + 60 天；Parameter Store 保留路径引用 |
| Q15 | VPC 端点/私有访问 | C | S3 gateway endpoint + instance profile，无公网 |
| Q86 | PrivateLink | B | 重叠 CIDR 用 NLB + PrivateLink endpoint |
| Q60 | S3 access logs | B | S3 server access logging + Athena 外部表分析访问模式 |
| Q320 | CloudTrail 审计 | C | 组织跟踪 + Athena partition projection 查 top users/roles |

**种子题实测**（2026-12-29）：Q156、Q416、Q355、Q243、Q15 正确；Q112、Q80、Q375、Q341、Q73、Q265、Q182、Q433、Q320 错误 → 错题优先看 `archive/11_新增错题补充_2026-12-29.md（历史快照）`。

---

#### 四、低覆盖预警（已做但题量少/正确率低）

这些不是“完全没考到”，但已答题少、未答多，还需要补：

| 领域 | 考点 | 总题 | 已答 | 未答 | 备注 |
|---|---|---:|---:|---:|---|
| 01 | 源码仓库与 CodeConnections 集成 | 10 | 1→3 | 7 | Q16/Q69 新错题；Q106 旧错 |
| 03 | Application Auto Scaling 与 Lambda 并发 | 7 | 1 | 6 | Q211 错；RDS Proxy/并发 |
| 03 | ECS 与 EKS 容器弹性 | 7 | 2 | 5 | Q282/Q162 错；HPA/VPA/指标采集 |
| 03 | 数据库故障转移与切换演练 | 6 | 1 | 5 | Q255 错；Aurora Global Database vs 多区 |
| 01 | CodeDeploy 与 Auto Scaling 组集成 | 4 | 1 | 3 | Q152 错 |
| 04 | CloudWatch 代理与自定义指标 | 4 | 1 | 3 | Q300 新错；内存需 agent，NetworkIn 默认指标 |
| 05 | EventBridge 事件驱动响应 | 14 | 5 | 9 | 新错 Q305；跨账户事件总线方向 |
| 05 | Lambda 与 Step Functions 修复编排 | 2 | 0→2 | 0 | Q265 错、Q337 对；步骤级重试 |
| 02 | CloudFormation Hooks 与主动控制 | 3 | 1 | 2 | Q447 错 |
| 06 | IAM 最小权限与角色设计 | 37 | 23 | 14 | 错 15 题，仍需重点 |
| 03 | S3 跨区域复制与多区域接入点 | 7 | 7 | 0 | 错 6 题，已全做完需重学 |
| 01 | CodeArtifact 制品仓库 | 10 | 5 | 5 | 错 4 题 |
| 06 | 跨账户访问与信任策略 | 7 | 5 | 2 | 错 4 题 |
| 01 | 跨账户流水线与审批门禁 | 6 | 4 | 2 | 错 3 题 |
| 06 | 补丁基线与 Patch Manager | 5 | 4 | 1 | 错 3 题 |
| 03 | 负载均衡跨区与后端故障恢复 | 5 | 4 | 1 | 错 3 题 |
| 06 | S3 数据保护与公开访问控制 | 4 | 4 | 0 | 错 3 题 |

**学习顺序**：先把种子题 9 道错题（见 11）和二刷题 Q196、Q165、Q337、Q86、Q60 复盘一遍；再按低覆盖表刷剩余题；最后看 `08_六天冲刺计划` 执行模考与错题复盘。

---

*配套：`Part 3.4（概念答疑）`、`Part 3.7（AWS 设计背景与文档索引）`、`archive/11_新增错题补充_2026-12-29.md（历史快照）`、`Part 4.3（旧 132 错题逐题解析）`、主工作簿 `14_未覆盖新考点`、`15_新考点专项题`。*



---

## 3.7 AWS 设计背景与官方文档索引




### AWS 设计背景与官方文档索引（读懂版）

> 这版的目的是回答“**为什么会这样设计**”，而不是背“看到 X 选 Y”。每个服务都按：**它要解决的真实问题 → 因此形成的设计约束 → 题目里的结果 → 官方文档** 来写。遇到错题时先回到这里看原因。

---

#### 1. AWS Organizations 与 SCP：为什么是“上限”而不是“授权”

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

#### 2. AWS Config：为什么“只发现、不阻止”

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

#### 3. Systems Manager：为什么是 Agent 主动出站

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

#### 4. CloudFormation：为什么有声明式栈，还需要 cfn-signal / Hooks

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

#### 4.5 AWS Control Tower：为什么不是“第五个单点服务”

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

#### 5. CI/CD 与制品：为什么拆成这么多服务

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

#### 6. S3 容灾与数据保护：为什么复制不是备份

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

#### 7. 监控、日志、事件：为什么是“推”与“分工”

- **Metric Streams** 是推模型：指标近实时送 Firehose/S3/第三方；与 **Logs Subscription Filter**（日志）和 **Metric Filter**（日志→指标）对象不同。
- **Synthetics Canary** 是主动合成脚本，模拟完整用户旅程/API；ALB health check 只探单目标。
- **Anomaly Detection** 用历史基线适应流量波动和规则调整；静态阈值会误报（Q349）。
- **CloudWatch Logs data protection** 在管道层 mask 新日志，`logs:Unmask` 控制解掩码；不追溯旧日志；KMS 加密不等于脱敏。
- **CloudTrail** = API 调用审计；**Config** = 配置状态/合规；**S3 server access logs** = 对象访问明细；两者数据面不同（Q60/Q289/Q320）。
- **EventBridge DLQ** 只支持 SQS standard（不支持 FIFO），用于目标失败事件；排查可加 Logs target。
- **Step Functions** 多步骤状态机，state 级重试/并行；Standard 长时恰好一次（最长 1 年），Express 高吞吐短时（≤5 分钟至少一次）；S3 事件可 EventBridge 直接启动 Step Functions；Lambda 最大 15 分钟，长批处理用 Glue Python Shell（Q471）。

**文档**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)、[Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)

---

#### 8. 容器、Serverless、数据库：为什么默认值/行为是这样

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

#### 9. 安全服务分工：为什么不是一个服务全包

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

#### 10. 文档索引（按主题速查）

- **组织与治理**：[Organizations 管理账户](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)、[成员账户访问](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)、[SCP 求值](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)、[Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)
- **配置与 IaC**：[AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)、[CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)、[UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)、[cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)、[Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)、[Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)、[StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html)
- **节点运维**：[Systems Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid/multicloud](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)、[Patch baselines](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-about-baselines.html)、[Inventory](https://docs.aws.amazon.com/systems-manager/latest/userguide/inventory.html)、[Parameter Store vs Secrets Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-vs-secrets-manager.html)、[Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html)、[Secrets in Parameter Store](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets_store.html)
- **CI/CD 与制品**：[CodePipeline 跨账户](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)、[Execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)、[CodeDeploy tags](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)、[CodeDeploy hooks](https://docs.aws.amazon.com/codedeploy/latest/userguide/reference-appspec-file-structure-hooks.html)、[CodeArtifact](https://docs.aws.amazon.com/codeartifact/latest/ug/welcome.html)、[ECR pull-through](https://docs.aws.amazon.com/AmazonECR/latest/userguide/pull-through-cache.html)、[ECR enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html)、[Image Builder](https://docs.aws.amazon.com/imagebuilder/latest/userguide/what-is-image-builder.html)、[Container recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/container-recipes.html)、[Image recipes](https://docs.aws.amazon.com/imagebuilder/latest/userguide/image-recipes.html)
- **S3 与容灾**：[S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)、[Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html)、[Object Lambda](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lambda.html)、[S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html)、[Server access logs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html)、[AWS Backup cross-account](https://docs.aws.amazon.com/aws-backup/latest/devguide/manage-cross-account-backups.html)
- **监控、日志、事件、安全**：[Metric Streams](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html)、[Synthetics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html)、[Anomaly Detection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)、[Logs data protection](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/mask-sensitive-log-data.html)、[CloudTrail org trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/creating-trail-organization.html)、[EventBridge DLQ](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-dlq.html)、[Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html)、[AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html)、[Trusted Advisor EventBridge](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor-eventbridge-integration.html)、[Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)、[Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)、[GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- **容器、网络、Serverless**：[EKS Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)、[IRSA](https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html)、[ECS service parameters](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service_definition_parameters.html)、[ECS blue/green](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/deployment-type-bluegreen.html)、[Lambda SQS](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)、[RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)、[Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)、[PrivateLink](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)、[S3 VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html)、[EKS network config](https://docs.aws.amazon.com/eks/latest/APIReference/API_KubernetesNetworkConfigResponse.html)

---

*配套：`Part 3.1（四件套对比）`、`Part 3.3（服务关联图谱）`、`Part 3.4（概念答疑）`。*

# Part 4 · 高频错题与全部 236 道错题解析



---

## 4.1 高频错误复盘与纠偏框架




### DOP-C02 练习复盘（读懂版）：先讲为什么，再讲选哪个

> 这一版按“人能顺着读懂”的方式重写：先讲各个服务为什么存在、题目在考什么因果，再对应到本次错题；不把速记口诀放在正文前面。
>
> 数据截至 2027-01-01：477 题全部完成，答对 **241**、答错 **236**，正确率 **50.5%**，标记 **84**，知识点覆盖 **91/91**；其中 2026-12-29 时为 272 作答 / 140 对 / 132 错。新增 104 道错题逐项事实核查见本手册 Part 4.2 / 4.3。

---

#### 一、先建立一个总框架：一道 AWS 题到底在问什么

很多题看着像“选服务”，本质是在问**事情发生在哪个阶段、哪一层**。把下面几层分清，大部分题会变成读题而不是背题。

#### 1. 请求发生前：预防 / 权限（Prevent）

当一个人或程序调用 AWS API 时，AWS 会先做认证和授权：
- **这个身份是谁？**（用户、角色、临时会话、Kubernetes ServiceAccount → IAM Role）
- **它能不能做这个动作？**（SCP → 权限边界 → 身份策略/资源策略/信任策略）

能在这个阶段直接拒绝的机制：
- **SCP**：组织/OU/账户级上限；
- **权限边界**：单个 IAM 用户/角色的身份策略上限；
- **IAM 身份策略/资源策略**：具体授予或拒绝；
- **CloudFormation Hooks/Guard**：只针对经过 CloudFormation 的部署，在资源创建前校验模板属性；
- **IAM 条件 `Deny`**：例如没有加密头就拒绝创建桶。

**这一层的特点：请求还没成功，资源还没被创建，因此叫“事前预防”。**

#### 2. 请求已经发生：检测 / 审计（Detect / Audit）

资源创建或修改成功后，AWS 会留下不同记录：
- **CloudTrail** 记录“**谁调用了哪个 API**”（操作审计）；
- **AWS Config** 记录“**资源现在和过去的配置是什么、是否合规**”（配置历史 + 规则评估）；
- **GuardDuty / Inspector / Macie / Trusted Advisor** 分别从威胁行为、漏洞、敏感数据、最佳实践角度分析；
- **CloudWatch Logs / Metrics** 记录运行日志和指标。

这些服务通常**不阻止资源创建**，因为它们是事后观察和分析。

#### 3. 发现不合规之后：修复（Remediate）

检测出问题后，真正修改资源是另一回事：
- **AWS Config** 自己不改资源；它的 remediation 会调用 **Systems Manager Automation 文档**；
- 或者 **EventBridge → Lambda / SSM Automation** 做自动化处理；
- 修复发生在资源已经存在之后，所以会有时间差。

#### 4. 对机器/节点执行动作：操作（Operate）

另外一类题和“资源是否合规”无关，而是“我要在服务器、on-prem 机器、IoT 设备上做某件事”：
- 安装补丁、跑脚本、重启服务、收集已安装软件清单；
- **Systems Manager（SSM）** 的 Agent 运行在节点上，主动向 SSM 服务拉取任务；它不负责配置合规评估。

#### 5. 基础设施怎么被创建：部署（Deploy）

- **CloudFormation** 用模板声明资源，创建/更新栈；
- **CodeCommit / GitHub** 存源码；
- **CodePipeline** 编排阶段；
- **CodeBuild** 构建和测试；
- **CodeDeploy** 把版本部署到 EC2/ECS/Lambda 并做流量切换与回滚；
- **CodeArtifact** 管软件依赖包；**ECR** 管容器镜像；**S3 artifact bucket** 存流水线通用文件。

**做题时先问自己：题目要的是“阻止发生、发现它发生、事后修好、去机器上执行、还是按模板创建”？** 很多错题就是把这五件事混在一起。

---

#### 二、用因果链重讲本次八类高频错误

#### 1. 为什么“阻止创建”和“检测不合规”总混？

因为题里都会出现“加密”“合规”“检查”这些词，但动作发生的时间不同。

**例：要求所有 S3 桶必须加密**

- 如果要求“**创建新桶时立刻必须用 AES-256**，不能让用户创建未加密桶”：
  - 资源还没被创建，不能等 Config 事后检测；
  - 正确思路是在**请求时拒绝**：IAM/SCP 条件拒绝 `s3:CreateBucket`，条件是 `s3:x-amz-server-side-encryption` 不是 AES-256（Q76）。
- 如果要求“**发现现有未加密桶/未打标签资源，把它标记为不合规并自动修正**”：
  - 资源已经存在，应该用 **AWS Config 规则**记录合规状态；
  - 自动修正由 Config **remediation** 调用 SSM Automation 完成（Q4、Q308）。
- 如果要求“**通过 CloudFormation 部署时，只允许批准的实例类型**”：
  - 这是 CloudFormation 部署路径上的事前拦截；
  - 用 **CloudFormation Guard Hook**；AWS Config `desired-instance-type` 是资源创建后才检测，不能阻止（Q447）。

**因果关系一句话**：**在请求路径上拒绝 = 预防；在资源出现后判断 = 检测；检测后改资源 = 修复。** 三者用的是不同服务，不要因为题干有同一个业务词就选同一个服务。

---

#### 2. 为什么 SCP 看起来“什么都能管”，实际却经常选错？

SCP 是 AWS Organizations 给**成员账户里的 IAM 主体**设置的最高权限边界。它的设计因果链是：

1. 企业有很多账户，逐个账户维护 IAM 不现实；
2. 所以在组织树 root → OU → account 每一层都可以挂 SCP；
3. 一个动作要被允许，**路径上每一层都必须显式 Allow**（默认的 `FullAWSAccess` 就是初始全通过）；
4. 任何一层出现显式 Deny，一票否决；
5. SCP **不授予权限**，最终还要账户内 IAM/资源策略允许；
6. **管理账户不受 SCP 限制**，避免管理员写错把整个组织锁死；
7. SCP 只能挂 root/OU/账户，不能挂到 IAM 用户/组/角色。

对应错题：

- **Q174**：子 OU 的 SCP 只允许 DynamoDB/Lambda、拒绝其他；账户管理员虽然有 `AdministratorAccess`，仍然开不了 EC2。因为 SCP 在 IAM 之上“先卡了一层”。要开 EC2 必须改**子 OU 的 SCP** 增加 EC2 允许；给账户再挂新 SCP 只会取交集，不会扩大权限；改 IAM 策略也没用。
- **Q186**：用 IAM Access Analyzer 找出账户用到的服务，然后做 allow-list SCP。操作顺序是：建新 OU → 把账户移进去 → 挂 SCP → **移除新 OU 上的 `FullAWSAccess`**（否则它仍允许所有动作）。不能挂到管理账户。
- **Q26**：禁止别人修改审计角色。保护动作是“不许别人调用修改角色的 IAM API”，所以用 **SCP Deny + 豁免可信管理员**。错误选权限边界的原因是：权限边界限制的是“这个角色自己能做什么”，不是“别人能不能改它”。
- **Q221**：改 S3 桶允许的 IP 段，是**资源策略（桶策略）**的事；撤销两个 OU 的访问要在 OU 上挂 **SCP Deny S3**。给 `OrganizationAccountAccessRole` 设权限边界只限制这一个角色，不能撤销整个 OU。
- **Q356**：强制所有 S3 PutObject 用 KMS：SCP 拒绝 `s3:PutObject`，条件是加密头不等于 `aws:kms`。Config conformance pack 只能检测/通知，不能阻止上传。
- **Q391**：只允许流水线部署生产，同时工程师紧急可介入：DevOps 组只读；工程师单独 permission set 可 **AssumeRole 流水线角色**；SCP 拒绝除流水线角色外的主体修改生产资源。如果 SCP 写成“只允许工程师修改”，工程师就可以绕开流水线直接部署，不满足“只允许 pipeline”。
- **Q184**：限制 Region：SCP 用 `aws:RequestedRegion`/Deny 非全球服务，配合全区域 CloudTrail→CloudWatch Logs 告警。把 SCP 挂到 IAM users/groups/roles 是错的（SCP 不能挂 IAM 身份）。

> 记住因果关系而不是背题：**SCP 是组织级“能不能做”的上限，不是授权书；权限边界是单个角色/用户的“上限”；资源策略是资源自己的门禁；信任策略是角色“允许谁扮演我”。**

更多 IAM 策略层的区别见 `Part 3.2（IAM 策略速查）`。

---

#### 3. 为什么 AWS Config 老是“检测到问题却不解决”？

因为 AWS Config 的职责链条是：

1. **配置记录器**观察支持的 AWS 资源，记录配置项及变化关系；
2. **Config 规则**按标准评估记录下来的配置 → `COMPLIANT` / `NON_COMPLIANT`；
3. 规则不会阻止资源创建；它也不直接修改资源；
4. 如果要修复，要给规则配 **remediation action**，真正动手的是 **SSM Automation 文档**；
5. 自定义 Lambda 规则要让 AWS Config 这个服务能调用你的 Lambda，所以需要在 **Lambda resource policy** 中允许 `config.amazonaws.com` invoke；只给 Lambda execution role 授权没用（Q228）；
6. 集中查看：多账户多用 **Aggregator/Organization rule/Conformance pack**；展示安全姿态可以用 **Security Hub**（聚合 findings，不是检测源）；
7. 历史保留：AWS Config 的配置历史可长期保留（题目里常考 7 年）；它和 SSM Inventory 的关系见下一节。

对应错题：

- **Q4**：EBS 卷必须有 `Backup_Frequency` 标签，没打标的要自动补 `weekly`。Config 托管规则检测 EC2::Volume 缺标签 → remediation 调自定义 SSM Automation runbook 打标签。用 CloudTrail/EventBridge 只捕获新卷事件，漏掉存量；自己写 custom rule 多开发量。
- **Q308**：检测开放 0.0.0.0/0 的 SSH 并尽快修复 → Config 托管规则（定期/配置变更触发）+ Lambda/Automation remediation；不要 EventBridge 事件只删规则或每小时 SSM。
- **Q133**：要求近实时检测非合规资源、15 分钟内自动修复、集中 dashboard → 所有账户启 Config recorder + Security Hub + Config managed/custom rules + conformance pack remediation；CloudFormation drift detection 只检测 CFN 管理资源且不自动修，CloudTrail→Athena 太慢。
- **Q470**：见下一节，关键是：Inventory 采集当前清单；**AWS Config** 记录 `AWS::SSM::ManagedInstanceInventory` 配置历史并支持 7 年留存。

---

#### 4. 为什么 SSM Inventory 和 AWS Config 会被放在一起考？

因为它们名字里都有“配置/清单”，但做的事情不同：

- **SSM Inventory** 是装在 EC2/on-prem 节点上的 SSM Agent **采集当前状态清单**：已安装应用、网络、Windows 更新等。你可以直接看“现在这台机器上有什么”，也可以把清单经 Resource Data Sync 发到 S3 做查询分析。
- **AWS Config** 是记录**资源配置随时间的变化**并做合规评估。它可以把 `AWS::SSM::ManagedInstanceInventory` 当作一种资源配置类型，保留每次变化的历史，并支持最长 7 年留存。

所以 Q470 的因果链是：

```text
需要“采集已安装应用清单” → SSM Agent + SSM Inventory
需要“历史变化 + 7 年保留” → AWS Config 记录 ManagedInstanceInventory 的配置历史
两者组合，运维开销最小
```

为什么其他选项错？

- 选项 A 以为 SSM Inventory 有可设的 7 年保留期 → Inventory 本身没有这种合规历史能力；
- 选项 B 用 Resource Data Sync 到 S3 + 7 年生命周期 → S3 同步的是当前/清单快照，不会自动形成 Config 式的配置时间线和合规评估；
- 选项 D 自己写脚本/IAM Roles Anywhere → 开发运维开销大。

同理记住 SSM 的补丁逻辑：

- 补丁会中断业务，所以 **Patch Baseline**（打哪些补丁，可包含默认 OS 仓库 + 自定义应用仓库）和 **Maintenance Window**（什么时候打）分开；
- `AWS-RunPatchBaseline` 执行时可以通过 `BaselineOverride` 参数指定自定义基线（Q333）；
- on-prem 机器用 **Hybrid Activation** 注册，EC2 用 **instance profile**，不给长期 access key（Q47、Q118）。

---

#### 5. 为什么 CI/CD 错题总在“谁负责哪一步”上？

把交付链路拆成五段就不会混：

```text
源码（CodeCommit/Git）
  → 编排与门禁（CodePipeline）
  → 构建与测试（CodeBuild）
  → 制品（S3 通用 artifact / CodeArtifact 依赖包 / ECR 镜像）
  → 部署执行与流量切换（CodeDeploy / ECS / CloudFormation）
```

- **CodePipeline** 不执行构建或部署脚本，它只编排阶段动作；同一阶段相同 `runOrder` 的动作并行（Q94）。
- 执行模式解决并发冲突：
  - **PARALLEL**：多个执行同时跑，适合 PR 快速反馈；
  - **QUEUED**：排队顺序执行，适合主分支必须等上一次测试+部署完成（Q410）；
  - **SUPERSEDED**：新执行会取消旧执行，只适合只关心最新一次的场景。
- **CodeBuild** 做单元测试/构建/镜像 build；把镜像推到 ECR 前要有登录 token（`aws ecr get-login-password`，Q131）。
- **CodeDeploy** 用 AppSpec 生命周期钩子（BeforeInstall → AfterInstall → ApplicationStart → ValidateService）执行部署与校验（Q46）；部署组标签规则是**组内 OR、组间 AND**，所以 Q204 需要拆成多个单标签组取交集，才能精确排除 `Name=ApplicationB` 的实例。
- **CodeArtifact** 存包依赖（domain → repository → upstream），**ECR** 存镜像，**S3** 存流水线通用文件（如 `imagedefinitions.json`、CloudFormation 模板）。
- **跨账户部署**不是“给流水线加权限”这么简单，要同时满足：目标账户部署角色 trust 信任流水线角色、目标角色有部署权限、制品桶 policy 允许读取、KMS key policy 允许解密（Q121）；而且 artifact 不能直接从非 pipeline 账户 B 传给非 pipeline 账户 C，必须在 pipeline account A 中转重新发布（Q464）。
- **CodeArtifact 包来源**：repository policy 负责跨账户访问；package origin controls（`PUBLISH` / `EXTERNAL_UPSTREAM` / `INTERNAL_UPSTREAM`）控制包从哪来，防止依赖混淆（Q468）。
- **CodeDeploy 与 ASG**：发布进行中 ASG 新扩出的实例拿到的是上一次成功修订，所以版本混跑 → 发布期间暂停扩缩或在发布后重跑（Q152）。
- **ECS 用 CodeDeploy 蓝绿 canary**：验证部分客户，失败靠 CloudWatch alarm 回滚（Q452）。
- **EC2 蓝绿整批切换**：绿色 ASG rolling restart 完成后，切 **ALB target group**，不是改 Route 53 记录（Q293）。

---

#### 6. 为什么跨账户 AssumeRole 总是搞反方向？

先看双方各自要做什么：

```text
调用方（服务账户/另一个 AWS 账户）
  1. 我自己的 IAM 身份策略必须允许 sts:AssumeRole → 目标角色 ARN
  2. 我去调用 sts:AssumeRole
目标账户（被访问/业务账户）
  3. 目标角色的 trust policy 必须信任调用方角色
  4. 目标角色的 identity policy 决定代入后能做什么
资源侧
  5. 如果还要读 S3/KMS/Lambda，目标资源 policy/KMS key policy 也要授权
```

所以：

- **trust policy 写在“被代入的角色”所在账户**，不是调用方账户（Q29、Q125）。
- 应用账户角色信任集中 DevOps 账户（Q125）；如果反过来让中央角色信任应用账户，方向错。
- **Organizations 创建新账户**的权限在管理账户；Lambda 迁到专用账户后要创建账户 → 在管理账户建一个有 `organizations:CreateAccount` 的角色，让新账户 Lambda execution role `AssumeRole`（Q247）。
- **CloudFormation 用 service role**：开发者没有资源权限，但需要部署 → 创建 CFN service role 承载资源权限；开发者角色只需要 `iam:PassRole` 才能把角色传给 CloudFormation（Q61）。
- **API Gateway 限制 VPC 来源**用资源策略（Q331）；**认证调用者**用 IAM 授权 + SigV4（Q233）；Lambda 被 S3/Config 调用要在 Lambda resource policy 授权（Q302/Q228）。
- **CloudFormation 服务角色的权限不是调用者本身的权限**；`iam:PassRole` 和 `sts:AssumeRole` 是两种不同动作。

跨账户角色和账户结构的更多内容见 `Part 3.2（多账户与 AssumeRole）`。

---

#### 7. 为什么 S3 复制题总有“存量对象 / 15 分钟 / 切换”三连？

理解三个事实：

1. **复制是异步的**：复制规则默认只作用于规则启用之后新增或更新的对象，已有的海量对象不会自动补复制；要复制存量要用 **S3 Batch Operations**（Q219）。
2. **复制需要版本控制**：要跟踪对象版本、删除标记、KMS 密钥授权、跨账户副本所有权，所以源/目标桶必须开启版本控制。
3. **普通复制没有 15 分钟 SLA**：要 15 分钟内复制用 **RTC（Replication Time Control）**，它提供 15 分钟 SLA 和复制指标（Q272/Q404）。
4. **多区域故障切换**用 **S3 Multi-Region Access Point（MRAP）** 提供全局端点，配置 active/passive 后调 `SubmitMultiRegionAccessPointRoutes` 切路由（Q272/Q404）；不是 Route 53 ARC routing control，也不是 Transfer Acceleration。
5. **失败重试**用 S3 Batch Operations Replication 重新复制；S3 没有“replication failed”事件通知可以给 EventBridge/SQS 直接监听（Q213）。
6. **File Gateway 看不到第三方直写 S3 的对象**：因为 File Gateway 有本地缓存，需要定时调用 `RefreshCache`（Q35）。
7. **Object Lambda**：多个应用要用同一份数据但需要不同脱敏视图时，在读取时由 Lambda 转换，而不是复制多份桶（Q205）。
8. **S3 数据保护**：`authenticated-read` ACL 虽然不是 public-read，但所有 AWS 账户可读，仍然过宽，应移除 ACL 并用桶策略限定账户（Q74）；要在**创建桶时**强制加密只能用 IAM/SCP 条件拒绝 `CreateBucket`（Q76），Config 事后检测不行。

---

#### 8. 为什么监控/事件/容器题看起来杂，但逻辑其实统一？

它们都在回答三个问题之一：**数据怎么流、事件怎么触发、资源怎么扩缩与排障**。

**日志与指标**
- **日志→指标**：CloudWatch **Metric Filter**；**日志→下游**：**Subscription Filter**（Lambda/Kinesis/Firehose/OpenSearch）（Q478、Q191）。
- **指标→外部**：**CloudWatch Metric Streams** → Firehose → Lambda 转换 → S3；自动包含新增指标（Q341）。
- **EC2 内存/磁盘不是默认指标**：必须装 CloudWatch agent（Q157）；**网络 In/Out** 是 EC2 默认指标，basic 5 分钟/detailed 1 分钟，和内存不一样（Q300）。
- **异常检测**：WAF blocked 流量用日志 metric filter 生成自定义指标 → CloudWatch anomaly detection（Q349）；VPC Flow Logs 的托管 ML 分析用 Lookout for Metrics（Q146）。
- **合成监控**：Synthetics canary 模拟用户旅程/API，部署后先验证再切流量，失败 alarm 可触发 ECS 回滚（Q416）。
- **审计**：CloudTrail 记录 API 调用（组织跟踪 + S3 data events + Athena，Q289；root 登录告警 org trail + Logs metric filter/alarm，Q230）。

**事件与自动化**
- EventBridge 规则目标失败 → **DLQ（SQS standard，不支持 FIFO）**；排查事件可把 Logs log group 作为 target（Q237）。
- S3 ObjectCreated → EventBridge 直接启动 Step Functions，不需要再套 Lambda（Q337）；长任务 10–30 分钟不能走 Lambda 15 分钟上限，用 Glue Python Shell（Q471）。
- Kinesis 延迟：enhanced fan-out、提高 ParallelizationFactor、增加 shard（Q217）；Lambda 批处理失败用 `ReportBatchItemFailures` 只重试失败消息（Q168）。

**容器/无服务器**
- **EKS Pod Identity vs IRSA**：Pod Identity 用 EKS Auth + 节点 Agent，不需要 OIDC；IRSA 用 OIDC provider + trust `:sub` 条件（Q319、Q298）。
- **EKS 节点加入失败**：检查 VPC 子网是否与 `172.17.0.0/16` 重叠（Q396）；EKS 服务 ClusterIP 默认 `10.100.0.0/16` 或 `172.20.0.0/16`，VPC CNI 的 Pod IP 来自 VPC 子网。
- **HPA/VPA**：HPA 调副本数，分母是 requests；requests 设太低会利用率虚高、一部署就扩到 max → 用 VPA 调 requests/limits（Q162）。
- **ECS ALB health check 失败**任务频繁起停：先看 health check grace period，给应用启动时间（Q332）。
- **Lambda 并发耗尽数据库连接** → RDS Proxy；CPU 密集 → 增加 Lambda 内存（CPU 随内存提升）；S3 同前缀写入慢 → 分散前缀（Q465、Q211）。

---

#### 三、2026-12-29 新增的 18 道错题：分别提醒了什么

新增错题已全部写入 `archive/11_新增错题补充_2026-12-29.md（历史快照）` 和 `Part 4.3（旧 132 错题逐题解析）`。这里用一句话串起来：

- **Q112 UpdatePolicy + Q80 cfn-init/cfn-signal**：CloudFormation 看不到实例内部脚本结果 → 必须让实例用 `cfn-signal` 回传，并配 `WaitOnResourceSignals`；只改 UserData 不会更新运行中实例。
- **Q375 FIS**：CodePipeline 没有原生 FIS action → Lambda action 调 `StartExperiment`。
- **Q341 指标流**：指标 → Metric Streams → Firehose → Lambda → S3；订阅筛选器处理的是日志，不是指标。
- **Q433 Secrets Manager 轮换**：Parameter Store 没有自动轮换；ElastiCache Redis 要用 Secrets Manager 提供的 rotation Lambda 模板并设 60 天；应用通过 Parameter Store 保留路径读取。
- **Q182 Trusted Advisor**：服务配额检查用 Trusted Advisor，不是 AWS Health；Health 是 AWS 服务事件/维护通知。
- **Q73 ASG warm pool**：成本最优是 **Stopped** 预热实例 + launching lifecycle hook，不是 Running；Q165 类似思路是 AMI 丢了要从运行实例重建。
- **Q265 Step Functions**：多步骤失败只重跑失败步骤，要拆成状态机 state；Kinesis 解耦不是状态编排。
- **Q320 审计**：组织 CloudTrail → S3 → Athena partition projection 查 top users/roles；Access Analyzer 未使用访问分析不是活跃用户排行。
- **Q364 流水线负载测试**：CodeBuild 跑负载测试工具 + CloudWatch 指标阈值作为部署门禁，不要用 Elastic Beanstalk 代替。
- **Q16/Q69 CodeCommit 触发**：EventBridge 规则/CodeCommit notification rule 触发流水线/测试；不是服务角色权限问题。
- **Q421 CloudFront**：单一 CloudFront 分发 + Origin Shield + 源故障转移/S3 复制，最少运维；不要多分发 + 延迟路由。
- **Q300 CloudWatch 指标**：NetworkIn 是 EC2 默认指标（60 秒要 detailed monitoring）；内存要 CloudWatch agent；detailed monitoring 不等于内存指标。
- **Q141 CloudWatch Alarm**：3 小时窗口、1 小时评估、缺失数据不触发告警 → `3 out of 12` + `notBreaching` + EC2 action stop。
- **Q43 X-Ray/CloudWatch**：本地 API 排延迟且不增加延迟 → CloudWatch agent 采集日志 + X-Ray daemon 异步批量上传，不在请求路径里同步上传。
- **Q305 EventBridge 跨账户**：规则建在事件来源账户指向 DevOps 账户总线；**DevOps 账户总线** resource policy 允许这些来源账户发送事件。
- **Q432 GuardDuty Malware Protection**：S3 对象恶意软件扫描用 GuardDuty Malware Protection for S3（对象标签）+ 基于标签的访问控制；GuardDuty S3 Protection 是异常访问行为检测，不扫恶意软件；Macie 是敏感数据发现。

---

#### 四、以后怎么复盘，避免“背题感”

每道错题只回答三个问题，写在题旁边：

1. **题干要解决什么结果？**（在请求前阻止 / 后发现不合规 / 修好 / 去机器执行 / 按模板部署）
2. **每个选项分别作用在哪一层？为什么不能满足题干中的一个约束？**
3. **如果换一个约束词，答案会怎么变？**（例如把“阻止上传”改成“检测并通知”，答案就从 SCP 变成 Config conformance pack）

配合工具：
- **`Part 4.3（旧 132 错题逐题解析）` / `.html`**：遮住解析，先自己说 A/B/C/D 为什么错/对；
- **`Part 3.7（AWS 设计背景与文档索引）`**：对反复错的机制看设计动机和官方文档；
- **`Part 3.3（服务关联图谱）`**：看服务之间如何协作的流程图；
- **`Part 3.2（IAM 策略速查）`**：权限类题查这张表；
- **`Part 2（冲刺计划）`**：按日期执行，不再刷无意义的重复题。

---

#### 五、最后保留的 12 条“有理由”的口诀（不是纯背诵）

1. **SCP 是上限，不是授权**：因为 SCP 只与 IAM 求交集；管理账户不受限，避免把自己锁死。
2. **权限边界限制身份策略，不阻止别人改角色**：它挂在被限制主体上，不是保护壳。
3. **Config 只检测，修复调 SSM Automation**：Config 不在请求路径上；真正改资源的是 Automation。
4. **自定义 Config 规则 Lambda 失败先看 resource policy**：Config 是服务主体，需要被允许 invoke。
5. **CloudFormation 看不到实例内脚本**：所以有 cfn-signal/WaitOnResourceSignals；UserData 不重跑运行实例。
6. **CloudFormation Hooks 只拦 CFN 路径**：它不是防火墙，控制台直接创建拦不住。
7. **S3 复制只管新对象、要版本控制**：存量用 Batch Operations；15 分钟用 RTC；全局切换用 MRAP。
8. **Storage Gateway 有缓存**：第三方直写 S3 后要 RefreshCache。
9. **CodeDeploy 标签组内 OR、组间 AND**：多标签组取交集才能精确圈定实例。
10. **跨账户四件套**：目标角色 trust + 调用方 sts:AssumeRole + 目标角色权限 + 资源桶/KMS policy。
11. **Lambda 只有 15 分钟**：长批处理用 Glue/Step Functions/ECS。
12. **HPA 的分母是 requests**：requests 太低会导致利用率虚高；要先用 VPA/压测校准。

---

*配套：`index.html`（HTML 总导航）、`Part 4.3（旧 132 错题逐题解析）`（132 题逐项解析）、`Part 3.7（AWS 设计背景与文档索引）`、`Part 3.3（服务关联图谱）`、`archive/11_新增错题补充_2026-12-29.md（历史快照）`、`Part 3.2（IAM 策略速查）`、`Part 3.4（概念答疑）`、`Part 2（冲刺计划）`。*



---

## 4.2 新增 104 道错题逐题事实核查




#### 四、违背基本事实点汇总（新增 104 错题）

> 本节把每题解析中的“违背基本事实点”抽取成清单；详细逐项内容见下一节。旧 132 道错题的逐项解析见 `Part 4.3（旧 132 错题逐题解析）`。

| 题号 | 违背基本事实的具体点 |
|---|---|
| Q1 | B 的“用 Logs Insights query 自动 populate CloudWatch metrics”不是原生功能；C 的“Lambda 响应元数据写入 ALB access logs”不存在；D 的 X-Ray insights 不会生成带自定义维度的 CloudWatch 指标。 |
| Q6 | C 中跨账户使用 KMS key 必须先由 key policy 授权目标账户（CreateGrant/Decrypt），不能只靠源账户单方面建 grant；B 的默认 EBS 加密密钥（如 AWS 托管 key）不可用于跨账户解密共享 AMI。 |
| Q7 | B 的“AppSpec file grants access to CodeDeploy”不存在；C 的“CodeDeploy 部署新建 AMI”不存在；E 的“以具体 EC2 实例列表为部署目标”不是 CodeDeploy 的支持方式。 |
| Q9 | A、D 的“KMS/Security Hub 在密钥超过 90 天时发布到 SNS”均无此功能；B 的 Trusted Advisor 无此检查项。 |
| Q11 | D 的“assign to OUs and IAM policies”不存在（OU 是 Organizations 概念，Permission Set 绑定 account）；E 的“在 Identity Center 给用户打标签并映射”不是受支持做法。 |
| Q24 | A、C 的“S3 event notification 推送到 EC2 实例”不存在（目标只有 SNS/SQS/Lambda/EventBridge）；D 把 UserData 当作每次重启都执行，与 EC2 实际行为相反。 |
| Q28 | C 的“用 CloudWatch subscription filter 匹配 EC2 事件”“事件触发 CloudWatch agent”均不存在；B 的 Config 规则名不存在；A 状态用错。 |
| Q40 | E 的跨 AZ NAT gateway 不存在；A 把 NAT instance 放进 ASG 不可行；C 的单实例 recover 不满足多 AZ 高可用。 |
| Q41 | A 把 EventBridge 事件当成 CloudWatch Logs 日志，且 subscription filter 不能直接订阅 SNS；B 把 CodePipeline 状态变化当作 CloudTrail 事件；D 的方式不满足“审批请求/状态变化自动通知”。 |
| Q44 | A、B 的“CloudTrail 触发 Lambda/promote”不符合实际（CloudTrail 只记录日志）；C 的“CloudWatch alarm 直接调用 Lambda”不是 alarm 的直接动作；B 把 custom endpoint 误当自动切换端点。 |
| Q45 | B 的“生命周期钩子 detach EBS 卷”不存在；D 把 Instance 状态检查/reboot 用于主机级 system 故障，与 CloudWatch/EC2 实际行为不符。 |
| Q48 | C 的“EventBridge 以 Service Catalog 为目标自动部署资源”不存在；B 的“StackSet 部署到组织管理账户”不成立；A 中 Service Catalog 不负责 SCP 部署。 |
| Q50 | A 误以为每 Region 独立表即可满足全球可靠（无复制）；D 的“单区域 Lambda 在离用户最近的 Region 执行”与 Lambda 实际行为相反。 |
| Q51 | A 的 StackSets “Count 参数”不存在；B、D 的“Fn::ImportValue 用于 Parameters 段”不符合 CloudFormation 语法。 |
| Q53 | C 的 assessment run 是 Inspector Classic 概念，Inspector v2 无此流程；F 把 EC2 当本地服务器用 activation 注册，实际应通过 instance profile。 |
| Q54 | D、A 把 pullRequestStatusChanged 当作“PR 创建/有新代码”的触发器，与 CodeCommit 事件语义不符；CodeCommit 对应的是 pullRequestCreated / pullRequestSourceBranchUpdated。 |
| Q70 | A 的“配置 SNS 直接调用 runbook”不存在；C 的“Lambda 作为 SNS event destination”概念错误（是 SNS 订阅 Lambda，不是 event destination）。 |
| Q71 | B 的 GetLoginProfile 不会在新建用户时发生；F 的“把邮箱订阅到 SQS 队列”不存在。 |
| Q88 | D 用 UserData 实现“持续监听新增实例并更新所有节点”，与 UserData 只在首次启动运行的实际行为相反；B、C 依赖人工编辑提交。 |
| Q92 | C 的“对 SNS topic 调用 SSM Run Command”不存在；B 的“Config 直接推评估结果到 SNS”与“SNS filter policy 按正文文本过滤”不符合实际。 |
| Q95 | D 的 rollback-stack CLI 命令不存在；C 的 cancel-update-stack 适用状态与题目相反。 |
| Q102 | C、D 的“用 SCP 为每个账户启用 VPC Flow Logs”不成立（SCP 是权限护栏，不部署或启用服务）；D 的 “CloudTrail administrator account” 概念不存在。 |
| Q105 | C 把根因归到并不必需的 UpdateStack 权限；A 误以为代码退出即等于自定义资源完成。 |
| Q109 | B 把周期性 Config 评估当作实时检测；本题要求最少停机，轮询类方案（B/C/D）都产生明显延迟窗口。 |
| Q110 | C 的“用 AWS RAM 共享 CodeArtifact 仓库”不是支持的共享方式；B 忽视已有组织条件策略，改 Principal 不能解决根因（缺少 S3 连通性和角色权限）。 |
| Q113 | A 的“EventBridge 监听 EC2 登录事件”不存在；D 的“AWS Config 附加 SCP”与“SCP 用于允许连接 SSM”均不存在且与 SCP 行为相反；B 与无互联网前提冲突。 |
| Q127 | B 声称用 drift detection“自动恢复资源”，不存在这种修复能力；E 与 CloudFormation 实际行为相反（该状态禁止普通更新）。 |
| Q129 | A 的“临时容器会被其他 CodeBuild 用户看到”不成立；F 把混淆当加密不符合安全实践；D 在 S3 中存明文变量不安全。 |
| Q136 | C 中的“Update requires: Replacement property”只是 CloudFormation 文档的标注，并非可编写的配置属性；D 的 failover 只切换可用性，不会撤销已执行的数据库变更。 |
| Q138 | A 与 KMS 实际行为相反（AWS 托管密钥的密钥策略不可修改）；E 会导致功能不可用。 |
| Q140 | C 中“为 pipeline stage 配置 CloudWatch alarm action”这一配置不存在；D 中 CloudWatch agent 向 Route 53 health check 上报状态、CloudWatch alarm action 直接使 pipeline 出错退出均不存在。 |
| Q153 | D 中“给 EC2 实例的 IAM role 加 deny associate-address 权限即可阻止开发者操作”不成立（实例角色只限制实例上的 API 调用）；C 的“没有权限”不能替代 Deny 策略。 |
| Q165 | 无（D 并非虚构概念，只是仍引用不存在的 AMI ID，无法满足需求）。 |
| Q171 | D 中“在 buildspec 将 report group 配置为 artifact”不存在（report group 与 artifacts 是不同的输出类型）；C 中“report expiration time”配置项不存在。 |
| Q173 | A 的 launch template 不存在 SSMAssociation 属性；C 的 runbook 名称不存在且 Association 不能以 ASG 为目标；D 的 SecretsManagerReadWrite 权限过宽。 |
| Q179 | 无（F 的 rolling 是真实策略，只是 EB 的 rolling 部署不支持回滚，需重新部署）。 |
| Q180 | A、B 描述的“CodePipeline 将 action 写入 CloudWatch Logs / 每阶段末写入 S3”配置项均不存在。 |
| Q181 | D 中 EventBridge 不具备漂移检测能力；A 中 CloudFormation drift detection 不是自动持续监控。 |
| Q196 | C 中 AutoScalingScheduledAction update policy 不用于更新元数据；D 中 user data 不能对已运行实例重新执行。 |
| Q197 | A 与 Identity Center 实际行为相反（不支持 OIDC-only IdP）；C 的 `sts.amazonaws.com:aud` 条件键不存在；F 的 GetFederationToken 不适用于 OIDC 联合。 |
| Q201 | D 与 Lambda 实际行为相反（handler 外的 init 阶段才可跨调用复用连接/包）。 |
| Q206 | A 的 SCP 条件针对 PutObject 加密头，不会强制桶创建时使用 KMS；C 的 detective controls 不具备创建时阻断能力。 |
| Q208 | E 与 AMP 实际行为相反（AMP alert manager 通过 SNS 主题策略向 aps.amazonaws.com 授权，不使用客户 IAM role）；A 把 remote write 当作告警通道。 |
| Q216 | A 中“把现有标准队列改为 FIFO 队列”不成立（SQS 不支持原地转换队列类型，需新建队列）；C 的 S3 Transfer Acceleration 与该问题无关。 |
| Q222 | C 用 StackSets 部署 Config 规则不提供预防性控制；A、D 同样只覆盖单一类型控制，不满足“预防 + 检测”组合。 |
| Q223 | CodeCommit 的 tag-resource 只是资源标签而非 Git tag，不存在通过 AWS CLI 创建 Git tag 的 API；AWS CLI 也不能直接复制仓库代码，需 git clone。 |
| Q224 | B 的 ContainerInstanceCount 指标不能记录 stopped task；D 中 EC2_INSTANCE_TERMINATING lifecycle hook 与 ECS 任务停止无关，“SystemEventLog”并非 ECS 停止任务日志文件。 |
| Q226 | B 的 BeforeBlockTraffic 钩子执行时机错误（应为 BeforeAllowTraffic）；minimum healthy hosts 是 in-place 部署配置参数，不用于蓝绿。 |
| Q229 | B 与 PowerUserAccess 实际权限相反（其不授予 IAM 操作）；C 的 Deny iam:* 会阻断 SLR 创建；A 的管理账户 IAM 用户不是推荐做法。 |
| Q241 | B 中“S3 replication 复制过程中由 Macie 脱敏”不成立（replication 不改对象内容）；C 中 Object Lambda 不修改存储数据；E 引用了未定义的 S3 Batch Operations 作业。 |
| Q245 | E 与 EFS 实际行为相反（TLS 需 amazon-efs-utils）；A 的 AmazonElasticFileSystemFullAccess 违反最小权限，且每设备 IAM 用户+AK 不是推荐的最小权限方案。 |
| Q249 | C 中“EventBridge 规则变更 CloudWatch alarm 状态”不存在该能力；D 的 CloudTrail data events 范围不包含 RDS 存储自动扩缩事件。 |
| Q251 | C 中“把 Inspector findings 关联到 Systems Manager document”不是 Inspector 的用法；D 中“把 Systems Manager Inventory 与 document 关联自动安装”不存在。Inspector/Inventory 都不是软件安装机制。 |
| Q259 | E/B 与“只有 CloudFormation 能使用角色”相反；另注意不存在 `iam:AssumeRole` 这个 IAM 动作，信任策略应写 `sts:AssumeRole`（D 的含义即 sts:AssumeRole）。 |
| Q264 | A 把 unlisted 当成“不可下载”，与 CodeArtifact 实际行为相反（unlisted 仍可按版本号下载）；E 的 origin control 配置方向与要求相反。 |
| Q267 | E 的“预定义内存利用率指标类型”不存在（EC2 默认不提供内存指标）；A 用 Spot 承载不可中断负载违背要求。 |
| Q268 | F 用节点级指标回答应用级需求（指标存在但粒度不对）；D 把 ADOT 说成收集 performance logs，且不能产出题目要的 CloudWatch 内存指标。 |
| Q269 | 无（各错误项都是真实服务，问题在于缺少 Detective 式摘要视图/网络流量分析或开销过大）。 |
| Q278 | A 的“把管理账户移入新 OU”与 Organizations 行为相反（管理账户不能放入 OU，且 SCP 从不限制管理账户）；B 误以为 SCP 能约束管理账户。 |
| Q286 | B 的“用 S3 跨构建主机缓存 Docker 层”不存在（CodeBuild 的 Docker layer cache 仅支持 local）；C 的“始终用最新镜像版本”不缓存层，无法提速。 |
| Q296 | C 的“将管理账户移入 OU 并靠 SCP 拒绝”与 Organizations 实际行为相反（管理账户不能移入 OU，SCP 不限制管理账户）。 |
| Q297 | D 的“为 global database 配置 synchronous replication”不存在——Aurora 全球数据库跨 Region 复制本质为异步，没有同步复制开关，RPO 由参数控制。 |
| Q299 | B 用 Inspector 扫源码（服务用途不符）；C/D 中“把 DevOps Guru / CodeGuru Security 作为 CodePipeline action provider”不存在。 |
| Q301 | C 把 patch baseline 当作能安装 SSM Agent（Patch Manager 只装补丁）；B 针对的是“Agent 缺失”，与题干 Agent 已装不符。 |
| Q303 | A/B 的“Create an EventBridge event”不存在——EventBridge 不能用来创建托管账户；C 手动创建 AWSControlTowerExecution 角色不等于注册账户。 |
| Q310 | D 误把 S3 CRR 当成 CodePipeline 跨区域工件机制（CodePipeline 需要目标区域的 artifact store 桶，CRR 不是）；A 默认“跨区域 S3 地址可直接部署”不成立。 |
| Q313 | F 把调用权限归到被调用的状态机自身（实际是 EventBridge 规则目标角色的权限，E 已覆盖）；A 把 schema discovery 当作 pattern 匹配调试工具，不符合其用途。 |
| Q318 | F 的“subscription filter 以 EventBridge 为目标”不存在；统计次数应使用 metric filter（E）。 |
| Q334 | 无（均为真实服务/机制，差异在触发事件与跨账户代入方案是否正确）。 |
| Q336 | C/D 的“self-managed permissions + 以 root OU 为部署目标”不成立——OU 目标仅支持 service-managed 权限。 |
| Q337 | B 的 Synchronous Express 工作流不能被 S3/EventBridge 事件异步触发；Map 状态不适用于“同时执行多个不同任务”（应用 Parallel）。 |
| Q344 | 无（均为真实服务；错误项的问题是开发量更大/需额外封装，而非不存在）。 |
| Q351 | B 的“用 SCP 授予权限”与 SCP 实际行为相反（SCP 从不授予权限）；A 的“把 CreateAndManageUsers 角色附加给开发者”概念错误。 |
| Q354 | D 误以为默认 trail 就能记录 S3 对象级调用（对象级需显式开启 data events）；B 的 S3 访问日志不是 API 审计日志。 |
| Q361 | C 用 appspec.yaml 配置 CodeBuild 构建属概念错误；C/D 把 CodeCommit 当作 NPM 私有仓库源（CodeCommit 非 npm registry，不支持 npm registry 协议）。 |
| Q362 | B/C 的“在某个 Region 创建 CloudFront distribution”不存在（CloudFront 为全球服务）；“OpenSearch Multi-AZ with Standby 的 standby 放另一个 Region”不存在（standby 在同 Region 不同 AZ，跨 Region 用 cross-cluster replication）。 |
| Q365 | B 的“用 EBS Multi-Attach 让多个 AZ 的 EC2 共用同一 EBS 卷”不存在（仅 io1/io2 且同 AZ）；C 的“read replica 做自动故障转移、ALB 分发到 read replica”不符合 RDS 实际行为；A 用 Route 53 health checks 为 DynamoDB global tables 做自动故障转移也不成立。 |
| Q366 | B 的“CodePipeline source action 用于报告测试结果”不存在；F 把 CodeDeploy 的 appspec.yml 用于 CodeBuild 上传 S3；D 的 reports 段用途不是上传任意输出数据文件到 S3（应使用 artifacts 段）。 |
| Q368 | B 把 SCP 的 Allow 当作“允许列表”（SCP 只是权限上限，不能授权也不能限制已 Allow * 的权限）；C 误认为连接可跨 Region 复用（连接是 Regional 资源）；F 中 “CodePipefine” 为拼写错误，且 CodePipeline 流水线不是 CloudFormation Git sync 方案。 |
| Q369 | D 编造了“模板可配置 CloudFormation 把日志发到 CloudWatch”的功能；A 的 detect root cause capability 不是 CloudFormation 的标准 API 能力；C 的 runbook 用途错误（Custom Resource，不是 nested stack），且 SSM 不需要激活。 |
| Q370 | 无明显不存在的服务/API；C/D 错在 ALB 是负载均衡器（与该服务约束冲突）且非最小改动，另外 simple routing 记录不能附健康检查，必须先改加权。 |
| Q371 | B 把 Logs Insights 当作成本/数据量分析工具（不返回摄取字节数和费用）；C 误以为 Cost Explorer 能按 log group 细分成本；D 的 CloudTrail 事件不含数据量信息。 |
| Q378 | D 把 SSM 当作 Lambda/ECS 部署服务（无此原生部署控制器能力）；C 把 Step Functions 当作内置金丝雀/蓝绿工具；A 的 resource replacement 会造成中断。 |
| Q381 | A 的“configure the deployment stage for automatic rollback”不是 CodePipeline 的原生配置（自动回滚需由 CodeDeploy 部署组等实现）；C 把 Inspector 当作构建期源码扫描器；E 检查时机错误。 |
| Q389 | C 误解 macro 可跨账户整体部署，并误称 Organizations 负责维护 StackSet 的目标列表（应为 StackSets 对 Organizations 的自动部署功能）；D 误以为 Control Tower landing zone 可直接引用 CDK construct 并自动应用其变更。 |
| Q394 | E 的“Configure Amazon Athena to send … when anomalies are identified”不成立（Athena 不做异常检测、不会自动发 SNS）；C/D 的 Athena/QuickSight 不提供异常检测和推荐修复操作。 |
| Q398 | C/D 的 AWS managed key 无法修改 key policy、不支持跨账户共享；B 的“用源账户 KMS key 加密中央 vault”依赖跨账户密钥共享（备份复制应使用目标账户自己的 CMK 重新加密），违背最安全要求。 |
| Q402 | B 误解 SCP Allow 的作用并写错条件键名（`lambd:Vpclds` → `lambda:VpcIds`）；A 假设 Control Tower 存在可定制的 Lambda VPC proactive control；C 把事后检测当作“确保只能部署”的预防手段。 |
| Q403 | A/C 的 `TagManager` 并非 CDK 公开的标签管理 API（正确为 `Tags` 类）；C/D 把 AWS Service Catalog product 当作 CDK construct 使用（Service Catalog 是产品治理/预配服务，product 不能直接在 CDK 代码中组合）。 |
| Q409 | 无明显不存在的服务/API（CodeConnections source action、CodePipeline manual approval、CloudFormation Git sync 都是真实功能）；D 的问题是引入持续的部署内人工审批且未使用 Git sync/PR 评审，不是最低开销。 |
| Q417 | B 误以为中央账户订阅可收集其他账户日志（subscription filter 作用于本账户 log group），且 ARN 存 Parameter Store 没有投递作用；C 的复杂自建链路不满足最小运营开销。 |
| Q418 | C 的 standard tier 参数不可共享（只有 advanced 支持 RAM）；D 的 AWS managed key 无法跨账户授权解密；B 仅靠 IAM policy 引用他账户参数的 ARN 不足（缺 RAM share，资源访问需资源所在账户授权）。 |
| Q426 | D 把 Logs Insights 当作指标提取/发布服务（它只做查询，不生成指标）；B 的“用 CloudWatch agent 转发 Prometheus 指标”不是 CloudWatch agent 的能力；C 的轮询无法测量真实响应时间/查询延迟。 |
| Q428 | B 误以为 EKS Auto Mode 自动升级集群版本（Auto Mode 负责节点/计算自动化，不负责控制面版本自动升级）；C 的 eksctl 不是 AWS 官方 CLI 命令；D 的 IaC 不会自动触发升级。 |
| Q431 | A 把“ECS infrastructure IAM role”当作 awslogs 权限来源（EC2 启动类型用的是 container instance role）；B 的 non-blocking 模式与权限无关；D 方向相反（false 要求日志组已存在）。 |
| Q445 | B 的“Set the Kinesis data stream as the source for the S3 bucket”不是真实配置（S3 不能以 Kinesis 流为 source，Firehose 才是向 S3 投递的组件）；A 的 export task 非实时；account-level subscription filter 是真实功能。 |
| Q455 | D 误认为可直接对 rolling update（ECS deployment controller）服务套用 CodeDeploy；A 的运行时指标告警不能检测任务启动失败；B 需自研回滚 Lambda。 |
| Q458 | A 的 resource type `applications` 不存在（应为 `instance`）；C 的“CodeDeploy deployment group tag specification”不存在；B 误以为 AMI 标签会传给实例。 |
| Q459 | 无明显不存在的服务/API；错误在指标与策略不匹配：A 用内存、D 用 CPU 预测，均不反映 SQS 积压；C 定时扩展应对不了突发积压。 |
| Q461 | C 误把 reserved concurrency 当预热（provisioned concurrency 才是）；D 的 VPC 部署只会增加冷启动/网络开销；E 的 Lambda layer 不改善延迟。 |
| Q462 | C 编造了“CloudFront 分发的 identity-based policy”（CloudFront 无此请求访问控制机制）；A 的 VPC Flow Logs 不能拦截，也不覆盖 API Gateway 公网端点；B 的 WAF 无法阻止绕过 CloudFront 的直连。 |
| Q466 | B 的“把命令结果拷到 S3 每实例一个文件”不是补丁合规报告；A 的 SSM/EC2 VPC 端点不能满足 Patch Manager 访问 yum/Windows Update 补丁源（仍需经 NAT 出网）；D 的 DHMC 确实要求 IMDSv2。 |
| Q473 | A 误认为 ELB 健康检查失败会让 ECS 停任务（不会）；D 把 task role 当作启动任务所需角色（启动/拉镜像/日志用 execution role 或 instance role）；B 的权限问题不会表现为任务已启动后停止。 |
| Q477 | B 的 Fargate 无法选择操作系统/AMI；D 误以为 connection draining 能让任务优雅停止并阻止调度（它只管 LB 连接）；ASG 更新模板应使用 instance refresh 而非 blue/green。 |

#### 五、新增 104 道错题逐题事实核查（含逐选项事实判断）

> 每题列出正确项、你的错项，并逐选项核查；特别标注选项中**不存在的 AWS 概念、服务/API、配置项、条件键**或与 AWS 实际行为相反的事实点。

#### Q1｜正确答案 A｜你的答案 B｜CloudWatch Logs 与 Logs Insights

> **作答复盘**
> - **错选 B**　Logs Insights 能查出各版本的响应码分布，但运行查询不会持续向 CloudWatch 发布按操作、版本和响应码分组的计数指标。
> - **应选 A**　Lambda 把三个字段写入日志。按操作匹配的指标筛选器每命中一次就计数，并把响应码、应用版本作为维度。
>
> AWS 文档　[日志指标筛选器](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/FilterAndPatternSyntaxForMetricFilters.html)

- **题干要点**：需按 API operation、response code 和 user-agent 中的 application version 统计指标；Lambda 已能提取这三个字段。
- **逐项事实核查**：
  - A ✅：Lambda 写 CloudWatch Logs，用 metric filter 对每种操作增量计数，并把 response code、application version 设为 metric dimensions。
  - B ❌：Logs Insights 是交互式查询工具，不会持续把查询结果写成 CloudWatch 指标（你选的）。
  - C ❌：ALB access logs 只有固定字段（客户端、目标、状态码等），Lambda 的“response metadata”不会写进去，也拿不到 Lambda 返回的响应码。
  - D ❌：X-Ray subsegment/insights 不按自定义维度聚合发布 CloudWatch 指标，满足不了 operation+version+response code 的指标要求。
- **违背基本事实点**：B 的“用 Logs Insights query 自动 populate CloudWatch metrics”不是原生功能；C 的“Lambda 响应元数据写入 ALB access logs”不存在；D 的 X-Ray insights 不会生成带自定义维度的 CloudWatch 指标。

#### Q6｜正确答案 A、D、F｜你的答案 A、C、F｜KMS 与 ACM 加密管理

> **作答复盘**
> - **已选对 A、F**　这些选项可以保留。
> - **错选 C**　选项只在源账户直接建 grant，跳过了题库采用的跨账户授权步骤。共享 AMI 不会随之授予目标账户 Auto Scaling 使用加密密钥的权限。
> - **漏选 D**　源账户先在密钥策略中允许目标账户创建授权，再由目标账户为自己的 Auto Scaling 服务关联角色创建 grant，使它能使用加密快照。
>
> AWS 文档　[跨账户密钥授权](https://docs.aws.amazon.com/autoscaling/ec2/userguide/key-policy-requirements-EBS-encryption.html)

- **题干要点**：源账户有未加密 AMI 和公司创建的 KMS key，目标账户 ASG 要从共享 AMI 启动；要求所有共享的 AMI 必须加密（选三）。
- **逐项事实核查**：
  - A ✅：在源账户把未加密 AMI 复制为加密 AMI，并在 copy 动作中指定该 KMS key。
  - B ❌：用“默认 EBS 加密密钥”而不是公司创建的 KMS key，目标账户无法解密该共享 AMI。
  - C ❌：未修改 key policy 授予目标账户权限，直接在源账户为另一账户的 ASG service-linked role 创建 grant，无法让目标账户使用该密钥（你选的）。
  - D ✅：源账户改 key policy 允许目标账户创建 grant；目标账户内为 Auto Scaling group service-linked role 创建 grant。
  - E ❌：共享未加密 AMI，违反“所有共享 AMI 必须加密”。
  - F ✅：把已加密的 AMI 共享给目标账户。
- **违背基本事实点**：C 中跨账户使用 KMS key 必须先由 key policy 授权目标账户（CreateGrant/Decrypt），不能只靠源账户单方面建 grant；B 的默认 EBS 加密密钥（如 AWS 托管 key）不可用于跨账户解密共享 AMI。

#### Q7｜正确答案 A、D｜你的答案 B、D｜CodeDeploy 与 Auto Scaling 组集成

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 B**　AppSpec 告诉部署代理复制哪些文件、何时运行脚本。它既不安装代理，也不授予实例访问 CodeDeploy 的 IAM 权限。
> - **漏选 A**　新建含 CodeDeploy agent 的 AMI 版本，并给 EC2 实例的 IAM role 授予访问 CodeDeploy 的权限。

- **题干要点**：用 CodeDeploy 承担部署阶段，目标为 ASG 中的 EC2 实例（来自公共 AMI），应用打包为 RPM（选两）。
- **逐项事实核查**：
  - A ✅：新建含 CodeDeploy agent 的 AMI 版本，并给 EC2 实例的 IAM role 授予访问 CodeDeploy 的权限。
  - B ❌：AppSpec 只描述部署文件与生命周期钩子，不能“grants access to CodeDeploy”；权限来自实例 IAM role，且未体现安装 agent（你选的）。
  - C ❌：CodeDeploy 不能部署 AMI（没有以 AMI 为目标的部署类型）；用 Image Builder 造 AMI 也不属于 CodeDeploy 部署流程。
  - D ✅：在 CodeDeploy 建 application，in-place 部署，目标指定该 ASG，CodePipeline 用 CodeDeploy action。
  - E ❌：CodeDeploy 部署组只能按 tag、ASG 或 RDS 指定目标，不能逐个列出 EC2 实例 ID；ASG 内实例也应指定 ASG。
- **违背基本事实点**：B 的“AppSpec file grants access to CodeDeploy”不存在；C 的“CodeDeploy 部署新建 AMI”不存在；E 的“以具体 EC2 实例列表为部署目标”不是 CodeDeploy 的支持方式。

#### Q9｜正确答案 C｜你的答案 B｜策略即代码与持续合规

> **作答复盘**
> - **错选 B**　Trusted Advisor 不提供题目所需的 90 天轮换检查结果。即使 Lambda 定时读取检查结果，也拿不到判定所需的密钥轮换记录。
> - **应选 C**　开发 AWS Config 自定义规则（Lambda 评估密钥的创建/轮换时间），超过 90 天时发布到 SNS。

- **题干要点**：KMS 密钥采用手动轮换，需在密钥超过 90 天未轮换时通知安全团队。
- **逐项事实核查**：
  - A ❌：KMS 没有“密钥超过 90 天自动发布到 SNS”的配置或事件。
  - B ❌：Trusted Advisor 没有“KMS key 90 天未轮换”检查项，也没有“EventBridge 事件启动 Lambda 调 Trusted Advisor API”的现成机制（你选的）。
  - C ✅：开发 AWS Config 自定义规则（Lambda 评估密钥的创建/轮换时间），超过 90 天时发布到 SNS。
  - D ❌：Security Hub 没有“密钥超过 90 天未轮换”的控制项（KMS.4 只检查是否启用轮换），也没有超期发布 SNS 的原生动作。
- **违背基本事实点**：A、D 的“KMS/Security Hub 在密钥超过 90 天时发布到 SNS”均无此功能；B 的 Trusted Advisor 无此检查项。

#### Q11｜正确答案 B、C、F｜你的答案 A、D、E｜IAM Identity Center 与身份联合

> **作答复盘**
> - **错选 A**　单独写 IAM 策略没有完成授权。Identity Center 需要通过权限集把这条标签条件应用到用户登录目标账户时使用的角色。
> - **错选 D**　选项把组直接分配给 OU 和 IAM 策略。账户访问分配需要指定目标 AWS 账户、用户或组，以及权限集。
> - **错选 E**　直接给用户打标签不会把外部身份源的属性送入角色会话。题目要求使用 IdP 维护的属性，还需要配置访问控制属性映射。
> - **漏选 B**　创建 permission set，内联策略用 aws:PrincipalTag 条件限定权限范围。
> - **漏选 C**　在 IdP 建组，把组分配给 account 和 permission set。
> - **漏选 F**　启用 attributes for access control，把 IdP 属性映射为 key-value 键值对。

- **题干要点**：Control Tower landing zone，IAM Identity Center 使用外部 IdP（SAML 2.0）；需最小权限、团队只管理自己的资源（选三）。
- **逐项事实核查**：
  - A ❌：单独创建带 aws:PrincipalTag 的 IAM policy 无法在 Identity Center 分配给用户/组，权限必须通过 permission set 分配（你选的）。
  - B ✅：创建 permission set，内联策略用 aws:PrincipalTag 条件限定权限范围。
  - C ✅：在 IdP 建组，把组分配给 account 和 permission set。
  - D ❌：Identity Center 不能把组分配到 OU 和 IAM policy，只能分配到 account 并绑定 permission set（你选的）。
  - E ❌：ABAC 属性必须从 IdP 映射；Identity Center 没有“给用户打 tag 再作为 key-value 映射”的配置方式（你选的）。
  - F ✅：启用 attributes for access control，把 IdP 属性映射为 key-value 键值对。
- **违背基本事实点**：D 的“assign to OUs and IAM policies”不存在（OU 是 Organizations 概念，Permission Set 绑定 account）；E 的“在 Identity Center 给用户打标签并映射”不是受支持做法。

#### Q24｜正确答案 B｜你的答案 D｜自愈与故障转移

> **作答复盘**
> - **错选 D**　用户数据默认在首次启动时运行。仅把脚本放进去，没有持续探测实例是否失去响应，也没有触发重启的机制。
> - **应选 B**　用 OpsWorks auto healing 在实例无响应时 stop/start，并通过生命周期事件从 S3 拉取元数据。

- **题干要点**：单台 EC2 运行应用，元数据在 S3，实例重启后须重新获取；实例无响应时须自动重启或重新拉起。
- **逐项事实核查**：
  - A ❌：CloudWatch alarm 的 recover action 只针对 StatusCheckFailed_System，不是任意 stop/start；且 S3 event notification 不能直接“push 到实例”。
  - B ✅：用 OpsWorks auto healing 在实例无响应时 stop/start，并通过生命周期事件从 S3 拉取元数据。
  - C ❌：“EC2 Auto Recovery”不是可配置对象（实际是 CloudWatch alarm 的 EC2 recover 动作）；S3 event notification 同样不能推送到实例。
  - D ❌：UserData 只在实例首次启动时执行，重启不会重新运行，也没有自动检测无响应并重启的机制（你选的）。
- **违背基本事实点**：A、C 的“S3 event notification 推送到 EC2 实例”不存在（目标只有 SNS/SQS/Lambda/EventBridge）；D 把 UserData 当作每次重启都执行，与 EC2 实际行为相反。

#### Q28｜正确答案 D｜你的答案 C｜EC2 Auto Scaling

> **作答复盘**
> - **错选 C**　CloudWatch Logs subscription filter 只能匹配日志事件，不能匹配 EC2 生命周期事件。CloudWatch agent 也不能作为事件目标执行脚本。
> - **应选 D**　Terminating:Wait 生命周期钩子 + EventBridge 规则匹配 EC2 Instance-terminate Lifecycle Action 事件 → Lambda → SSM Run Command 收集日志上传 S3 → CompleteLifecycleAction。

- **题干要点**：实例因 ELB 健康检查失败被终止，需在终止前自动收集应用日志。
- **逐项事实核查**：
  - A ❌：Pending:Wait 是启动阶段的生命周期状态，不是终止阶段。
  - B ❌：不存在名为 “EC2 Instance-terminate Lifecycle Action” 的 AWS Config 规则；Config 规则也不直接触发 Step Functions。
  - C ❌：CloudWatch Logs subscription filter 只能匹配日志事件，不能匹配 EC2 生命周期事件；CloudWatch agent 也不能作为事件目标执行脚本（你选的）。
  - D ✅：Terminating:Wait 生命周期钩子 + EventBridge 规则匹配 EC2 Instance-terminate Lifecycle Action 事件 → Lambda → SSM Run Command 收集日志上传 S3 → CompleteLifecycleAction。
- **违背基本事实点**：C 的“用 CloudWatch subscription filter 匹配 EC2 事件”“事件触发 CloudWatch agent”均不存在；B 的 Config 规则名不存在；A 状态用错。

#### Q40｜正确答案 B、D｜你的答案 B、E｜多可用区与多区域架构

> **作答复盘　·　注意题库前提**
> - **已选对 B**　这些选项可以保留。
> - **题库未计分 E**　按单可用区 NAT 网关的设计，一个网关所在的可用区故障时会断开所有依赖它的出站流量。若采用区域型 NAT 网关，E 描述的跨区能力已经存在，不能据此排除 E。
> - **漏选 D**　题库按分区型 NAT 网关出题。每个可用区各建一个网关，私有子网指向本区网关，单区故障就不会切断其他区的公网出口。
>
> AWS 文档　[区域型 NAT 网关](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html)

- **题干要点**：单台 EC2 Web 服务器 + 单台 NAT instance，需整体高可用（选两）。
- **逐项事实核查**：
  - A ❌：NAT instance 不受 ASG 管理，且只改 NAT 不解决 Web 层单点。
  - B ✅：在多个 AZ 增加 EC2 实例，前置 ALB 分发流量。
  - C ❌：ALB + 单台 EC2 + recover 仍是单点，recover 只在同 AZ 恢复主机，抵御不了 AZ 故障。
  - D ✅：每个 AZ 各部署一个 NAT gateway 并更新路由表（NAT gateway 是 AZ 级资源）。
  - E ❌：单个 NAT gateway 不能跨多个 AZ，无法“spans multiple Availability Zones”（你选的）。
- **违背基本事实点**：E 的跨 AZ NAT gateway 不存在；A 把 NAT instance 放进 ASG 不可行；C 的单实例 recover 不满足多 AZ 高可用。

#### Q41｜正确答案 C｜你的答案 D｜告警到工单与聊天自动化

> **作答复盘**
> - **错选 D**　在 pipeline 阶段代码里直接调 webhook，覆盖不了审批请求等事件，也不是状态变化驱动的。
> - **应选 C**　EventBridge 规则匹配 CodePipeline Pipeline Execution State Change → SNS → 订阅的 Lambda 把事件详情发到 webhook。

- **题干要点**：CodePipeline 多阶段流水线，test 与 deploy 之间有 manual approval；需把流水线状态和审批请求近实时发到 chat webhook。
- **逐项事实核查**：
  - A ❌：CodePipeline 的 Execution State Change 是 EventBridge 事件，不写 CloudWatch Logs；CloudWatch Logs subscription filter 的目标也不包括 SNS。
  - B ❌：CloudTrail 记录管理 API 调用，CodePipeline 执行状态变化不是 CloudTrail 事件。
  - C ✅：EventBridge 规则匹配 CodePipeline Pipeline Execution State Change → SNS → 订阅的 Lambda 把事件详情发到 webhook。
  - D ❌：在 pipeline 阶段代码里直接调 webhook，覆盖不了审批请求等事件，也不是状态变化驱动的（你选的）。
- **违背基本事实点**：A 把 EventBridge 事件当成 CloudWatch Logs 日志，且 subscription filter 不能直接订阅 SNS；B 把 CodePipeline 状态变化当作 CloudTrail 事件；D 的方式不满足“审批请求/状态变化自动通知”。

#### Q44｜正确答案 D｜你的答案 B｜数据库故障转移与切换演练

> **作答复盘**
> - **错选 B**　自定义端点只决定连接发往哪些实例，不能提升跨区域副本。CloudTrail 记录操作，选项也没有把数据库故障事件交给 Lambda 的触发规则。
> - **应选 D**　EventBridge 把故障事件交给 Lambda，函数提升副本并把新端点写到 Parameter Store。应用连接失败后重新读取端点，才能切到可写实例。
>
> AWS 文档　[告警调用 Lambda](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/alarms-and-actions-Lambda.html) · [提升副本](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/AuroraMySQL.Replication.CrossRegion.Promote.html)

- **题干要点**：Aurora MySQL 兼容多 AZ 集群 + 跨 Region 只读副本做 DR，需在故障时自动把副本 promote 为主库。
- **逐项事实核查**：
  - A ❌：Route 53 latency CNAME 指向主/副本端点不合理（副本只读）；RDS 故障通知不走 CloudTrail，CloudTrail 也不会触发 Lambda。
  - B ❌：Aurora custom endpoint 用于把流量指向所选实例（主要面向读副本），不提供自动主备切换；CloudTrail 不能运行 Lambda（应由 EventBridge 投递事件）（你选的）。
  - C ❌：CloudWatch alarm 没有直接 invoke Lambda 的动作；修改应用 CloudFormation 模板并更新栈也不会 promote Aurora 副本。
  - D ✅：端点存 SSM Parameter Store；EventBridge 检测到数据库故障后运行 Lambda promote 副本并更新 Parameter Store，应用连接失败时重新读取端点。
- **违背基本事实点**：A、B 的“CloudTrail 触发 Lambda/promote”不符合实际（CloudTrail 只记录日志）；C 的“CloudWatch alarm 直接调用 Lambda”不是 alarm 的直接动作；B 把 custom endpoint 误当自动切换端点。

#### Q45｜正确答案 C｜你的答案 D｜自愈与故障转移

> **作答复盘**
> - **错选 D**　主机掉电或物理网络故障会触发系统状态检查失败。D 监控的是实例内部故障，重启也不会迁移到健康的宿主机。
> - **应选 C**　对 StatusCheckFailed_System 建 alarm，选 EC2 recover 动作，实例在新主机恢复，保留 instance ID、EBS 卷和 IP。

- **题干要点**：单台 EC2 + EBS 的 staging 网站，要求在网络连接问题或供电故障时快速恢复且尽量少丢数据。
- **逐项事实核查**：
  - A ❌：ASG desired=1 会终止并替换实例，原 EBS 数据随实例删除（默认 DeleteOnTermination），不是少丢数据的恢复。
  - B ❌：生命周期钩子没有“detach EBS volume”的能力；实例终止仍会删除 EBS 卷。
  - C ✅：对 StatusCheckFailed_System 建 alarm，选 EC2 recover 动作，实例在新主机恢复，保留 instance ID、EBS 卷和 IP。
  - D ❌：StatusCheckFailed_Instance + reboot 针对客户机 OS 层问题，reboot 不会迁移主机，解决不了主机断电/网络故障（你选的）。
- **违背基本事实点**：B 的“生命周期钩子 detach EBS 卷”不存在；D 把 Instance 状态检查/reboot 用于主机级 system 故障，与 CloudWatch/EC2 实际行为不符。

#### Q48｜正确答案 D｜你的答案 A｜Organizations 与 Control Tower 账户工厂

> **作答复盘**
> - **错选 A**　Service Catalog 只提供可供申请的产品。新账户加入时，这个方案没有自动部署的触发条件，还要手工执行 CLI 步骤。
> - **应选 D**　部署 Customizations for AWS Control Tower（CfCT），CodeCommit 仓库放 CloudFormation 模板与 SCP JSON，新账户/新 OU 自动应用。

- **题干要点**：通过 Control Tower Account Factory 新建账户时，自动部署按 OU/账户定制的 CloudFormation 模板与 SCP，要求最自动化。
- **逐项事实核查**：
  - A ❌：Service Catalog portfolios/products 不会随新账户自动部署资源；SCP 用 CLI 手工部署，不自动（你选的）。
  - B ❌：StackSet 不会自动覆盖未来新建账户；service-managed 权限的 StackSet 以 OU 为目标，管理账户不属于任何 OU，不能作为部署目标。
  - C ❌：EventBridge 不能以 Service Catalog 为目标来部署资源；CreateManagedAccount 是 Control Tower 生命周期事件，但 Service Catalog 不是其事件目标。
  - D ✅：部署 Customizations for AWS Control Tower（CfCT），CodeCommit 仓库放 CloudFormation 模板与 SCP JSON，新账户/新 OU 自动应用。
- **违背基本事实点**：C 的“EventBridge 以 Service Catalog 为目标自动部署资源”不存在；B 的“StackSet 部署到组织管理账户”不成立；A 中 Service Catalog 不负责 SCP 部署。

#### Q50｜正确答案 B｜你的答案 A｜Route 53 路由策略与区域切换

> **作答复盘**
> - **错选 A**　Lambda 读写同 Region 的普通 DynamoDB 表，两个 Region 数据不复制、不一致。也没有 latency-based routing。
> - **应选 B**　Route 53 latency-based routing + health checks → 各区域 API Gateway → 区域 Lambda → DynamoDB global table（跨区复制）。

- **题干要点**：API Gateway + Lambda + DynamoDB 三层，服务北美和欧洲用户，要求高可靠且低延迟。
- **逐项事实核查**：
  - A ❌：Lambda 读写同 Region 的普通 DynamoDB 表，两个 Region 数据不复制、不一致；也没有 latency-based routing（你选的）。
  - B ✅：Route 53 latency-based routing + health checks → 各区域 API Gateway → 区域 Lambda → DynamoDB global table（跨区复制）。
  - C ❌：Lambda 每 5 分钟轮询健康状态，故障切换最长延迟 5 分钟；欧洲只是 DR 备区，不满足低延迟。
  - D ❌：只部署北美；Lambda 在 API Gateway 所在 Region 执行，不存在“最近的 Region”；单张 DynamoDB 表无跨区复制。
- **违背基本事实点**：A 误以为每 Region 独立表即可满足全球可靠（无复制）；D 的“单区域 Lambda 在离用户最近的 Region 执行”与 Lambda 实际行为相反。

#### Q51｜正确答案 C｜你的答案 B｜变更集与嵌套栈

> **作答复盘**
> - **错选 B**　参数区不能用 Fn::ImportValue 读取其他栈的导出值。嵌套栈的 TemplateURL 需要的是模板地址，填入这个字段也不会把导出值传给资源。
> - **应选 C**　嵌套栈封装公共组件，用 Fn::ImportValue 引入 VPC/subnet 导出值，用 CreateChangeSet/ExecuteChangeSet 更新已有环境。

- **题干要点**：网络团队用 CloudFormation 导出 VPC/subnet 值；开发环境含 ALB、ASG、SG、DynamoDB 等公共组件，需自动创建并便于更新。
- **逐项事实核查**：
  - A ❌：CloudFormation StackSets 没有“Count 输入参数”这种按数量创建多环境的机制；UpdateStackSet 也不适用于此。
  - B ❌：Fn::ImportValue 不能用在 Parameters 段（Parameters 不支持 intrinsic functions）；TemplateURL 是嵌套栈模板地址，不能“访问导出值”（你选的）。
  - C ✅：嵌套栈封装公共组件，用 Fn::ImportValue 引入 VPC/subnet 导出值，用 CreateChangeSet/ExecuteChangeSet 更新已有环境。
  - D ❌：同样把 Fn::ImportValue 放进 Parameters 段，语法错误；嵌套栈也不要求按创建顺序定义资源。
- **违背基本事实点**：A 的 StackSets “Count 参数”不存在；B、D 的“Fn::ImportValue 用于 Parameters 段”不符合 CloudFormation 语法。

#### Q53｜正确答案 A、B、E｜你的答案 A、C、D｜漏洞扫描与 Inspector

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 C**　inspector:StartAssessmentRun 属 Inspector Classic 的 assessment run 模型，新版 Inspector 是持续扫描。且这是调用者权限，与实例未被扫描无关。
> - **错选 D**　EC2 Instance Connect 用于 SSH 登录，与 Inspector 扫描无关。
> - **漏选 B**　安全组允许出站 443 到 AWS Systems Manager 服务端点。
> - **漏选 E**　给实例关联的 instance profile 授予与 SSM 通信的权限（如 AmazonSSMManagedInstanceCore）。

- **题干要点**：已启用 Inspector（delegated administrator + 全部成员账户扫描），部分 EC2 出现在 “not scanning”，需排查原因（选三）。
- **逐项事实核查**：
  - A ✅：确认这些 EC2 上 SSM Agent 已安装且运行（Inspector 依赖 SSM Agent）。
  - B ✅：安全组允许出站 443 到 AWS Systems Manager 服务端点。
  - C ❌：inspector:StartAssessmentRun 属 Inspector Classic 的 assessment run 模型，新版 Inspector 是持续扫描；且这是调用者权限，与实例未被扫描无关（你选的）。
  - D ❌：EC2 Instance Connect 用于 SSH 登录，与 Inspector 扫描无关（你选的）。
  - E ✅：给实例关联的 instance profile 授予与 SSM 通信的权限（如 AmazonSSMManagedInstanceCore）。
  - F ❌：Managed-instance activation code/ID 用于本地服务器（非 EC2）注册 SSM，EC2 实例不用 activation 注册。
- **违背基本事实点**：C 的 assessment run 是 Inspector Classic 概念，Inspector v2 无此流程；F 把 EC2 当本地服务器用 activation 注册，实际应通过 instance profile。

#### Q54｜正确答案 C｜你的答案 D｜源码仓库与 CodeConnections 集成

> **作答复盘**
> - **错选 D**　pullRequestStatusChanged 关注 PR 状态变化。新建 PR 或追加提交时状态可能一直是打开，测试便没有机会启动，后续的评论也就不会产生。
> - **应选 C**　EventBridge 匹配 pullRequestCreated 与 pullRequestSourceBranchUpdated → Lambda 触发 CodePipeline（CodeBuild 跑测试）→ 把 CodeBuild badge 作为 PR 评论发布。

- **题干要点**：CodeCommit PR 需自动跑长时间测试，并让 reviewer 在 PR review 中直接看到测试结果。
- **逐项事实核查**：
  - A ❌：pullRequestStatusChanged 在 PR 状态变化时触发（如关闭/合并），不是创建或新提交时；无法保证每个 PR 都被测试。
  - B ❌：只响应 pullRequestCreated，源分支后续新提交不会重新触发测试。
  - C ✅：EventBridge 匹配 pullRequestCreated 与 pullRequestSourceBranchUpdated → Lambda 触发 CodePipeline（CodeBuild 跑测试）→ 把 CodeBuild badge 作为 PR 评论发布。
  - D ❌：同样使用 pullRequestStatusChanged，触发时机错误；且 Lambda 调 pipeline 是异步的，无法在测试完成后同步拿到结果再评论（你选的）。
- **违背基本事实点**：D、A 把 pullRequestStatusChanged 当作“PR 创建/有新代码”的触发器，与 CodeCommit 事件语义不符；CodeCommit 对应的是 pullRequestCreated / pullRequestSourceBranchUpdated。

#### Q70｜正确答案 D｜你的答案 A｜Systems Manager Automation 与 State Manager

> **作答复盘**
> - **错选 A**　SNS topic 不能直接调用 SSM Automation runbook，SNS 订阅端点里没有 Automation/runbook。
> - **应选 D**　Automation runbook 执行重启应用脚本。EventBridge 规则响应 CloudWatch alarm 进入 ALARM 状态（CloudWatch Alarm State Change 事件），以 runbook 为 target。

- **题干要点**：CloudWatch Logs 告警经 SNS 通知工程师手工重启应用；需自动重启应用（非重启实例），且运维最省。
- **逐项事实核查**：
  - A ❌：SNS topic 不能直接调用 SSM Automation runbook，SNS 订阅端点里没有 Automation/runbook（你选的）。
  - B ❌：Lambda 不能直接在 EC2 上重启应用，必须借助 SSM Run Command/Automation；由 SNS 触发 Lambda 多一层。
  - C ❌：SNS 没有“event destination”这种配置；且多一个 Lambda 调用 runbook 不如 EventBridge 直接指向 Automation 高效。
  - D ✅：Automation runbook 执行重启应用脚本；EventBridge 规则响应 CloudWatch alarm 进入 ALARM 状态（CloudWatch Alarm State Change 事件），以 runbook 为 target。
- **违背基本事实点**：A 的“配置 SNS 直接调用 runbook”不存在；C 的“Lambda 作为 SNS event destination”概念错误（是 SNS 订阅 Lambda，不是 event destination）。

#### Q71｜正确答案 A、C、E｜你的答案 B、C、E｜EventBridge 事件驱动响应

> **作答复盘**
> - **已选对 C、E**　这些选项可以保留。
> - **错选 B**　GetLoginProfile 是查询登录配置的读取操作。创建 IAM 用户产生的是 CreateUser 事件，监听 B 会漏掉新用户。
> - **漏选 A**　EventBridge 规则匹配 CloudTrail 中的 IAM CreateUser API 调用。

- **题干要点**：新出现 IAM user 时立即禁用其凭证，并通知安全团队（选三）。
- **逐项事实核查**：
  - A ✅：EventBridge 规则匹配 CloudTrail 中的 IAM CreateUser API 调用。
  - B ❌：GetLoginProfile 是读取 API，创建用户时不会触发该事件（你选的）。
  - C ✅：Lambda 禁用 access key 并删除 login profile，使凭证失效。
  - D ❌：只删除 login profile，未禁用 access key，不满足“disable credentials”。
  - E ✅：SNS topic 作为规则 target，安全团队邮箱订阅，发送通知。
  - F ❌：SQS 队列不支持邮箱订阅，邮箱地址只能订阅 SNS topic；SQS 也不是通知渠道。
- **违背基本事实点**：B 的 GetLoginProfile 不会在新建用户时发生；F 的“把邮箱订阅到 SQS 队列”不存在。

#### Q88｜正确答案 A｜你的答案 B｜Systems Manager Automation 与 State Manager

> **作答复盘　·　注意题库前提**
> - **错选 B**　每次加节点要手工改文件、commit 再部署，不是自动化。CodeDeploy 部署组也不会随实例加入自动重生成配置。
> - **应选 A**　旧题使用 OpsWorks Stacks 的 Configure 事件，节点变化后由 Chef 重建配置并重启服务。该服务已停用，只记住由成员变化自动触发配置更新这一点。
>
> AWS 文档　[OpsWorks 服务说明](https://docs.aws.amazon.com/whitepapers/latest/introduction-devops-aws/aws-opsworks.html)

- **题干要点**：集群增删节点时必须更新 /etc/cluster/nodes.config（列出当前节点 IP）并重启服务，要求自动化。
- **逐项事实核查**：
  - A ✅：用 OpsWorks Stacks 分层，Chef recipe 生成 nodes.config 并重启服务，绑定到 Configure 生命周期事件，节点变化时自动执行。
  - B ❌：每次加节点要手工改文件、commit 再部署，不是自动化；CodeDeploy 部署组也不会随实例加入自动重生成配置（你选的）。
  - C ❌：cron 轮询 S3，仍需人工编辑并上传文件，且有轮询延迟。
  - D ❌：UserData 只在实例首次启动时执行一次，无法在已有节点上“每当新实例加入就更新”，也无法自动感知新成员。
- **违背基本事实点**：D 用 UserData 实现“持续监听新增实例并更新所有节点”，与 UserData 只在首次启动运行的实际行为相反；B、C 依赖人工编辑提交。

#### Q92｜正确答案 A｜你的答案 C｜EventBridge 事件驱动响应

> **作答复盘**
> - **错选 C**　Run Command 面向受管节点执行命令，不能在 SNS 主题上运行格式化脚本。即使命中违规事件，也没有生成指定格式的通知。
> - **应选 A**　EventBridge 规则匹配 restricted-ssh 的 NON_COMPLIANT 评估结果，用 input transformer 定制消息后发布到 SNS。
>
> AWS 文档　[Config 通知](https://docs.aws.amazon.com/config/latest/developerguide/notifications-for-AWS-Config.html) · [SNS 消息过滤](https://docs.aws.amazon.com/sns/latest/dg/sns-message-filtering.html)

- **题干要点**：Config 的 restricted-ssh 规则，需在安全组 NON_COMPLIANT 时实时发送含安全组名称和 ID 的定制通知。
- **逐项事实核查**：
  - A ✅：EventBridge 规则匹配 restricted-ssh 的 NON_COMPLIANT 评估结果，用 input transformer 定制消息后发布到 SNS。
  - B ❌：Config 规则评估结果经 EventBridge 投递，不是 Config 直接推 SNS；SNS filter policy 只能按消息属性/JSON 字段匹配，不能按正文是否包含 “NON_COMPLIANT” 文本过滤。
  - C ❌：EventBridge 不能“对 SNS topic 调用 SSM Run Command”；Run Command 是给 EC2 执行命令，不用于格式化通知，也没有 input transformer（你选的）。
  - D ❌：匹配所有规则的 NON_COMPLIANT，无法限定 restricted-ssh；input transformer 不能按某条规则名单独配置。
- **违背基本事实点**：C 的“对 SNS topic 调用 SSM Run Command”不存在；B 的“Config 直接推评估结果到 SNS”与“SNS filter policy 按正文文本过滤”不符合实际。

#### Q95｜正确答案 B｜你的答案 D｜基础设施变更流水线与回滚

> **作答复盘**
> - **错选 D**　rollback-stack 命令存在，但只适用于 CREATE_FAILED 或 UPDATE_FAILED。题中已经进入 UPDATE_ROLLBACK_FAILED，手动删掉伸缩组也没有修复角色缺失的权限。
> - **应选 B**　先补回角色管理伸缩组所需的权限，再执行 continue-update-rollback，让 CloudFormation 从中断处继续回滚。
>
> AWS 文档　[rollback-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/rollback-stack.html) · [continue-update-rollback](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/continue-update-rollback.html)

- **题干要点**：栈更新失败且回滚失败，状态为 UPDATE_ROLLBACK_FAILED（ASG 资源失败）；不允许绕过 CloudFormation 修改资源。
- **逐项事实核查**：
  - A ❌：update-stack-set 只用于 StackSet，不能解决单个栈的 UPDATE_ROLLBACK_FAILED。
  - B ✅：先给 IAM 角色补齐更新所需权限，再执行 aws cloudformation continue-update-rollback 完成回滚。
  - C ❌：配额不是报错原因；cancel-update-stack 只能用于 UPDATE_IN_PROGRESS 等状态，不适用于 UPDATE_ROLLBACK_FAILED。
  - D ❌：不存在 aws cloudformation rollback-stack 命令；删除 ASG 资源绕开 CloudFormation 违反要求且会导致栈状态不一致（你选的）。
- **违背基本事实点**：D 的 rollback-stack CLI 命令不存在；C 的 cancel-update-stack 适用状态与题目相反。

#### Q102｜正确答案 A｜你的答案 D｜安全事件响应

> **作答复盘**
> - **错选 D**　CloudTrail 可以委派管理员，但跟踪记录本身不能识别受侵实例。SCP 也无法主动打开流日志，这条路径缺少产生威胁发现的检测服务。
> - **应选 A**　在管理账户指定 GuardDuty administrator account。把现有账户加为成员（新账户可组织级自动启用）。在管理员账户建 EventBridge 规则匹配 GuardDuty 事件并转发到 SNS。
>
> AWS 文档　[CloudTrail 委派管理](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-add-delegated-administrator.html)

- **题干要点**：Organizations 多账户（EC2+S3），需检测被入侵 EC2、可疑网络活动、异常 API 调用，覆盖现有与未来账户，并通过现有 SNS 通知。
- **逐项事实核查**：
  - A ✅：在管理账户指定 GuardDuty administrator account；把现有账户加为成员（新账户可组织级自动启用）；在管理员账户建 EventBridge 规则匹配 GuardDuty 事件并转发到 SNS。
  - B ❌：用 invitation 邀请、再靠 StackSet 接受邀请，不符合 Organizations 最佳实践，也无法预先覆盖未来新建账户。
  - C ❌：CloudTrail + VPC Flow Logs + Security Hub 不能替代 GuardDuty 的威胁检测；且 SCP 不能“启用 VPC Flow Logs”。
  - D ❌：不存在“CloudTrail administrator account”这种委派管理员概念；SCP 不能启用 VPC Flow Logs；方案没有 GuardDuty，检测不到被入侵 EC2 和可疑网络（你选的）。
- **违背基本事实点**：C、D 的“用 SCP 为每个账户启用 VPC Flow Logs”不成立（SCP 是权限护栏，不部署或启用服务）；D 的 “CloudTrail administrator account” 概念不存在。

#### Q105｜正确答案 B｜你的答案 C｜CloudFormation 自定义资源、宏与模块

> **作答复盘**
> - **错选 C**　自定义资源要向响应 URL 返回执行结果。给 Lambda 增加 UpdateStack 权限不会发送这个响应，栈仍会等到超时。
> - **应选 B**　自定义资源 Lambda 必须向 CloudFormation 提供的 pre-signed URL（ResponseURL）返回响应（Status SUCCESS/FAILED、PhysicalResourceId 等），否则 CFN 等到超时。

- **题干要点**：自定义资源 Lambda 已成功创建 AD Connector，但 CloudFormation 一直停在 CREATE_IN_PROGRESS。
- **逐项事实核查**：
  - A ❌：Lambda 代码成功退出不等于 CloudFormation 收到完成信号。
  - B ✅：自定义资源 Lambda 必须向 CloudFormation 提供的 pre-signed URL（ResponseURL）返回响应（Status SUCCESS/FAILED、PhysicalResourceId 等），否则 CFN 等到超时。
  - C ❌：自定义资源 Lambda 不需要 cloudformation:UpdateStack 权限；缺少响应才是根因（你选的）。
  - D ❌：Lambda 已成功创建 AD Connector，说明 ds:ConnectDirectory 权限已具备，与此问题无关。
- **违背基本事实点**：C 把根因归到并不必需的 UpdateStack 权限；A 误以为代码退出即等于自定义资源完成。

#### Q109｜正确答案 A｜你的答案 B｜EventBridge 事件驱动响应

> **作答复盘**
> - **错选 B**　cloudtrail-enabled 按周期检查。若日志恰好在检查后被关闭，要等下一轮才发现，无法把停记时间压到最短。
> - **应选 A**　EventBridge 规则匹配 CloudTrail StopLogging 事件 → Lambda 调 StartLogging（ARN 取事件中的 resource），近实时恢复。

- **题干要点**：CloudTrail 被关闭时自动重新开启，要求日志投递停机时间最少。
- **逐项事实核查**：
  - A ✅：EventBridge 规则匹配 CloudTrail StopLogging 事件 → Lambda 调 StartLogging（ARN 取事件中的 resource），近实时恢复。
  - B ❌：Config 托管规则 cloudtrail-enabled 是周期性评估，发现 StopLogging 有最长约 1 小时延迟，不满足最少停机（你选的）。
  - C ❌：每 5 分钟定时轮询仍有最长 5 分钟延迟，且不是事件驱动。
  - D ❌：自建 t2.nano 每 5 分钟轮询，延迟大、运维成本高，不是最少停机方案。
- **违背基本事实点**：B 把周期性 Config 评估当作实时检测；本题要求最少停机，轮询类方案（B/C/D）都产生明显延迟窗口。

#### Q110｜正确答案 A、D｜你的答案 B、D｜CodeArtifact 制品仓库

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 B**　现有桶策略已经通过 aws:PrincipalOrgID 限定组织，组织内的 CodeBuild 角色也在范围内。换成单一角色 ARN 不能解决缺失的另一侧授权。
> - **漏选 A**　CodeArtifact 的包数据存放在 S3，无互联网 VPC 需创建 Amazon S3 gateway endpoint 并更新子网路由表。

- **题干要点**：仓库策略已允许 Principal "*" 且 aws:PrincipalOrgID 为组织 ID；CodeBuild 在无互联网的 VPC 中，已建 CodeArtifact VPC endpoint 仍下载失败（选两）。
- **逐项事实核查**：
  - A ✅：CodeArtifact 的包数据存放在 S3，无互联网 VPC 需创建 Amazon S3 gateway endpoint 并更新子网路由表。
  - B ❌：策略已用 Principal "*" + aws:PrincipalOrgID 覆盖组织内账户（包括该 CodeBuild 角色），无需把 Principal 改成角色 ARN（你选的）。
  - C ❌：AWS RAM 不用于共享 CodeArtifact 仓库；跨账户访问通过 repository policy 实现。
  - D ✅：CodeBuild 角色需具备 CodeArtifact 权限（GetAuthorizationToken、GetRepositoryEndpoint、ReadFromRepository）以及 sts:GetServiceBearerToken。
  - E ❌：CodeArtifact 在组织中的 delegated administrator 与本题的连通性/角色权限问题无关，也解决不了无法下载。
- **违背基本事实点**：C 的“用 AWS RAM 共享 CodeArtifact 仓库”不是支持的共享方式；B 忽视已有组织条件策略，改 Principal 不能解决根因（缺少 S3 连通性和角色权限）。

#### Q113｜正确答案 C｜你的答案 A｜Run Command 与 Session Manager

> **作答复盘**
> - **错选 A**　EventBridge 没有“用户登录 EC2 实例”这类 EC2 事件。EC2 Instance Connect 依赖网络且不提供 Session Manager 式会话审计。cfn-init 也不解决访问模式。
> - **应选 C**　Image Builder 重建 AMI 内置最新 SSM Agent。ASG 实例挂 AmazonSSMManagedInstanceCore 角色。Session Manager 登录（走已建 VPC endpoint）。会话日志写 S3。S3 事件通知经 SNS 通知安全团队。

- **题干要点**：多账户、无互联网（已建 VPC endpoints）的定制 AMI EC2，需集中可控的登录访问，并在每次访问时通知安全团队。
- **逐项事实核查**：
  - A ❌：EventBridge 没有“用户登录 EC2 实例”这类 EC2 事件；EC2 Instance Connect 依赖网络且不提供 Session Manager 式会话审计；cfn-init 也不解决访问模式（你选的）。
  - B ❌：NAT gateway + bastion 为该敏感环境打开外网通道，违反无互联网要求；生命周期钩子也不用于登录审计。
  - C ✅：Image Builder 重建 AMI 内置最新 SSM Agent；ASG 实例挂 AmazonSSMManagedInstanceCore 角色；Session Manager 登录（走已建 VPC endpoint）；会话日志写 S3；S3 事件通知经 SNS 通知安全团队。
  - D ❌：Automation 不是构建 AMI 的服务（应用 Image Builder）；AWS Config 不能“附加 SCP 到组织根账户”；SCP 是权限护栏，不会“允许”实例连接 SSM。
- **违背基本事实点**：A 的“EventBridge 监听 EC2 登录事件”不存在；D 的“AWS Config 附加 SCP”与“SCP 用于允许连接 SSM”均不存在且与 SCP 行为相反；B 与无互联网前提冲突。

#### Q127｜正确答案 C、D｜你的答案 B、E｜基础设施变更流水线与回滚

> **作答复盘**
> - **错选 B**　drift detection 只做差异检测，不会自动修复/恢复资源，也不能推进回滚。
> - **错选 E**　UPDATE_ROLLBACK_FAILED 状态下不能直接 UpdateStack，必须先完成回滚。
> - **漏选 C**　执行 ContinueUpdateRollback（可跳过无法回滚的资源）是恢复该状态的标准操作。
> - **漏选 D**　先把阻碍回滚的资源恢复到栈预期的状态，否则重试时仍会碰到同一处差异，回滚无法完成。

- **题干要点**：CloudFormation 模板更新失败后自动回滚，堆栈卡在 UPDATE_ROLLBACK_FAILED，需两步让回滚完成。
- **逐项事实核查**：
  - A ❌：给 CloudFormation 角色加 FullAccess 既过宽也解决不了回滚失败。
  - B ❌：drift detection 只做差异检测，不会自动修复/恢复资源，也不能推进回滚（你选的）。
  - C ✅：执行 ContinueUpdateRollback（可跳过无法回滚的资源）是恢复该状态的标准操作。
  - D ✅：手动把资源调整到与堆栈预期一致，再继续回滚。
  - E ❌：UPDATE_ROLLBACK_FAILED 状态下不能直接 UpdateStack，必须先完成回滚（你选的）。
- **违背基本事实点**：B 声称用 drift detection“自动恢复资源”，不存在这种修复能力；E 与 CloudFormation 实际行为相反（该状态禁止普通更新）。

#### Q129｜正确答案 B、C、E｜你的答案 A、B、C｜CodeBuild 构建与测试自动化

> **作答复盘**
> - **已选对 B、C**　这些选项可以保留。
> - **错选 A**　构建结束时删除文件只能清理工作目录。明文凭证仍留在源代码或构建配置中，能读取它们的人仍能看到凭证。
> - **漏选 E**　用 SSM Run Command 代替 scp/ssh，避免密钥文件和开放 SSH。

- **题干要点**：buildspec.yaml 把 AK/SK 和 DB 密码明文写入 env，通过 scp/ssh 直连实例；要求按安全最佳实践整改（选三）。
- **逐项事实核查**：
  - A ❌：CodeBuild 每次构建都在独立临时容器中运行，不存在“其他 CodeBuild 用户能看到残留文件”，且清理文件不解决硬编码凭证（你选的）。
  - B ✅：改用 CodeBuild 服务角色权限，从环境变量移除 AK/SK。
  - C ✅：DB_PASSWORD 改为 Parameter Store 的 SecureString，并移除环境变量。
  - D ❌：把密钥放 S3 明文下载，不是安全做法。
  - E ✅：用 SSM Run Command 代替 scp/ssh，避免密钥文件和开放 SSH。
  - F ❌：XOR + Base64 只是混淆不是加密，仍可还原。
- **违背基本事实点**：A 的“临时容器会被其他 CodeBuild 用户看到”不成立；F 把混淆当加密不符合安全实践；D 在 S3 中存明文变量不安全。

#### Q136｜正确答案 A｜你的答案 D｜流水线自动化测试分层

> **作答复盘**
> - **错选 D**　Multi-AZ 集群本身就存在，先部署更新、失败再 failover 无法回退数据变更，也不是部署前测试。
> - **应选 A**　CodeBuild buildspec 从生产快照恢复 DB cluster，跑集成测试后删除，属于部署前的隔离测试。

- **题干要点**：生产为 RDS Multi-AZ DB cluster，CI 需在部署到生产库之前测试变更。
- **逐项事实核查**：
  - A ✅：CodeBuild buildspec 从生产快照恢复 DB cluster，跑集成测试后删除，属于部署前的隔离测试。
  - B ❌：先部署到生产再审计 DCL 日志，违反“部署前测试”。
  - C ❌：用“Update requires: Replacement”属性替换 DB instance，既不是测试也影响生产。
  - D ❌：Multi-AZ 集群本身就存在，先部署更新、失败再 failover 无法回退数据变更，也不是部署前测试（你选的）。
- **违背基本事实点**：C 中的“Update requires: Replacement property”只是 CloudFormation 文档的标注，并非可编写的配置属性；D 的 failover 只切换可用性，不会撤销已执行的数据库变更。

#### Q138｜正确答案 B、D｜你的答案 A、D｜KMS 与 ACM 加密管理

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 A**　默认 aws/secretsmanager 密钥由 AWS 管理，其密钥策略不可编辑，无法用它限制为仅 Lambda 解密。
> - **漏选 B**　新建 CMK 信任 Secrets Manager 并仅允许 Lambda 执行角色解密，Secret 改用该 CMK。

- **题干要点**：Secrets Manager 用默认 KMS 密钥加密，需确保只有 Lambda 执行角色能读取，且遵循最小权限（选两）。
- **逐项事实核查**：
  - A ❌：默认 aws/secretsmanager 密钥由 AWS 管理，其密钥策略不可编辑，无法用它限制为仅 Lambda 解密（你选的）。
  - B ✅：新建 CMK 信任 Secrets Manager 并仅允许 Lambda 执行角色解密，Secret 改用该 CMK。
  - C ❌：允许账户 root principal 解密范围和权限过大，违反最小权限。
  - D ✅：把 Lambda 执行角色的 KMS 权限按资源级限定到对应密钥，使其能解密 Secret。
  - E ❌：移除执行角色全部 KMS 权限后 Lambda 无法解密 Secret。
- **违背基本事实点**：A 与 KMS 实际行为相反（AWS 托管密钥的密钥策略不可修改）；E 会导致功能不可用。

#### Q140｜正确答案 A｜你的答案 C｜CodePipeline 流水线编排

> **作答复盘**
> - **错选 C**　CloudWatchAlarm 可以作为阶段条件规则。C 把它当作可添加的流水线动作，未配置按告警状态让阶段检查失败的实际机制。
> - **应选 A**　在相邻区域的部署阶段之间调用 Step Functions 检查告警。若状态为 ALARM，工作流返回失败，流水线就不会继续向下一区域发布。
>
> AWS 文档　[阶段条件](https://docs.aws.amazon.com/codepipeline/latest/userguide/rule-reference-CloudWatchAlarm.html)

- **题干要点**：多 Region 流水线每个 Region 一阶段，需在进入下一 Region 前确认 CloudWatch alarm 未处于 ALARM。
- **逐项事实核查**：
  - A ✅：级间新阶段调用 Step Functions 检查 alarm，ALARM 时以错误退出，从而阻断流水线。
  - B ❌：CodeDeploy 不能部署 CloudFormation 模板，替换掉 CloudFormation action 也不符合原架构。
  - C ❌：CodePipeline 没有“CloudWatch alarm action”这种阶段配置项，也没有用于配置 alarm 动作的 stage 类型（你选的）。
  - D ❌：CloudWatch agent 不会向 Route 53 health check 上报状态；alarm action 也不能让流水线阶段报错退出。
- **违背基本事实点**：C 中“为 pipeline stage 配置 CloudWatch alarm action”这一配置不存在；D 中 CloudWatch agent 向 Route 53 health check 上报状态、CloudWatch alarm action 直接使 pipeline 出错退出均不存在。

#### Q153｜正确答案 B｜你的答案 C｜策略即代码与持续合规

> **作答复盘**
> - **错选 C**　“确保各 IAM 组没有 associate-address 权限”只是移除允许、不是显式 Deny，若用户通过其他策略获得权限仍可附着。定时 Lambda 也非持续检测。
> - **应选 B**　IAM 组附加 Deny associate-address 策略进行预防。自定义 AWS Config rule 持续检查带 production 标签的实例是否绑定 EIP 并告警。

- **题干要点**：禁止开发者把 EIP 附着到实例，并且生产实例在任何时刻挂有 EIP 时都要通知安全团队。
- **逐项事实核查**：
  - A ❌：Athena 查 CloudTrail 只能事后审计，Lambda 解除是事后补救，不满足“任何时刻”的持续检测。
  - B ✅：IAM 组附加 Deny associate-address 策略进行预防；自定义 AWS Config rule 持续检查带 production 标签的实例是否绑定 EIP 并告警。
  - C ❌：“确保各 IAM 组没有 associate-address 权限”只是移除允许、不是显式 Deny，若用户通过其他策略获得权限仍可附着；定时 Lambda 也非持续检测（你选的）。
  - D ❌：在 EC2 实例角色上放 Deny associate-address 不会约束开发者自己的身份权限，属于概念错配。
- **违背基本事实点**：D 中“给 EC2 实例的 IAM role 加 deny associate-address 权限即可阻止开发者操作”不成立（实例角色只限制实例上的 API 调用）；C 的“没有权限”不能替代 Deny 策略。

#### Q165｜正确答案 A、B、E｜你的答案 B、D、E｜Auto Scaling 活动与生命周期排查

> **作答复盘**
> - **已选对 B、E**　这些选项可以保留。
> - **错选 D**　仅把 desired capacity 加 1 仍引用已删除的 AMI，扩容继续失败。
> - **漏选 A**　原启动模板引用的 AMI 已删除。用可用的新 AMI 建模板并让伸缩组引用它，扩容时才有可启动的镜像。

- **题干要点**：ASG 使用的 AMI 被删除，扩容因 AMI ID 不存在失败；实例无引导脚本，需三步恢复（选三）。
- **逐项事实核查**：
  - A ✅：用新 AMI 新建 launch template。
  - B ✅：把 ASG 更新为使用新 launch template。
  - C ❌：把 desired capacity 调到 0 不能修复 AMI 引用。
  - D ❌：仅把 desired capacity 加 1 仍引用已删除的 AMI，扩容继续失败（你选的）。
  - E ✅：从 ASG 中运行中的实例创建新 AMI，保留预构建内容。
  - F ❌：从 OS 公共 AMI 复制只能得到干净系统，缺少预构建的应用。
- **违背基本事实点**：无（D 并非虚构概念，只是仍引用不存在的 AMI ID，无法满足需求）。

#### Q171｜正确答案 B｜你的答案 D｜CodeBuild 构建与测试自动化

> **作答复盘**
> - **错选 D**　report group 不能作为 artifact 配置，CodeBuild 没有“把 report group 设为 artifact 并设对象过期”的机制。
> - **应选 B**　buildspec 中配置 report group。EventBridge 在构建完成时触发 Lambda 把报告复制到 S3。S3 Lifecycle 90 天过期。

- **题干要点**：CodeBuild 输出测试报告，需保留 90 天。
- **逐项事实核查**：
  - A ❌：S3 deploy action 是部署制品到 S3 的动作，不处理测试报告。
  - B ✅：buildspec 中配置 report group；EventBridge 在构建完成时触发 Lambda 把报告复制到 S3；S3 Lifecycle 90 天过期。
  - C ❌：CodePipeline 的 test action 不提供“报告过期时间”配置，buildspec 里也不存在该配置项。
  - D ❌：report group 不能作为 artifact 配置，CodeBuild 没有“把 report group 设为 artifact 并设对象过期”的机制（你选的）。
- **违背基本事实点**：D 中“在 buildspec 将 report group 配置为 artifact”不存在（report group 与 artifacts 是不同的输出类型）；C 中“report expiration time”配置项不存在。

#### Q173｜正确答案 B｜你的答案 A｜Systems Manager Automation 与 State Manager

> **作答复盘**
> - **错选 A**　CloudFormation launch template 没有 SSMAssociation 属性，且单独创建 SSM document 不会自动关联到实例。
> - **应选 B**　launch template 打标签。AWS::SSM::Association 按标签把 AWS-JoinDirectoryServiceDomain runbook 关联到实例。附加 AmazonSSMManagedInstanceCore 与 AmazonSSMDirectoryServiceAccess。

- **题干要点**：Windows EC2 加入 AWS Managed Microsoft AD，全部由 CloudFormation 定义，要求最高运维效率。
- **逐项事实核查**：
  - A ❌：CloudFormation launch template 没有 SSMAssociation 属性，且单独创建 SSM document 不会自动关联到实例（你选的）。
  - B ✅：launch template 打标签；AWS::SSM::Association 按标签把 AWS-JoinDirectoryServiceDomain runbook 关联到实例；附加 AmazonSSMManagedInstanceCore 与 AmazonSSMDirectoryServiceAccess。
  - C ❌：“AWS-CreateManagedWindowsInstanceWithApproval” runbook 不存在，且 SSM Association 的目标是实例不是 Auto Scaling group。
  - D ❌：user data 从 Secrets Manager 拉管理员凭证做 domain join，凭证管理过宽且附 SecretsManagerReadWrite 违反最小权限。
- **违背基本事实点**：A 的 launch template 不存在 SSMAssociation 属性；C 的 runbook 名称不存在且 Association 不能以 ASG 为目标；D 的 SecretsManagerReadWrite 权限过宽。

#### Q179｜正确答案 B、C、E｜你的答案 B、C、F｜Elastic Beanstalk 部署策略

> **作答复盘**
> - **已选对 B、C**　这些选项可以保留。
> - **错选 F**　滚动更新会逐批替换旧版本，中途失败时部分实例已更新，可能留下混合版本，无法靠丢弃一组新实例就撤销此次发布。
> - **漏选 E**　不可变部署保留原实例，先在独立的新实例组验证新版本。健康检查失败时可以直接终止新实例，旧版本继续服务。

- **题干要点**：Ruby 应用部署到 EB，需 RDS 数据独立留存、自动扩缩与高可用、自动回滚、失败告警（选三）。
- **逐项事实核查**：
  - A ❌：RDS 作为 EB 配置的一部分，生命周期绑定堆栈，不满足“数据独立持久”。
  - B ✅：RDS 部署在 EB 外部。
  - C ✅：在 EB 配置通知邮箱向应用团队告警。
  - D ❌：EventBridge 监控 AWS Health 事件不是部署失败通知。
  - E ✅：immutable 部署支持自动回滚。
  - F ❌：rolling 部署不支持自动回滚到原版本，不满足要求（你选的）。
- **违背基本事实点**：无（F 的 rolling 是真实策略，只是 EB 的 rolling 部署不支持回滚，需重新部署）。

#### Q180｜正确答案 C、E｜你的答案 A、E｜跨账户流水线与审批门禁

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 A**　CodePipeline 没有“把 action 写入 CloudWatch Logs”的配置功能。
> - **漏选 C**　审批是一次 API 操作。让 CloudTrail 把审计记录写入 S3，才能追查谁在什么时间提交了审批结果。

- **题干要点**：安全团队成员须在部署生产前审批，且审批需被记录并长期保存（选两）。
- **逐项事实核查**：
  - A ❌：CodePipeline 没有“把 action 写入 CloudWatch Logs”的配置功能（你选的）。
  - B ❌：不存在“每个 pipeline stage 结束时把 action 写入 S3”的配置。
  - C ✅：用 CloudTrail trail 将日志投递到 S3，记录审批操作。
  - D ❌：自定义 action + Lambda 做审批不是标准门禁，也不自动产生可保留的审批记录。
  - E ✅：在部署前加 manual approval action，并授权安全团队审批。
- **违背基本事实点**：A、B 描述的“CodePipeline 将 action 写入 CloudWatch Logs / 每阶段末写入 S3”配置项均不存在。

#### Q181｜正确答案 C｜你的答案 A｜Service Catalog 自助交付

> **作答复盘**
> - **错选 A**　用 service role 部署不限定模板范围，drift detection 是手动/按需检测，不是自动监控。
> - **应选 C**　仅通过 Service Catalog（用 launch constraint 以产品角色启动），并用 AWS Config rules 检测漂移。

- **题干要点**：业务团队只能通过预批准的 CloudFormation 模板部署，并需自动监控资源漂移。
- **逐项事实核查**：
  - A ❌：用 service role 部署不限定模板范围，drift detection 是手动/按需检测，不是自动监控（你选的）。
  - B ❌：AWS Config rules 可查漂移，但 service role 方式不能强制只使用预批准模板。
  - C ✅：仅通过 Service Catalog（用 launch constraint 以产品角色启动），并用 AWS Config rules 检测漂移。
  - D ❌：template constraint 只约束模板选择，EventBridge 不能检测漂移。
- **违背基本事实点**：D 中 EventBridge 不具备漂移检测能力；A 中 CloudFormation drift detection 不是自动持续监控。

#### Q196｜正确答案 B、E｜你的答案 C、E｜cfn-init 与 cfn-signal 实例引导

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 C**　新建 Auto Scaling group 不会影响现有实例。AutoScalingScheduledAction 策略只用于计划扩缩容，与元数据更新无关。
> - **漏选 B**　改为 cfn-init，并安装 cfn-hup 监听元数据变化来重新应用。

- **题干要点**：修改模板 user data 并更新堆栈后，运行中的 EC2 未更新应用；实例已有 AmazonSSMManagedInstanceCore，需两步。
- **逐项事实核查**：
  - A ❌：user data 仅在实例启动时执行，MIME/cloud-config 的 scripts-user always 也不会让已有实例重跑。
  - B ✅：改为 cfn-init，并安装 cfn-hup 监听元数据变化来重新应用。
  - C ❌：新建 Auto Scaling group 不会影响现有实例；AutoScalingScheduledAction 策略只用于计划扩缩容，与元数据更新无关（你选的）。
  - D ❌：把 Run Command 命令写在 user data 里，user data 只在新实例启动时执行，无法作用于已运行实例。
  - E ✅：SSM document + State Manager association 对运行中实例生效。
- **违背基本事实点**：C 中 AutoScalingScheduledAction update policy 不用于更新元数据；D 中 user data 不能对已运行实例重新执行。

#### Q197｜正确答案 B、D、E｜你的答案 A、C、E｜IAM Identity Center 与身份联合

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 A**　IAM Identity Center 的外部 IdP 只支持 SAML 2.0，无法接入仅支持 OIDC 的 auth.company.com。
> - **错选 C**　选项用了 sts.amazon.com:aud。题目的 OIDC 提供商是 auth.company.com，信任条件应检查 auth.company.com:aud，否则匹配不到令牌的受众。
> - **漏选 B**　用 provider URL、audience 创建 IAM OIDC identity provider。
> - **漏选 D**　信任策略按 auth.company.com:aud 条件允许 OIDC IdP 代入角色。

- **题干要点**：现有 IdP 仅支持 OIDC，应用需安全调用指定账户 S3 API（选三）。
- **逐项事实核查**：
  - A ❌：IAM Identity Center 的外部 IdP 只支持 SAML 2.0，无法接入仅支持 OIDC 的 auth.company.com（你选的）。
  - B ✅：用 provider URL、audience 创建 IAM OIDC identity provider。
  - C ❌：信任策略条件键写成 `sts.amazonaws.com:aud`，键名错误，应为 `<provider>:aud`（你选的）。
  - D ✅：信任策略按 `auth.company.com:aud` 条件允许 OIDC IdP 代入角色。
  - E ✅：使用 AssumeRoleWithWebIdentity 获取临时凭证。
  - F ❌：GetFederationToken 需要 IAM 用户长期凭证，不能用于 OIDC web identity 联合。
- **违背基本事实点**：A 与 Identity Center 实际行为相反（不支持 OIDC-only IdP）；C 的 `sts.amazonaws.com:aud` 条件键不存在；F 的 GetFederationToken 不适用于 OIDC 联合。

#### Q201｜正确答案 B、C、E｜你的答案 B、E｜Application Auto Scaling 与 Lambda 并发

> **作答复盘　·　注意题库前提**
> - **已选对 B、E**　本题没有错选，只漏选了一项。
> - **漏选 C**　B 已减少初始请求等待，E 已通过连接池减少反复建连。题目要求选三项，题库另计 C，用就近的区域只读副本分担读查询。它只有在存在跨区域读需求时才有额外收益。
>
> AWS 文档　[Aurora 全球数据库](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html)

- **题干要点**：Lambda 能扛峰值但初始突发有延迟，主因是频繁建立数据库连接；需三步提升弹性（选三）。
- **逐项事实核查**：
  - A ❌：reserved concurrency 只保留/限制并发上限，不能消除初始突发冷启动。
  - B ✅：配置更高 provisioned concurrency 预热实例，降低初始延迟。
  - C ✅：转为 Aurora global database，按客户位置在额外 Region 加 Aurora Replicas（答案所选项）。
  - D ❌：把连接初始化代码移入 handler，会使每次调用都重建连接，与最佳实践相反。
  - E ✅：用 RDS Proxy 复用数据库连接。
- **违背基本事实点**：D 与 Lambda 实际行为相反（handler 外的 init 阶段才可跨调用复用连接/包）。

#### Q206｜正确答案 B｜你的答案 A｜CloudFormation Hooks 与主动控制

> **作答复盘**
> - **错选 A**　这个条件只在对象上传时检查加密请求头。即使桶在 CloudFormation 创建时没有配置 SSE-KMS，也不会触发 PutObject 的拒绝条件。
> - **应选 B**　Control Tower proactive controls + CloudFormation hooks，在创建前主动阻断不合规资源。

- **题干要点**：Control Tower + CloudFormation 创建 S3 桶时，要求强制使用 KMS 加密。
- **逐项事实核查**：
  - A ❌：SCP 只对 s3:PutObject 请求头做限制，约束的是对象写入而非建桶时强制 KMS 加密，且不覆盖 CloudFormation 建桶路径（你选的）。
  - B ✅：Control Tower proactive controls + CloudFormation hooks，在创建前主动阻断不合规资源。
  - C ❌：detective controls 是事后检测，无法在创建时拦截。
  - D ❌：AWS Config rule 是检测型，不能阻止不合规创建；加 SCP 保护 Config 也不使其变成预防控制。
- **违背基本事实点**：A 的 SCP 条件针对 PutObject 加密头，不会强制桶创建时使用 KMS；C 的 detective controls 不具备创建时阻断能力。

#### Q208｜正确答案 B、C、D｜你的答案 B、C、E｜容器可观测性与托管 Prometheus

> **作答复盘**
> - **已选对 B、C**　这些选项可以保留。
> - **错选 E**　AMP 不通过用户侧 IAM role 发布 SNS，改角色权限无法授权 AMP 发消息。
> - **漏选 D**　修改 SNS access policy，授予服务主体 aps.amazonaws.com sns:Publish 与 sns:GetTopicAttributes。

- **题干要点**：EKS 工作负载用 Amazon Managed Service for Prometheus，需把告警发到同账户 SNS（选三）。
- **逐项事实核查**：
  - A ❌：remote write URL 只用于写入指标，不能用来向 SNS 发告警。
  - B ✅：创建检查各容器可用性的 alerting rule。
  - C ✅：为 SNS topic 创建 Alertmanager 配置。
  - D ✅：修改 SNS access policy，授予服务主体 aps.amazonaws.com sns:Publish 与 sns:GetTopicAttributes。
  - E ❌：AMP 不通过用户侧 IAM role 发布 SNS，改角色权限无法授权 AMP 发消息（你选的）。
  - F ❌：OIDC provider/EKS service account 是给 Pod 访问 AWS 用的，与 AMP 发告警无关。
- **违背基本事实点**：E 与 AMP 实际行为相反（AMP alert manager 通过 SNS 主题策略向 aps.amazonaws.com 授权，不使用客户 IAM role）；A 把 remote write 当作告警通道。

#### Q216｜正确答案 D｜你的答案 B｜无服务器弹性与异步调用

> **作答复盘**
> - **错选 B**　减小 batch size、提高队列吞吐配额、加并发都不处理无效消息，无法避免重试拖累有效数据。
> - **应选 D**　保持 batch size，用 ReportBatchItemFailures 只上报失败项，并把无效消息送入 DLQ，避免阻塞有效消息。

- **题干要点**：Lambda 处理 SQS 标准队列，存在无效数据消息导致有效消息错过处理时限，需保证有效消息按时完成。
- **逐项事实核查**：
  - A ❌：增大 batch size 不解决无效数据；SQS 队列类型创建后不能原地从标准改为 FIFO。
  - B ❌：减小 batch size、提高队列吞吐配额、加并发都不处理无效消息，无法避免重试拖累有效数据（你选的）。
  - C ❌：S3 Transfer Acceleration 与消息处理无关；增大 batch size 也无帮助。
  - D ✅：保持 batch size，用 ReportBatchItemFailures 只上报失败项，并把无效消息送入 DLQ，避免阻塞有效消息。
- **违背基本事实点**：A 中“把现有标准队列改为 FIFO 队列”不成立（SQS 不支持原地转换队列类型，需新建队列）；C 的 S3 Transfer Acceleration 与该问题无关。

#### Q222｜正确答案 B｜你的答案 C｜Organizations 与 Control Tower 账户工厂

> **作答复盘**
> - **错选 C**　StackSets 部署 AWS Config rules 只是检测控制，缺预防控制。
> - **应选 B**　Control Tower landing zone + OUs + controls + trusted access，既有账号注册到对应 OU，新账号用 Account Factory 开通。

- **题干要点**：Organizations 多账户、各团队安全配置不同，需预防性与检测性控制并覆盖未来新账户。
- **逐项事实核查**：
  - A ❌：SCP 只提供预防控制，缺少检测控制，也无自动新账户交付。
  - B ✅：Control Tower landing zone + OUs + controls + trusted access，既有账号注册到对应 OU，新账号用 Account Factory 开通。
  - C ❌：StackSets 部署 AWS Config rules 只是检测控制，缺预防控制（你选的）。
  - D ❌：Organizations 级 Config rules / conformance packs 是检测型，无预防控制。
- **违背基本事实点**：C 用 StackSets 部署 Config 规则不提供预防性控制；A、D 同样只覆盖单一类型控制，不满足“预防 + 检测”组合。

#### Q223｜正确答案 A｜你的答案 D｜源码仓库与 CodeConnections 集成

> **作答复盘**
> - **错选 D**　复制源码不会保留 Git 提交历史。AWS CLI 的仓库资源标签也不会给测试通过的那个提交添加 Git 标签。
> - **应选 A**　用 native Git clone CodeCommit，测试通过后用 native Git 创建并推送 Git tag。

- **题干要点**：CodeBuild 运行单测，通过后为最近一次 commit 打 tag。
- **逐项事实核查**：
  - A ✅：用 native Git clone CodeCommit，测试通过后用 native Git 创建并推送 Git tag。
  - B ❌：native Git clone 没错，但“AWS CLI 创建 repository tag”不能创建 Git tag；
  - C ❌：AWS CLI 不能复制/克隆 CodeCommit 代码，也无可创建 Git tag 的命令。
  - D ❌：同 C，用 AWS CLI 复制代码并用 CLI 创建 tag 的方式不成立（你选的）。
- **违背基本事实点**：CodeCommit 的 tag-resource 只是资源标签而非 Git tag，不存在通过 AWS CLI 创建 Git tag 的 API；AWS CLI 也不能直接复制仓库代码，需 git clone。

#### Q224｜正确答案 A｜你的答案 B｜ECS 与 EKS 故障排查

> **作答复盘**
> - **错选 B**　EMF 用于输出自定义指标。ContainerInstanceCount 只反映容器实例数，不记录停止任务日志。
> - **应选 A**　EventBridge rule 捕获 ECS task state change 事件写入 CloudWatch Logs，用 Logs Insights 分析。

- **题干要点**：需记录并审查所有 stopped task 的错误。
- **逐项事实核查**：
  - A ✅：EventBridge rule 捕获 ECS task state change 事件写入 CloudWatch Logs，用 Logs Insights 分析。
  - B ❌：EMF 用于输出自定义指标；ContainerInstanceCount 只反映容器实例数，不记录停止任务日志（你选的）。
  - C ❌：EC2 日志 + Contributor Insights 规则不捕获 ECS task stop reason。
  - D ❌：ASG lifecycle hook 针对实例终止而非任务停止；SystemEventLog 也不是 ECS 停止任务的标准日志。
- **违背基本事实点**：B 的 ContainerInstanceCount 指标不能记录 stopped task；D 中 EC2_INSTANCE_TERMINATING lifecycle hook 与 ECS 任务停止无关，“SystemEventLog”并非 ECS 停止任务日志文件。

#### Q226｜正确答案 C｜你的答案 B｜CodeDeploy 与 Auto Scaling 组集成

> **作答复盘**
> - **错选 B**　最少健康主机比例约束部署期间的可用主机数，不能指定新环境接收流量的比例。BeforeBlockTraffic 发生在旧环境撤流前，也不等于新环境收流前的验证。
> - **应选 C**　蓝绿部署 + HalfAtAtime 部署配置（至少一半成功即成功）+ Automatically copy ASG + BeforeAllowTraffic 钩子删临时文件 + 终止原实例。

- **题干要点**：需蓝绿式新实例群、逐半切换流量（≥50% 成功即通过）、切换前删临时文件、成功后删旧实例。
- **逐项事实核查**：
  - A ❌：in-place 部署不会启动新实例群，OneAtATime 也不是蓝绿；AllowTraffic 钩子时机不对。
  - B ❌：自定义部署配置用“minimum healthy hosts 50%”是 in-place 语义，不适用于蓝绿流量切换；BeforeBlockTraffic 钩子在从原实例撤流量前触发，不是向新实例路由前（你选的）。
  - C ✅：蓝绿部署 + HalfAtAtime 部署配置（至少一半成功即成功）+ Automatically copy ASG + BeforeAllowTraffic 钩子删临时文件 + 终止原实例。
  - D ❌：in-place + AllAtOnce 不满足蓝绿与半量切换，BlockTraffic 钩子时机也不对。
- **违背基本事实点**：B 的 BeforeBlockTraffic 钩子执行时机错误（应为 BeforeAllowTraffic）；minimum healthy hosts 是 in-place 部署配置参数，不用于蓝绿。

#### Q229｜正确答案 D｜你的答案 A｜IAM 最小权限与角色设计

> **作答复盘　·　注意题库前提**
> - **错选 A**　在管理账户创建 IAM 用户扩大了身份管理范围。把跨账户角色限制为常用服务，仍然无法精确限定开发者只能管理指定服务的服务关联角色。
> - **应选 D**　题库用权限边界限制开发角色的最大权限。边界本身必须把操作、服务名和角色范围限制到所需的服务关联角色，单纯允许创建任意策略和角色仍然过宽。
>
> AWS 文档　[服务关联角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create-service-linked-role.html)

- **题干要点**：共享开发账户中的开发者只能创建和配置 service-linked IAM roles。
- **逐项事实核查**：
  - A ❌：在管理账户创建 IAM 用户不符合最佳实践，跨账户角色“限定到 common services”也不是仅 SLR 能力（你选的）。
  - B ❌：PowerUserAccess 明确不允许 IAM 操作，无法创建 SLR。
  - C ❌：SCP Deny iam:* 会连 CreateServiceLinkedRole 一起拒绝。
  - D ✅：创建带必要 IAM 权限的角色并加 permissions boundary，开发者只能 assume 该角色。
- **违背基本事实点**：B 与 PowerUserAccess 实际权限相反（其不授予 IAM 操作）；C 的 Deny iam:* 会阻断 SLR 创建；A 的管理账户 IAM 用户不是推荐做法。

#### Q241｜正确答案 A、D｜你的答案 B、E｜Macie 敏感数据发现

> **作答复盘**
> - **错选 B**　S3 replication 直接复制原对象，无法在复制过程中脱敏，PII 会未匿名化就进入开发环境。Macie 也只发现不自动脱敏。
> - **错选 E**　依赖 EC2 cron 去启动未创建的 S3 Batch Operations 作业，且该路径没有脱敏流程。
> - **漏选 A**　生产桶启用 Macie，Step Functions 调 discovery job 脱敏后再复制到开发桶。对生产 key 解密、开发 key 加密。
> - **漏选 D**　用 CloudFormation 在开发账户建环境，EventBridge 定时规则每周启动 Step Functions。

- **题干要点**：跨账户每周从生产 S3 同步到开发，PII 必须先匿名化再移动，两环境不同 KMS key（选两）。
- **逐项事实核查**：
  - A ✅：生产桶启用 Macie，Step Functions 调 discovery job 脱敏后再复制到开发桶；对生产 key 解密、开发 key 加密。
  - B ❌：S3 replication 直接复制原对象，无法在复制过程中脱敏，PII 会未匿名化就进入开发环境；Macie 也只发现不自动脱敏（你选的）。
  - C ❌：S3 Object Lambda 只影响 GET 请求返回内容，不修改落盘数据；Batch Operations 复制后开发桶仍含 PII。
  - D ✅：用 CloudFormation 在开发账户建环境，EventBridge 定时规则每周启动 Step Functions。
  - E ❌：依赖 EC2 cron 去启动未创建的 S3 Batch Operations 作业，且该路径没有脱敏流程（你选的）。
- **违背基本事实点**：B 中“S3 replication 复制过程中由 Macie 脱敏”不成立（replication 不改对象内容）；C 中 Object Lambda 不修改存储数据；E 引用了未定义的 S3 Batch Operations 作业。

#### Q245｜正确答案 B、D｜你的答案 A、D｜跨账户访问与信任策略

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 A**　给每设备建 IAM 用户并附 AmazonElasticFileSystemFullAccess，权限过宽违反最小权限。
> - **漏选 B**　Private CA 发设备证书 → IAM Roles Anywhere trust anchor/role/profile → 角色附 AmazonElasticFileSystemClientReadWriteAccess → aws_signing_helper 取凭证。

- **题干要点**：本地设备经 Direct Connect 访问 EFS 配置，流量私密加密、最小权限、可按单设备吊销（选两）。
- **逐项事实核查**：
  - A ❌：给每设备建 IAM 用户并附 AmazonElasticFileSystemFullAccess，权限过宽违反最小权限（你选的）。
  - B ✅：Private CA 发设备证书 → IAM Roles Anywhere trust anchor/role/profile → 角色附 AmazonElasticFileSystemClientReadWriteAccess → aws_signing_helper 取凭证。
  - C ❌：所有设备共用同一 IAM 用户，无法按单设备吊销。
  - D ✅：用 amazon-efs-utils 挂载，支持传输中 TLS 加密。
  - E ❌：原生 Linux NFS 客户端不提供 EFS 传输中 TLS 加密。
- **违背基本事实点**：E 与 EFS 实际行为相反（TLS 需 amazon-efs-utils）；A 的 AmazonElasticFileSystemFullAccess 违反最小权限，且每设备 IAM 用户+AK 不是推荐的最小权限方案。

#### Q249｜正确答案 A｜你的答案 D｜EventBridge 事件驱动响应

> **作答复盘**
> - **错选 D**　CloudTrail data events 只覆盖 S3 对象级、Lambda 调用等数据事件，不含 RDS 存储自动扩缩。
> - **应选 A**　EventBridge rule 响应 RDS storage autoscaling 事件 → Lambda 发布 CloudWatch 自定义指标 → dashboard 展示。

- **题干要点**：需把 RDS 存储自动扩缩事件可视化到 CloudWatch dashboard。
- **逐项事实核查**：
  - A ✅：EventBridge rule 响应 RDS storage autoscaling 事件 → Lambda 发布 CloudWatch 自定义指标 → dashboard 展示。
  - B ❌：存储自动扩缩是 RDS 事件（EventBridge），不是 CloudTrail management events。
  - C ❌：EventBridge 不能直接更改 CloudWatch alarm 状态，没有这种目标/动作。
  - D ❌：CloudTrail data events 只覆盖 S3 对象级、Lambda 调用等数据事件，不含 RDS 存储自动扩缩（你选的）。
- **违背基本事实点**：C 中“EventBridge 规则变更 CloudWatch alarm 状态”不存在该能力；D 的 CloudTrail data events 范围不包含 RDS 存储自动扩缩事件。

#### Q251｜正确答案 A｜你的答案 B｜Systems Manager Automation 与 State Manager

> **作答复盘**
> - **错选 B**　AWS Config 自定义规则（用 Lambda 判定软件是否安装）+ 自动补救虽可调用 SSM document，但依赖 Config 录制与事后评估，还要开发自定义规则 Lambda，不是“检测所有实例并主动安装”的最直接方案。
> - **应选 A**　State Manager association 指向全部 managed nodes 并引用 SSM document，持续按状态执行，新加入的受管节点也会被覆盖，符合“检测 + 缺失即装”。

- **题干要点**：需在所有 EC2（Amazon Linux）上安装防病毒软件；要能发现全部实例，并在软件缺失时用 SSM document 安装。
- **逐项事实核查**：
  - A ✅：State Manager association 指向全部 managed nodes 并引用 SSM document，持续按状态执行，新加入的受管节点也会被覆盖，符合“检测 + 缺失即装”。
  - B ❌：AWS Config 自定义规则（用 Lambda 判定软件是否安装）+ 自动补救虽可调用 SSM document，但依赖 Config 录制与事后评估，还要开发自定义规则 Lambda，不是“检测所有实例并主动安装”的最直接方案。
  - C ❌：Amazon Inspector 的 EC2 扫描是漏洞/软件清单扫描，产出 finding，没有“把 finding 关联 SSM document 执行安装”的能力。
  - D ❌：EventBridge 靠 CloudTrail 捕 RunInstances 只在创建时触发，SSM Inventory 只收集清单，不能把 Inventory “关联 document 自动安装”，链路拼不起来。
- **违背基本事实点**：C 中“把 Inspector findings 关联到 Systems Manager document”不是 Inspector 的用法；D 中“把 Systems Manager Inventory 与 document 关联自动安装”不存在。Inspector/Inventory 都不是软件安装机制。

#### Q259｜正确答案 A、D、F｜你的答案 A、C、E｜IAM 最小权限与角色设计

> **作答复盘　·　注意题库前提**
> - **已选对 A**　这些选项可以保留。
> - **错选 C**　把 iam:PassRole 限定给 CloudFormation 这部分是合理的，但仅授予部署角色 cloudformation:* 并没有允许它操作栈中的实际资源，也没有在信任策略中禁止开发者直接代入。
> - **错选 E**　让开发者直接 assume 该角色部署，开发者就拥有该角色的写权限，可绕过 CloudFormation 手工改资源。
> - **漏选 D**　题库意图是让部署角色只信任 cloudformation.amazonaws.com。原选项把代入动作写成 iam:AssumeRole，实际信任策略应写 sts:AssumeRole。
> - **漏选 F**　题库强调传递角色时限定目标服务。要注意，iam:PassRole 应授予传递角色的调用方，部署角色还需要操作栈内资源的权限。把这些权限都放到部署角色上并不完整。
>
> AWS 文档　[CloudFormation 服务角色](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html) · [传递角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)

- **题干要点**：只能用 CloudFormation 做变更；新角色 CloudFormationDeployment 只能被 CloudFormation 使用；开发者角色不能保留 AdministratorAccess，也不能直接代入它做手工变更。
- **逐项事实核查**：
  - A ✅：去掉 AdministratorAccess、给开发者 ReadOnlyAccess，部署时把 CloudFormationDeployment 作为 CloudFormation service role 传入。
  - B ❌：让开发者角色能代入该角色，开发者即可用 CLI/控制台直接使用它手工改资源，违背“只有 CloudFormation 能用”。
  - C ❌：没有去掉 AdministratorAccess，开发者仍可手工变更；没有配置允许 cloudformation.amazonaws.com 代入的信任策略；只放开 cloudformation:* 却没有限制谁能代入。
  - D ✅：信任策略把 cloudformation.amazonaws.com 设为可代入主体（信任策略中的动作实际为 sts:AssumeRole）。
  - E ❌：让开发者直接 assume 该角色部署，开发者就拥有该角色的写权限，可绕过 CloudFormation 手工改资源。
  - F ✅：给部署角色加上 cloudformation:* 使其能作为服务角色工作，并添加带 iam:PassedToService=cloudformation.amazonaws.com 条件的 iam:PassRole，保证该角色只能被传给 CloudFormation。
- **违背基本事实点**：E/B 与“只有 CloudFormation 能使用角色”相反；另注意不存在 `iam:AssumeRole` 这个 IAM 动作，信任策略应写 `sts:AssumeRole`（D 的含义即 sts:AssumeRole）。

#### Q264｜正确答案 C、D｜你的答案 A、E｜CodeArtifact 制品仓库

> **作答复盘**
> - **错选 A**　unlisted 只是不再出现在版本列表中，指定版本仍可下载安装，挡不住漏洞版本。
> - **错选 E**　block direct publishing 让安全团队无法发布补丁。allow upstream 又会让漏洞版本继续从上游同步，两个方向都反了。
> - **漏选 C**　archived 的包版本无法下载，可阻止漏洞版本。必要时还能恢复。
> - **漏选 D**　origin control 设 allow direct publishing（安全团队能发布补丁版本），并 block upstream（不再从公共上游拉取同名漏洞版本）。

- **题干要点**：内部用 CodeArtifact + 公共上游；最新版有严重漏洞需禁止下载，同时允许安全团队发布修复版本。
- **逐项事实核查**：
  - A ❌：unlisted 只是不再出现在版本列表中，指定版本仍可下载安装，挡不住漏洞版本。
  - B ❌：deleted 是不可恢复的终态，不适合作为“阻止下载且可再处理”的手段。
  - C ✅：archived 的包版本无法下载，可阻止漏洞版本；必要时还能恢复。
  - D ✅：origin control 设 allow direct publishing（安全团队能发布补丁版本），并 block upstream（不再从公共上游拉取同名漏洞版本）。
  - E ❌：block direct publishing 让安全团队无法发布补丁；allow upstream 又会让漏洞版本继续从上游同步，两个方向都反了。
- **违背基本事实点**：A 把 unlisted 当成“不可下载”，与 CodeArtifact 实际行为相反（unlisted 仍可按版本号下载）；E 的 origin control 配置方向与要求相反。

#### Q267｜正确答案 B、D｜你的答案 C、D｜EC2 Auto Scaling

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 C**　lifecycle hook 用来等 bootstrap/应用就绪，会拉长实例注册可用时间，反而增加扩容延迟，且未用 warm pool。
> - **漏选 B**　关键数据用 On-Demand + stopped 状态的 warm pool + 新 launch template 版本（detailed monitoring），缩短扩容延迟且不中断。

- **题干要点**：关键数据不可中断、需低扩容延迟；非关键数据可中断且受内存驱动；要同时满足两者。
- **逐项事实核查**：
  - A ❌：关键数据用 Spot 可能被回收，与“不可中断”冲突。
  - B ✅：关键数据用 On-Demand + stopped 状态的 warm pool + 新 launch template 版本（detailed monitoring），缩短扩容延迟且不中断。
  - C ❌：lifecycle hook 用来等 bootstrap/应用就绪，会拉长实例注册可用时间，反而增加扩容延迟，且未用 warm pool。
  - D ✅：非关键数据新建第二个 ASG，用 CloudWatch agent 采集自定义内存指标（内存非 EC2 默认指标），用 Spot，并作为 ALB 第二个 target group，应用使用两个 target group。
  - E ❌：EC2 target tracking 没有“predefined memory utilization metric”，内存必须由 CloudWatch agent 自定义发出。
- **违背基本事实点**：E 的“预定义内存利用率指标类型”不存在（EC2 默认不提供内存指标）；A 用 Spot 承载不可中断负载违背要求。

#### Q268｜正确答案 A、C、E｜你的答案 A、C、F｜容器可观测性与托管 Prometheus

> **作答复盘**
> - **已选对 A、C**　这些选项可以保留。
> - **错选 F**　node_memory_utilization 是节点级指标，按 ClusterName 维度只是节点/集群汇总，无法定位到具体应用的内存问题。
> - **漏选 E**　Service 维度的 pod_memory_utilization 是应用（Pod/Service）级内存利用率，可分析应用内存随时间的变化。

- **题干要点**：EKS（EC2 节点）应用按 CPU 自动扩缩，高负载内存报错且扩不够，需长期收集分析“应用级”内存指标。
- **逐项事实核查**：
  - A ✅：EC2 节点上 CloudWatch agent 通过实例配置文件取权限，应附加 CloudWatchAgentServerPolicy。
  - B ❌：本题节点是 EC2，agent 作为 DaemonSet 运行在节点，用节点实例配置文件权限，不是 service account role（IRSA 面向 Pod 级身份）。
  - C ✅：在现有 EC2 节点部署 unified CloudWatch agent，并把 agent 纳入新节点 AMI。
  - D ❌：ADOT collector 作为 DaemonSet 收集日志/trace，且题中写的是 performance logs，与“收集分析应用内存指标”不对应。
  - E ✅：Service 维度的 pod_memory_utilization 是应用（Pod/Service）级内存利用率，可分析应用内存随时间的变化。
  - F ❌：node_memory_utilization 是节点级指标，按 ClusterName 维度只是节点/集群汇总，无法定位到具体应用的内存问题。
- **违背基本事实点**：F 用节点级指标回答应用级需求（指标存在但粒度不对）；D 把 ADOT 说成收集 performance logs，且不能产出题目要的 CloudWatch 内存指标。

#### Q269｜正确答案 B｜你的答案 C｜安全事件响应

> **作答复盘**
> - **错选 C**　Container Insights 只有指标/日志，不能做登录尝试、API 调用、网络流量的安全摘要与调查。同样依赖自建 Athena/QuickSight，开销大。
> - **应选 B**　GuardDuty EKS Audit Log Monitoring 检测威胁 + Detective 行为图（含 EKS audit logs 可选数据源）摘要呈现登录尝试、API 调用、网络流量并支持快速调查。

- **题干要点**：EKS 大规模平台出现未授权登录/中断；需要覆盖登录尝试、API 调用、网络流量的整体摘要视图，快速调查 EKS 相关恶意行为，并减少日志管理开销。
- **逐项事实核查**：
  - A ❌：自建 S3+Athena+QuickSight 仪表板只覆盖 EKS audit log 与 CloudTrail，没有网络流量分析，也不是“资源行为与交互的摘要视图”，日志管理开销高。
  - B ✅：GuardDuty EKS Audit Log Monitoring 检测威胁 + Detective 行为图（含 EKS audit logs 可选数据源）摘要呈现登录尝试、API 调用、网络流量并支持快速调查。
  - C ❌：Container Insights 只有指标/日志，不能做登录尝试、API 调用、网络流量的安全摘要与调查；同样依赖自建 Athena/QuickSight，开销大。
  - D ❌：GuardDuty + Container Insights + VPC Flow Logs + CloudTrail 只是堆原始数据源，缺少 Detective 的统一摘要/行为图，仍需自行管理日志与分析。
- **违背基本事实点**：无（各错误项都是真实服务，问题在于缺少 Detective 式摘要视图/网络流量分析或开销过大）。

#### Q278｜正确答案 D｜你的答案 B｜IAM Identity Center 与身份联合

> **作答复盘　·　注意题库前提**
> - **错选 B**　即使把通配符换成确切账户 ID，SCP 的作用范围也不会改变。管理账户中的主体不受 SCP 限制，所以仍能访问 Identity Center。
> - **题库选项 D**　题库意图是改在权限集内拒绝访问。注意 aws:SourceAccount 主要用于 AWS 服务主体代为调用的请求，普通角色会话不能依赖该键。实操可给管理账户单独分配受限权限集。
>
> AWS 文档　[全局条件键](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourceaccount)

- **题干要点**：根上的 SCP 用 aws:PrincipalARN 匹配 AWSReservedSSO_DevOps_* 拒绝 sso:*、sso-directory:*，但管理账户中的 DevOps 组仍能访问 Identity Center；要真正阻止其访问管理账户的 Identity Center。
- **逐项事实核查**：
  - A ❌：管理账户始终在根、不能移入 OU，SCP 也不作用于管理账户，此方案不可行。
  - B ❌：根因是 SCP 根本不作用于管理账户，改 ARN 条件（通配符本来就能匹配）无济于事。
  - C ❌：新权限集的显式 Deny 没有限定账号范围，会作用到所有被分配该权限集的账户，成员账户也被一并禁掉，不满足“只限管理账户”。
  - D ✅：在 DevOps 权限集的内联策略中 Allow 全部 + 显式 Deny sso:*、sso-directory:*，并用 StringEquals aws:SourceAccount（真实存在的全局条件键）限定为组织管理账户 ID；权限集在各账户生效而拒绝只针对管理账户，并删除无效的 SCP。
- **违背基本事实点**：A 的“把管理账户移入新 OU”与 Organizations 行为相反（管理账户不能放入 OU，且 SCP 从不限制管理账户）；B 误以为 SCP 能约束管理账户。

#### Q286｜正确答案 A｜你的答案 C｜CodeBuild 构建与测试自动化

> **作答复盘**
> - **错选 C**　指定运行时拉取最新镜像只影响运行哪个版本。慢的是每次构建都重新生成依赖层，这项设置不会让下一次构建复用已有镜像层。
> - **应选 A**　镜像存 ECR，在 CodeBuild 启用 local Docker layer cache，复用中间层，减少重复构建、提速降本。

- **题干要点**：CodeBuild 频繁构建大型 Docker 镜像并跨多次构建复用，要提升构建性能并降低费用。
- **逐项事实核查**：
  - A ✅：镜像存 ECR，在 CodeBuild 启用 local Docker layer cache，复用中间层，减少重复构建、提速降本。
  - B ❌：CodeBuild 的 S3 缓存不能做 Docker layer 缓存（Docker 层缓存只支持 local 模式），S3 生命周期与层复用无关。
  - C ❌：让运行时始终使用最新镜像版本只是每次拉最新镜像，不做任何层缓存复用，不能提升构建性能。
  - D ❌：自建含缓存镜像的 AMI 并在构建里启动 EC2，不是 CodeBuild 的常规用法，运维开销大。
- **违背基本事实点**：B 的“用 S3 跨构建主机缓存 Docker 层”不存在（CodeBuild 的 Docker layer cache 仅支持 local）；C 的“始终用最新镜像版本”不缓存层，无法提速。

#### Q296｜正确答案 A、D、F｜你的答案 B、C、F｜IAM Identity Center 与身份联合

> **作答复盘　·　注意题库前提**
> - **已选对 F**　这些选项可以保留。
> - **题库未计分 B**　这项与题库给分不同，但路径有依据。组织实例在管理账户启用，再把日常管理委派给成员账户，并不会因此授予团队登录管理账户的权限。
> - **错选 C**　把管理账户放进新 OU 并挂 SCP 不能生效。管理账户留在组织根下，且管理账户内主体也不受 SCP 限制。
> - **题库选项 A**　题库想让团队只使用新账户。但在成员账户单独启用的账户实例不能管理组织内各账户的访问权限。这里要区分组织实例的位置和日常管理的账户。
> - **漏选 D**　将面向成员账户管理的 AWSSSOMemberAccountAdministrator 放入权限集后分配给团队组，按职责限制管理范围。
>
> AWS 文档　[组织实例](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) · [委派管理](https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html)

- **题干要点**：IAM 团队只需管理 IAM Identity Center 的最小权限，不能获得访问 Organizations 管理账户的不必要权限，但能为新旧成员账户配置 permission set 和分配。
- **逐项事实核查**：
  - A ✅：新建专用 AWS 账户并在该账户启用 IAM Identity Center，在管理账户把它注册为 Identity Center 的 delegated administrator。
  - B ❌：把 Identity Center 启用/留在管理账户，团队会触及管理账户，违背隔离要求。
  - C ❌：把管理账户放进新 OU 并挂 SCP——管理账户不能移动到 OU，SCP 也不作用于管理账户，无法生效。
  - D ✅：在 Identity Center 目录中为 IAM 团队创建用户和组，并给该组授予 AWSSSOMemberAccountAdministrator（面向成员账户管理 Identity Center 的 AWS 托管策略）。
  - E ❌：把 permission set 分配给管理账户，等于让 IAM 团队获得管理账户访问，违背要求。
  - F ✅：把 permission set 分配给新建的 AWS 账户并允许团队组使用，权限范围限定在新账户。
- **违背基本事实点**：C 的“将管理账户移入 OU 并靠 SCP 拒绝”与 Organizations 实际行为相反（管理账户不能移入 OU，SCP 不限制管理账户）。

#### Q297｜正确答案 C｜你的答案 D｜数据库故障转移与切换演练

> **作答复盘**
> - **错选 D**　Aurora global database 的跨区域复制是异步的，不存在“改为同步复制”的配置项。
> - **应选 C**　移除一个 secondary 集群，减少需要跟进的副本与复制延迟，从而降低主集群写入被阻塞频率。

- **题干要点**：Aurora PostgreSQL global database 有两个 secondary Region，参数组设 60 秒 RPO，主集群写入偶尔被阻塞，要减少阻塞频率。
- **逐项事实核查**：
  - A ❌：再加一个 secondary 集群会增加复制链路/延迟，写入阻塞更频繁。
  - B ❌：write forwarding 是把 secondary 上的写请求转发给主集群，不减少主集群因 RPO 被阻塞。
  - C ✅：移除一个 secondary 集群，减少需要跟进的副本与复制延迟，从而降低主集群写入被阻塞频率。
  - D ❌：Aurora global database 的跨区域复制是异步的，不存在“改为同步复制”的配置项。
- **违背基本事实点**：D 的“为 global database 配置 synchronous replication”不存在——Aurora 全球数据库跨 Region 复制本质为异步，没有同步复制开关，RPO 由参数控制。

#### Q299｜正确答案 A｜你的答案 B｜流水线自动化测试分层

> **作答复盘　·　注意题库前提**
> - **题库未计分 B**　旧题把 Inspector 限定在工作负载扫描，因而没有给 B 分。现在 Inspector Code Security 支持源码扫描，不能只凭服务名排除 B。还要确认项目实际扫描了本次源制品并在发现漏洞时失败。
> - **题库选项 A**　题库采用当时的 CodeGuru Security，在部署前由 CodeBuild 扫描源码，发现漏洞就让构建失败。该服务已终止支持，复习重点是部署前要有能阻断发布的检查。
>
> AWS 文档　[Inspector 代码扫描](https://docs.aws.amazon.com/inspector/latest/user/code-security-assessments.html) · [CodeGuru Security 停用说明](https://docs.aws.amazon.com/inspector/latest/user/slr-permissions.html)

- **题干要点**：Python 代码在 CodeCommit，CodePipeline 部署到生产前必须做漏洞扫描，发现漏洞则停止部署。
- **逐项事实核查**：
  - A ✅：CodeBuild 项目用 Amazon CodeGuru Security 扫描源码，发现漏洞则报错；给项目配 IAM 角色；在部署阶段前加 CodeBuild action 的 stage，使用 CodeCommit 源 artifact。
  - B ❌：Amazon Inspector 扫描的是 EC2/Lambda/ECR 镜像等运行工件漏洞，不扫描 CodeCommit 中的源代码。
  - C ❌：DevOps Guru 是运维异常检测，不扫代码漏洞，而且不是 CodePipeline 的 action provider。
  - D ❌：CodeGuru Security 不是 CodePipeline 的 action provider，不能在 pipeline 直接选为 action provider，须通过 CodeBuild 调用。
- **违背基本事实点**：B 用 Inspector 扫源码（服务用途不符）；C/D 中“把 DevOps Guru / CodeGuru Security 作为 CodePipeline action provider”不存在。

#### Q301｜正确答案 A｜你的答案 B｜Run Command 与 Session Manager

> **作答复盘**
> - **错选 B**　Agent 已安装，问题不是缺 Agent。AWS Config + 自动补救是事后发现再处理，还要先配置 Config，开销更高。
> - **应选 A**　创建角色附加 AmazonSSMManagedEC2InstanceDefaultPolicy，并把 SSM 服务设置 default-ec2-instance-management-role 指向该角色，新实例创建时自动挂上该实例配置文件，零人工干预。

- **题干要点**：Amazon Linux EC2 已装 SSM Agent，同账户同 Region，要求新实例创建后自动由 Systems Manager 管理，运维效率最高。
- **逐项事实核查**：
  - A ✅：创建角色附加 AmazonSSMManagedEC2InstanceDefaultPolicy，并把 SSM 服务设置 default-ec2-instance-management-role 指向该角色，新实例创建时自动挂上该实例配置文件，零人工干预。
  - B ❌：Agent 已安装，问题不是缺 Agent；AWS Config + 自动补救是事后发现再处理，还要先配置 Config，开销更高。
  - C ❌：Patch Manager 的 patch baseline 用于打 OS 补丁，不能安装 SSM Agent；未受管实例也不会进入 patch group。
  - D ❌：依赖 AWS Config 规则检测 + 自动补救事后附角色，环节多、开销大于 A，不是最简方案。
- **违背基本事实点**：C 把 patch baseline 当作能安装 SSM Agent（Patch Manager 只装补丁）；B 针对的是“Agent 缺失”，与题干 Agent 已装不符。

#### Q303｜正确答案 D、E｜你的答案 A、C｜Organizations 与 Control Tower 账户工厂

> **作答复盘　·　注意题库前提**
> - **错选 A**　CreateManagedAccount 是账户处理结果事件。向事件总线发送相似的消息只会通知订阅者，并不会调用 Control Tower 注册账户。
> - **错选 C**　AWSControlTowerExecution 让 Control Tower 有权进入账户。若先由 Organizations 创建账户，它可能是注册前提，但单独建角色不会发起注册。
> - **漏选 D**　Account Factory 通过 Service Catalog 的 ProvisionProduct 接受账户信息并发起预置。把该调用放进工作流，才能由 Control Tower 处理账户。
> - **题库选项 E**　题库想表达开启组织可信访问。EnableAWSServiceAccess 只接收服务主体参数，不接收新账户详情，不能按 E 的写法逐个注册账户。
>
> AWS 文档　[可信访问参数](https://docs.aws.amazon.com/organizations/latest/APIReference/API_EnableAWSServiceAccess.html) · [注册现有账户](https://docs.aws.amazon.com/controltower/latest/userguide/quick-account-provisioning.html)

- **题干要点**：Control Tower 已启用并注册所有账户；Step Functions 工作流负责创建新账户，需让其同时自动把新账户纳入 Control Tower。
- **逐项事实核查**：
  - A ❌：在 EventBridge 里“创建事件”（aws.controltower 源、CreateManagedAccount detail-type）不能创建/注册账户——EventBridge 事件由服务/API 产生，并没有“创建事件”的 API。
  - B ❌：SetupLandingZone 是 landing zone 设置事件，与账户注册无关，同样不能靠“发事件”完成注册。
  - C ❌：新账户的 AWSControlTowerExecution 角色是 Control Tower 注册该账户时自动创建的，手动创建它并不能把账户纳入 Control Tower。
  - D ✅：调用 Service Catalog 的 ProvisionProduct（Account Factory 产品）传入新账户信息，通过 Account Factory 注册/纳入 Control Tower。
  - E ✅：调用 Organizations 的 EnableAWSServiceAccess 启用 controltower.amazonaws.com 服务访问，使 Control Tower 能在组织内管理该新账户（该 API 实际只接受 service principal，不带账户明细）。
- **违背基本事实点**：A/B 的“Create an EventBridge event”不存在——EventBridge 不能用来创建托管账户；C 手动创建 AWSControlTowerExecution 角色不等于注册账户。

#### Q310｜正确答案 C、E｜你的答案 D、E｜CodePipeline 流水线编排

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 D**　用 S3 CRR 把对象异步复制到 us-east-1，CRR 有延迟且不是 CodePipeline 的 artifact store，pipeline 不会把它当作该区域工件存储。
> - **漏选 C**　在 us-east-1 新建 S3 桶，并在桶策略中允许 CodePipeline 读写（作为该区域 artifact store 的前提）。

- **题干要点**：eu-west-1 的 CodePipeline 用 S3 工件通过 CloudFormation 部署 Lambda，要增加部署到 us-east-1；已额外生成一份 us-east-1 的 artifact。
- **逐项事实核查**：
  - A ❌：只改模板用参数传 .zip 位置，artifact 仍在 eu-west-1 的 S3 桶；us-east-1 的 Lambda/CloudFormation 不能使用其他区域的 S3 对象，也没建 us-east-1 的 artifact store。
  - B ❌：新 action 引用该 artifact，但 pipeline 工件仍存于 eu-west-1 桶，us-east-1 的 CloudFormation deploy 读不到，缺少 us-east-1 的 artifact store。
  - C ✅：在 us-east-1 新建 S3 桶，并在桶策略中允许 CodePipeline 读写（作为该区域 artifact store 的前提）。
  - D ❌：用 S3 CRR 把对象异步复制到 us-east-1——CRR 有延迟且不是 CodePipeline 的 artifact store，pipeline 不会把它当作该区域工件存储。
  - E ✅：把 us-east-1 的 S3 桶加入 pipeline 的 artifact store，新增 us-east-1 的 CloudFormation deploy action，并使用 us-east-1 artifact 中的模板。
- **违背基本事实点**：D 误把 S3 CRR 当成 CodePipeline 跨区域工件机制（CodePipeline 需要目标区域的 artifact store 桶，CRR 不是）；A 默认“跨区域 S3 地址可直接部署”不成立。

#### Q313｜正确答案 B、D、E｜你的答案 A、D、E｜EventBridge 事件驱动响应

> **作答复盘**
> - **已选对 D、E**　这些选项可以保留。
> - **错选 A**　EventBridge schema discovery 是发现/管理事件 schema（生成代码绑定），不能用来判断规则 pattern 是否匹配。
> - **漏选 B**　用 CloudWatch 监控 EventBridge（FailedInvocations、TriggeredRules）与 Step Functions（ExecutionsStarted/Failed）指标并对异常告警。

- **题干要点**：EventBridge 匹配事件后调用 Step Functions，部分事件未触发且 CloudTrail 无直接报错，要找出未触发调用的根因。
- **逐项事实核查**：
  - A ❌：EventBridge schema discovery 是发现/管理事件 schema（生成代码绑定），不能用来判断规则 pattern 是否匹配。
  - B ✅：用 CloudWatch 监控 EventBridge（FailedInvocations、TriggeredRules）与 Step Functions（ExecutionsStarted/Failed）指标并对异常告警。
  - C ❌：加一个 Lambda 记录经过的事件只是多一个目标，看不到“没到达”的事件，无法定位根因，还增加开销。
  - D ✅：查看 Step Functions execution history，找失败/超时模式以关联缺失的调用。
  - E ✅：查看 EventBridge FailedInvocations 指标，核对规则所配 IAM 角色是否有调用 Step Functions 的权限。
  - F ❌：方向搞反——能否被调用取决于 EventBridge 规则目标的 IAM 角色（或状态机 resource-based policy），不是“工作流自身有没有权限被调用”。
- **违背基本事实点**：F 把调用权限归到被调用的状态机自身（实际是 EventBridge 规则目标角色的权限，E 已覆盖）；A 把 schema discovery 当作 pattern 匹配调试工具，不符合其用途。

#### Q318｜正确答案 C、D、E｜你的答案 C、D、F｜CloudWatch Logs 与 Logs Insights

> **作答复盘**
> - **已选对 C、D**　这些选项可以保留。
> - **错选 F**　订阅筛选器负责转发日志，不能直接把 EventBridge 设为订阅目标。即便先转发，也缺少统计匹配事件次数的指标。
> - **漏选 E**　日志组上的 metric filter 按 3389 等模式匹配并生成指标，得到每天 RDP 会话计数。

- **题干要点**：VPC 内 EC2 由员工用 RDP 访问，要统计每天发起的 RDP 会话数。
- **逐项事实核查**：
  - A ❌：EC2 Instance State-change Notification 只反映实例开机/关机等状态变化，与 RDP 会话无关。
  - B ❌：实例状态事件不是 RDP 会话，把日志组作为该规则目标对统计没有意义。
  - C ✅：VPC Flow Logs 记录网络流量，可识别 RDP（TCP 3389）连接。
  - D ✅：以 CloudWatch Logs 日志组作为 flow log 的目的地存储流量日志。
  - E ✅：日志组上的 metric filter 按 3389 等模式匹配并生成指标，得到每天 RDP 会话计数。
  - F ❌：log group subscription filter 没有 EventBridge 这个目标（合法目标为 Lambda、Kinesis Data Streams、Firehose、OpenSearch 等），且它用于实时转发日志而非计数。
- **违背基本事实点**：F 的“subscription filter 以 EventBridge 为目标”不存在；统计次数应使用 metric filter（E）。

#### Q334｜正确答案 C、D、E｜你的答案 B、D、F｜Organizations 与 Control Tower 账户工厂

> **作答复盘　·　注意题库前提**
> - **已选对 D**　这些选项可以保留。
> - **错选 B**　Lambda 放在 Config delegated administrator 账户且只改该 delegated administrator 账户本身的 recorder，覆盖不到其他账户。
> - **错选 F**　选项监听账户或着陆区事件，却让操作员重新注册 OU。触发条件和批量处理动作没有对齐，不能假设每次 OU 重新注册都会产生这些账户事件。
> - **漏选 C**　题库用 OU 的注册事件批量触发定制。实际还要覆盖单个账户加入的生命周期事件，不能假设每个新账户都会触发整个 OU 的重新注册。
> - **漏选 E**　在 Control Tower 管理账户建一个 Lambda 可代入的角色，并授权它代入组织内任意账户的 AWSControlTowerExecution 角色。
>
> AWS 文档　[账户与 OU 生命周期](https://docs.aws.amazon.com/controltower/latest/userguide/lifecycle-events.html)

- **题干要点**：Control Tower 已注册全部 OU 和账户，要自定义每个账户中 Control Tower 托管的 AWS Config configuration recorder，且未来新注册账户也自动生效。
- **逐项事实核查**：
  - A ❌：新账户里的 Lambda 没有跨账户代入机制，触达不到每个账户的 Config recorder，也没有事件触发。
  - B ❌：Lambda 放在 Config delegated administrator 账户且只改该 delegated administrator 账户本身的 recorder，覆盖不到其他账户。
  - C ✅：在 Control Tower 管理账户配 EventBridge 规则，在 OU 被 register/reregister 时调用 Lambda，并重新注册根 OU，使现有与后续账户都被处理。
  - D ✅：让每个账户的 AWSControlTowerExecution 角色可被 Lambda 代入，Lambda 代入后修改该账户的 Config recorder。
  - E ✅：在 Control Tower 管理账户建一个 Lambda 可代入的角色，并授权它代入组织内任意账户的 AWSControlTowerExecution 角色。
  - F ❌：触发条件写成“账户更新/注册或 landing zone 更新”并重新注册每个 OU，不是正确的生命周期事件与做法（应按 OU 注册/重新注册触发并重新注册根 OU）。
- **违背基本事实点**：无（均为真实服务/机制，差异在触发事件与跨账户代入方案是否正确）。

#### Q336｜正确答案 A｜你的答案 C｜CloudFormation StackSets

> **作答复盘**
> - **错选 C**　self-managed 权限的 StackSet 不支持以 OU 为部署目标（只能按账户 ID），且需在各账户手工创建 IAM 执行角色，开销大。
> - **应选 A**　service-managed permissions 的 StackSet，目标设为根 OU（含管理账户），CloudFormation 自动在组织内各账户创建所需角色并部署，无需手工建角色。

- **题干要点**：Organizations 共 10 个账户，已启用所有功能与 CloudFormation trusted access；要把 IAM 角色部署到管理账户和所有成员账户，运维开销最小。
- **逐项事实核查**：
  - A ✅：service-managed permissions 的 StackSet，目标设为根 OU（含管理账户），CloudFormation 自动在组织内各账户创建所需角色并部署，无需手工建角色。
  - B ❌：与 A 相同但多建一个单独 stack 部署到管理账户；根 OU 已覆盖管理账户，多此一举、开销更大。
  - C ❌：self-managed 权限的 StackSet 不支持以 OU 为部署目标（只能按账户 ID），且需在各账户手工创建 IAM 执行角色，开销大。
  - D ❌：self-managed 同样不能以 OU 为目标，还要额外在管理账户单独部署 stack，开销最大。
- **违背基本事实点**：C/D 的“self-managed permissions + 以 root OU 为部署目标”不成立——OU 目标仅支持 service-managed 权限。

#### Q337｜正确答案 A、D｜你的答案 D｜Lambda 与 Step Functions 修复编排

> **作答复盘　·　注意题库前提**
> - **已选对 D**　本题没有错选，只漏选了一项。
> - **漏选 A**　你选的 D 已解决由谁启动工作流。还缺少流程内部的并发步骤，在 Parallel 状态中把同一个新对象交给多个分支同时处理。A 的两种工作流表述并列，关键是 Parallel，无须同时建两套。
>
> AWS 文档　[Parallel 状态](https://docs.aws.amazon.com/step-functions/latest/dg/state-parallel.html)

- **题干要点**：S3 写入大量对象，每次写入需同时执行多个处理任务，用 Step Functions 编排，运维开销最小。
- **逐项事实核查**：
  - A ✅：使用含 Parallel 状态的 Standard 工作流或 Asynchronous Express 工作流，多个处理任务并发执行。
  - B ❌：Synchronous Express 工作流只能由 StartSyncExecution 同步调用，不能被事件触发；Map 状态是对集合逐项迭代，不是并行分支。
  - C ❌：EventBridge → Lambda → 启动工作流，多引入一个 Lambda，运维开销高于 D。
  - D ✅：EventBridge 规则匹配 S3 新对象事件后直接启动 Step Functions 工作流，无需 Lambda，开销最小。
- **违背基本事实点**：B 的 Synchronous Express 工作流不能被 S3/EventBridge 事件异步触发；Map 状态不适用于“同时执行多个不同任务”（应用 Parallel）。

#### Q344｜正确答案 A｜你的答案 C｜Systems Manager Automation 与 State Manager

> **作答复盘**
> - **错选 C**　用 Lambda 执行删除脚本，Lambda 不能直接在 EC2 上运行已有脚本，需改走 SSM 并处理权限/VPC 等，属额外开发，工作量最大。
> - **应选 A**　State Manager 定时触发 Automation 文档，用 Run Command 顺序执行两个脚本。EventBridge 规则捕获失败并通过 SNS 发邮件。

- **题干要点**：EC2 上的数据库应用；每天定时删 EC2 文件，再删超过 60 天的数据库记录（顺序固定）；删除脚本已有，失败要邮件通知；开发工作量最小。
- **逐项事实核查**：
  - A ✅：State Manager 定时触发 Automation 文档，用 Run Command 顺序执行两个脚本；EventBridge 规则捕获失败并通过 SNS 发邮件。
  - B ❌：在 Automation 文档内加条件判断错误并用 SES 发邮件——SES 需验证发件身份且配置更多，比 EventBridge+SNS 开发量大。
  - C ❌：用 Lambda 执行删除脚本——Lambda 不能直接在 EC2 上运行已有脚本，需改走 SSM 并处理权限/VPC 等，属额外开发，工作量最大。
  - D ❌：同 C（Lambda）再叠加 SES，开发工作量更大。
- **违背基本事实点**：无（均为真实服务；错误项的问题是开发量更大/需额外封装，而非不存在）。

#### Q351｜正确答案 C、E｜你的答案 A、C｜IAM 最小权限与角色设计

> **作答复盘**
> - **已选对 C**　这些选项可以保留。
> - **错选 A**　在组织根无条件拒绝创建和修改用户，会让受 SCP 约束的开发人员角色也无法按要求创建用户。给开发者再授权也不能覆盖显式拒绝。
> - **漏选 E**　创建 DeveloperBoundary 策略，允许开发者创建用户并挂策略，但仅当把 PermissionBoundaries 设为该新用户的 permissions boundary 时才允许，并附加到 CreateAndManageUsers 角色。

- **题干要点**：根上的 SCP 允许创建 IAM 用户；DevOps 团队可创建任意权限的 IAM 用户并要能阻止他人创建；开发者能创建 IAM 用户但不得授予过度权限，他们有 CreateAndManageUsers 角色。
- **逐项事实核查**：
  - A ❌：在根挂拒绝创建/修改 IAM 用户的 SCP 会把所有人（含 DevOps）一起禁掉；且“把角色附加给开发者”概念错误，IAM Role 是被 assume 的。
  - B ❌：SCP 只能限制权限上限，不能授予权限，也无法配置“必须给新用户加 PermissionsBoundary”之类的强制要求。
  - C ✅：在每个账户创建 IAM 权限策略 PermissionBoundaries，定义开发者最多能给新用户的权限上限。
  - D ❌：让 PermissionsBoundaries 去“允许持有它的人创建用户”方向错误（它应是权限边界而非授权策略）。
  - E ✅：创建 DeveloperBoundary 策略，允许开发者创建用户并挂策略，但仅当把 PermissionBoundaries 设为该新用户的 permissions boundary 时才允许，并附加到 CreateAndManageUsers 角色。
- **违背基本事实点**：B 的“用 SCP 授予权限”与 SCP 实际行为相反（SCP 从不授予权限）；A 的“把 CreateAndManageUsers 角色附加给开发者”概念错误。

#### Q354｜正确答案 A｜你的答案 D｜CloudTrail 与组织跟踪

> **作答复盘**
> - **错选 D**　默认跟踪关注管理事件。对象的读取和写入属于 S3 数据事件，只建跟踪和存储桶而不选中数据事件，审计记录里就找不到这些请求。
> - **应选 A**　CloudTrail trail 开启 S3 data events 记录 GetObject/PutObject 等对象级调用（含因凭证无效被拒的调用），并把日志投递到 CloudWatch Logs。

- **题干要点**：S3 存敏感对象，要捕获对象级 S3 API 调用，且包括使用无效凭证被拒绝的调用。
- **逐项事实核查**：
  - A ✅：CloudTrail trail 开启 S3 data events 记录 GetObject/PutObject 等对象级调用（含因凭证无效被拒的调用），并把日志投递到 CloudWatch Logs。
  - B ❌：S3 服务器访问日志只是存储桶访问日志，不等同于对象级 API 审计事件，也不能像 CloudTrail data events 那样可靠捕获无效凭证被拒的调用。
  - C ❌：GuardDuty S3 protection 是威胁检测并产出 finding，不会记录每次对象级 S3 API 调用。
  - D ❌：只建 trail 加 S3 桶但没有启用 S3 data events——默认 trail 只记录 management events，不会捕获对象级调用。
- **违背基本事实点**：D 误以为默认 trail 就能记录 S3 对象级调用（对象级需显式开启 data events）；B 的 S3 访问日志不是 API 审计日志。

#### Q361｜正确答案 A｜你的答案 D｜CodeArtifact 制品仓库

> **作答复盘**
> - **错选 D**　逐库维护 CodeCommit 仓库需要自己处理 npm 包分发。失败后回退 Git 提交也无法撤回已经被下游拉取的包版本。
> - **应选 A**　CodeArtifact 建仓库并配置上游 npm-store 代理公共 npm，构建改用 CodeArtifact 作为 npm 源。CodePipeline 检查新版本，失败则把包版本状态设为 unlisted。

- **题干要点**：CodeBuild 从公共 NPM 拉库；要改为托管在私有 NPM 仓库，且新版本在使用前能被检查，运维工作量最小。
- **逐项事实核查**：
  - A ✅：CodeArtifact 建仓库并配置上游 npm-store 代理公共 npm，构建改用 CodeArtifact 作为 npm 源；CodePipeline 检查新版本，失败则把包版本状态设为 unlisted。
  - B ❌：S3 缓存只是构建缓存，不是私有包仓库，也不能承载 NPM 版本检查。
  - C ❌：每个库克隆到 CodeCommit 并改 appspec.yaml——appspec.yaml 是 CodeDeploy 的规格文件，CodeBuild 用的是 buildspec.yml；且 CodeCommit 不是 NPM registry。
  - D ❌：同样用 CodeCommit 承载每个库（npm 无法直接以其为源，需逐库克隆维护，运维量大）；失败时 revert commit 也挡不住已拉取的版本，不如 CodeArtifact 方案省事。
- **违背基本事实点**：C 用 appspec.yaml 配置 CodeBuild 构建属概念错误；C/D 把 CodeCommit 当作 NPM 私有仓库源（CodeCommit 非 npm registry，不支持 npm registry 协议）。

#### Q362｜正确答案 A｜你的答案 B｜CloudFront 源组故障转移

> **作答复盘**
> - **错选 B**　CloudFront 是全局服务，无需在灾备区域重建。更关键的是 OpenSearch 的 Multi-AZ with Standby 在同一区域跨可用区工作，不能把备用节点放到另一个区域。
> - **应选 A**　把 DR ALB 加为 CloudFront 源并配 origin failover。AMI 复制到 DR。DR ASG desired 0。DR 区域新建 OpenSearch 集群并配 cross-cluster replication 保持数据同步（pilot light）。

- **题干要点**：CloudFront + ALB + ASG（desired 3）的搜索应用，需跨 Region DR，持续成本最低，RTO/RPO < 30 分钟，DR 区域已建 ALB。
- **逐项事实核查**：
  - A ✅：把 DR ALB 加为 CloudFront 源并配 origin failover；AMI 复制到 DR；DR ASG desired 0；DR 区域新建 OpenSearch 集群并配 cross-cluster replication 保持数据同步（pilot light）。
  - B ❌：CloudFront 是全局服务，不存在“在 DR Region 创建新的 CloudFront distribution”；且 OpenSearch Multi-AZ with Standby 的 standby 节点只能在同一 Region 内不同 AZ，不能放到另一 Region。
  - C ❌：同样有“在 DR Region 创建 CloudFront distribution”和“standby 节点跨 Region”的错误；ASG desired 3 还会持续产生费用。
  - D ❌：ASG desired 3 在主区域之外长期保留 3 台实例，不满足“最小化 DR 持续成本”。
- **违背基本事实点**：B/C 的“在某个 Region 创建 CloudFront distribution”不存在（CloudFront 为全球服务）；“OpenSearch Multi-AZ with Standby 的 standby 放另一个 Region”不存在（standby 在同 Region 不同 AZ，跨 Region 用 cross-cluster replication）。

#### Q365｜正确答案 D｜你的答案 C｜数据库故障转移与切换演练

> **作答复盘**
> - **错选 C**　RDS read replica 只用于读扩展，不提供对主库的自动故障转移。ALB 也不能把 RDS 实例当目标做高可用分发。
> - **应选 D**　把 RDS 改为 Multi-AZ deployment，跨 AZ 同步 standby，主实例不可用时自动 failover。

- **题干要点**：订单应用需有状态数据库，现为单节点 RDS，要将其变为高可用。
- **逐项事实核查**：
  - A ❌：迁到 DynamoDB global tables 要改数据模型/应用，不是让现有 RDS 高可用；DynamoDB 的跨区域复制也不靠 Route 53 health checks 做故障转移。
  - B ❌：EBS Multi-Attach 只支持 io1/io2 且必须在同一 AZ，EBS 卷是 AZ 级资源，不能跨 AZ 让多台 EC2 挂同一卷做 HA 数据库。
  - C ❌：RDS read replica 只用于读扩展，不提供对主库的自动故障转移；ALB 也不能把 RDS 实例当目标做高可用分发。
  - D ✅：把 RDS 改为 Multi-AZ deployment，跨 AZ 同步 standby，主实例不可用时自动 failover。
- **违背基本事实点**：B 的“用 EBS Multi-Attach 让多个 AZ 的 EC2 共用同一 EBS 卷”不存在（仅 io1/io2 且同 AZ）；C 的“read replica 做自动故障转移、ALB 分发到 read replica”不符合 RDS 实际行为；A 用 Route 53 health checks 为 DynamoDB global tables 做自动故障转移也不成立。

#### Q366｜正确答案 A、C、E｜你的答案 A、B、D｜源码仓库与 CodeConnections 集成

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 B**　CodePipeline 没有“报告测试结果到 PR”的 source action，也不能通过 source action 回写 PR 状态。PR 状态汇报是 CodeBuild 的 build status reporting 能力。
> - **错选 D**　buildspec 的 reports 段用于导出测试报告（JUnit 等）到 CodeBuild 报告组，不是把测试输出的数据文件上传到指定 S3 桶。
> - **漏选 C**　CodeBuild 项目启用 webhook 在 PR 创建/更新时触发，并启用 build status reporting 把测试结果反馈到 PR。
> - **漏选 E**　buildspec 的 artifacts 段按项目 artifact 配置把文件打包上传到 S3 桶。

- **题干要点**：代码在 CodeConnections 兼容的 Git 仓库；PR 打开时跑单元测试、测试完成后状态要显示在 PR 上，测试生成的输出数据文件要存到 S3。
- **逐项事实核查**：
  - A ✅：创建 IAM service role 让测试运行访问所需资源。
  - B ❌：CodePipeline 没有“报告测试结果到 PR”的 source action，也不能通过 source action 回写 PR 状态；PR 状态汇报是 CodeBuild 的 build status reporting 能力。
  - C ✅：CodeBuild 项目启用 webhook 在 PR 创建/更新时触发，并启用 build status reporting 把测试结果反馈到 PR。
  - D ❌：buildspec 的 reports 段用于导出测试报告（JUnit 等）到 CodeBuild 报告组，不是把测试输出的数据文件上传到指定 S3 桶。
  - E ✅：buildspec 的 artifacts 段按项目 artifact 配置把文件打包上传到 S3 桶。
  - F ❌：appspec.yml 是 CodeDeploy 的部署规格文件，其 files 段用于部署时复制文件，与 CodeBuild 构建后上传 S3 无关。
- **违背基本事实点**：B 的“CodePipeline source action 用于报告测试结果”不存在；F 把 CodeDeploy 的 appspec.yml 用于 CodeBuild 上传 S3；D 的 reports 段用途不是上传任意输出数据文件到 S3（应使用 artifacts 段）。

#### Q368｜正确答案 A、D、E｜你的答案 A、C、F｜源码仓库与 CodeConnections 集成

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 C**　CodeConnections 连接是 Regional 资源，一个连接无法覆盖多个 Region。
> - **错选 F**　用 CodePipeline 另建流水线只是另一套部署编排，未把 CodeConnections 集成进 CloudFormation 堆栈，也无跨 Region 高可用。
> - **漏选 D**　在部署涉及的每个 Region 各建到各仓库的连接，满足跨 Region 高可用。
> - **漏选 E**　用 CodeConnections repository link + CloudFormation Git sync，让各堆栈直接从 Git 同步模板。

- **题干要点**：OU 已附 Allow all 的 SCP；要求员工只能集成到指定 Git provider，并把 CodeConnections 集成进跨 Region 部署的 CloudFormation 堆栈，部署跨 Region 高可用。
- **逐项事实核查**：
  - A ✅：在 SCP 中用 Deny + 条件（provider type 不是指定 Git provider 时）拒绝 `CreateConnection`，Deny 才能真正限制。
  - B ❌：SCP 的 Allow 不能限制权限；OU 已 Allow all，新增条件 Allow 不产生任何约束。
  - C ❌：CodeConnections 连接是 Regional 资源，一个连接无法覆盖多个 Region。
  - D ✅：在部署涉及的每个 Region 各建到各仓库的连接，满足跨 Region 高可用。
  - E ✅：用 CodeConnections repository link + CloudFormation Git sync，让各堆栈直接从 Git 同步模板。
  - F ❌：用 CodePipeline 另建流水线只是另一套部署编排，未把 CodeConnections 集成进 CloudFormation 堆栈，也无跨 Region 高可用。
- **违背基本事实点**：B 把 SCP 的 Allow 当作“允许列表”（SCP 只是权限上限，不能授权也不能限制已 Allow * 的权限）；C 误认为连接可跨 Region 复用（连接是 Regional 资源）；F 中 “CodePipefine” 为拼写错误，且 CodePipeline 流水线不是 CloudFormation Git sync 方案。

#### Q369｜正确答案 B｜你的答案 A｜变更集与嵌套栈

> **作答复盘**
> - **错选 A**　CloudFormation 确实有 Detect root cause 功能，但嵌套栈不支持它。题干明确是子栈部署失败，所以这个快捷定位方法不适用。
> - **应选 B**　根据父子栈关系找到失败的子栈，先看 StackStatusReason，再读子栈中失败资源的事件。ParentId 表示父子关系，不应把它当成 DescribeStacks 的请求参数。
>
> AWS 文档　[嵌套栈的诊断限制](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/determine-root-cause-for-stack-failures.html)

- **题干要点**：根堆栈新增的嵌套堆栈部署失败，需确定失败原因。
- **逐项事实核查**：
  - A ❌：CloudFormation 没有可通过 API 调用、返回“最可能原因事件”的 detect root cause capability；属干扰项，精确原因应看失败嵌套堆栈的 StackStatusReason。
  - B ✅：用 CloudFormation API 以根堆栈 ID 作为 `ParentId` 过滤列出嵌套堆栈，逐个查看 `StackStatusReason`。
  - C ❌：`AWS-SupportTroubleshootCFNCustomResource` runbook 面向 CloudFormation 自定义资源（Custom Resource）排障，不适用于嵌套堆栈；Systems Manager 默认可用，无需“激活”。
  - D ❌：CloudFormation 不会把部署日志发布到 CloudWatch，也不存在可在 CloudWatch 控制台查看的“CloudFormation logs”。
- **违背基本事实点**：D 编造了“模板可配置 CloudFormation 把日志发到 CloudWatch”的功能；A 的 detect root cause capability 不是 CloudFormation 的标准 API 能力；C 的 runbook 用途错误（Custom Resource，不是 nested stack），且 SSM 不需要激活。

#### Q370｜正确答案 A｜你的答案 C｜Route 53 路由策略与区域切换

> **作答复盘**
> - **错选 C**　引入 ALB 与双目标组，ALB 本质是负载均衡器，与服务不支持多节点负载均衡的约束不符，且增加额外基础设施和成本，非最简方案。
> - **应选 A**　改为加权记录，主 100、备 0，并各自关联健康检查。主健康时全部流量到主，主不健康被剔除后 Route 53 会返回权重 0 的健康备用记录。

- **题干要点**：有状态单机服务、不支持多节点负载均衡，现用 Route 53 simple 记录；已部署 warm standby，要求自动故障转移。
- **逐项事实核查**：
  - A ✅：改为加权记录，主 100、备 0，并各自关联健康检查；主健康时全部流量到主，主不健康被剔除后 Route 53 会返回权重 0 的健康备用记录。
  - B ❌：99/1 会让约 1% 流量长期打到备用节点，违反“不支持多节点负载均衡”。
  - C ❌：引入 ALB 与双目标组，ALB 本质是负载均衡器，与服务不支持多节点负载均衡的约束不符，且增加额外基础设施和成本，非最简方案。
  - D ❌：同 C 引入 ALB，且 99/1 会把部分流量分给备用。
- **违背基本事实点**：无明显不存在的服务/API；C/D 错在 ALB 是负载均衡器（与该服务约束冲突）且非最小改动，另外 simple routing 记录不能附健康检查，必须先改加权。

#### Q371｜正确答案 A｜你的答案 B｜日志保留导出与成本优化

> **作答复盘**
> - **错选 B**　查询匹配到多少条日志，不能直接衡量摄取了多少字节。两组日志即使条数一样，单条大小不同，摄取费用也会不同。
> - **应选 A**　CloudWatch 为每个 log group 内置 AWS/Logs 指标（如 IncomingBytes、IncomingLogEvents），用指标数学/SEARCH 表达式排序筛选即可，无需额外埋点。

- **题干要点**：各应用各自一个 CloudWatch log group，摄取成本上涨，需以最高效方式找出数据量最大的应用。
- **逐项事实核查**：
  - A ✅：CloudWatch 为每个 log group 内置 AWS/Logs 指标（如 IncomingBytes、IncomingLogEvents），用指标数学/SEARCH 表达式排序筛选即可，无需额外埋点。
  - B ❌：Logs Insights 只做日志查询，统计的是匹配条数，不反映摄取字节数或费用；跨多个 log group 还需逐组执行，操作不高效。
  - C ❌：Cost Explorer 只给出 CloudWatch 总费用，无法按 log group/应用拆分摄取量。
  - D ❌：CloudTrail 的 CreateLogStream 事件与日志数据量、成本无对应关系，且排查效率低。
- **违背基本事实点**：B 把 Logs Insights 当作成本/数据量分析工具（不返回摄取字节数和费用）；C 误以为 Cost Explorer 能按 log group 细分成本；D 的 CloudTrail 事件不含数据量信息。

#### Q378｜正确答案 B｜你的答案 A｜蓝绿金丝雀滚动与全量部署

> **作答复盘**
> - **错选 A**　CloudFormation 的 resource replacement 是有中断的替换更新，不是蓝绿/金丝雀，无法保证最小停机，还需自己设计部署流程。
> - **应选 B**　CodeDeploy 原生支持 Lambda 金丝雀/线性部署和 ECS 蓝绿部署，统一自动化。SSM Parameter Store 管理配置。

- **题干要点**：Lambda + ECS 频繁部署，要求统一的部署方案、自动化、最小停机并管理配置数据，开发工作量最少。
- **逐项事实核查**：
  - A ❌：CloudFormation 的 resource replacement 是有中断的替换更新，不是蓝绿/金丝雀，无法保证最小停机，还需自己设计部署流程。
  - B ✅：CodeDeploy 原生支持 Lambda 金丝雀/线性部署和 ECS 蓝绿部署，统一自动化；SSM Parameter Store 管理配置。
  - C ❌：Step Functions 没有内置流量转移/金丝雀能力，需自行编排状态机，开发量大；跨 Region 金丝雀也不解决停机与配置问题。
  - D ❌：Systems Manager 不是 Lambda/ECS 的部署控制器；all-at-once 也不满足最小停机。
- **违背基本事实点**：D 把 SSM 当作 Lambda/ECS 部署服务（无此原生部署控制器能力）；C 把 Step Functions 当作内置金丝雀/蓝绿工具；A 的 resource replacement 会造成中断。

#### Q381｜正确答案 B、D｜你的答案 A、C｜流水线自动化测试分层

> **作答复盘　·　注意题库前提**
> - **题库未计分 A**　自动回滚在 CodePipeline 中确实可用，但先要让失败的冒烟测试使阶段失败，还需要可回退的成功执行。如果脚本退出码已经传递给阶段，A 也可能成立。
> - **题库未计分 C**　旧题按构建产物和已部署 Lambda 的扫描范围区分工具。现在 Inspector 已能扫描源码，需要核对该动作接受的输入及失败阈值，不能再凭 Inspector 这个名称判错。
> - **漏选 B**　在部署阶段部署后运行冒烟测试，返回错误码即让阶段失败，阻止后续环节并暴露问题。
> - **题库选项 D**　题库选择在构建时运行 CodeGuru 扫描并把安全发现转成构建失败，避免有漏洞的代码进入部署。复习要点是检查发生的时机和能否阻止后续步骤。
>
> AWS 文档　[阶段回滚](https://docs.aws.amazon.com/codepipeline/latest/userguide/stage-rollback-auto.html) · [InspectorScan](https://docs.aws.amazon.com/codepipeline/latest/userguide/action-reference-InspectorScan.html)

- **题干要点**：API Gateway+Lambda 流水线未做冒烟测试、生产代码有安全漏洞；需防止再次发生（选两项）。
- **逐项事实核查**：
  - A ❌：CodePipeline 部署阶段没有名为“automatic rollback”的原生配置项；且冒烟脚本返回错误却未配置阶段失败，问题代码仍留在生产。
  - B ✅：在部署阶段部署后运行冒烟测试，返回错误码即让阶段失败，阻止后续环节并暴露问题。
  - C ❌：Amazon Inspector 不对“刚构建的代码/构建产物”在 build 阶段做源码扫描，它扫描的是账户中已部署的 Lambda 函数（以及 EC2/ECR）；CodePipeline 也无原生 Inspector build action。
  - D ✅：在 build 阶段运行 Amazon CodeGuru（Reviewer）代码扫描，有任何安全发现就让 build 失败（shift-left）。
  - E ❌：部署后再扫描太晚，漏洞代码已进入生产。
- **违背基本事实点**：A 的“configure the deployment stage for automatic rollback”不是 CodePipeline 的原生配置（自动回滚需由 CodeDeploy 部署组等实现）；C 把 Inspector 当作构建期源码扫描器；E 检查时机错误。

#### Q389｜正确答案 A｜你的答案 D｜CloudFormation StackSets

> **作答复盘**
> - **错选 D**　Control Tower 定制 landing zone 不能直接嵌入 CDK construct 的配置。landing zone 变更不会自动同步到所有已有账户的控件。
> - **应选 A**　CDK StackSets construct 以 security controls construct 为模板，指定目标账户/Region，更新 CDK app 即自动推到所有目标。

- **题干要点**：Organizations + Control Tower 多账户多 Region，安全控件/合规策略已写成 CDK construct，变更需自动同时应用到所有账户，运营开销最小。
- **逐项事实核查**：
  - A ✅：CDK StackSets construct 以 security controls construct 为模板，指定目标账户/Region，更新 CDK app 即自动推到所有目标。
  - B ❌：EventBridge 触发 Lambda 自研更新 StackSet，需要自定义代码与维护，开销大。
  - C ❌：CloudFormation macro 是每个账户/Region 分别注册的模板预处理能力，不能用一份 stack set 自动“把宏部署到所有账户”；Organizations 也不负责把新账号加入 StackSet 目标列表。
  - D ❌：Control Tower 定制 landing zone 不能直接嵌入 CDK construct 的配置；landing zone 变更不会自动同步到所有已有账户的控件。
- **违背基本事实点**：C 误解 macro 可跨账户整体部署，并误称 Organizations 负责维护 StackSet 的目标列表（应为 StackSets 对 Organizations 的自动部署功能）；D 误以为 Control Tower landing zone 可直接引用 CDK construct 并自动应用其变更。

#### Q394｜正确答案 A、B｜你的答案 A、C｜根因分析与故障定位

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 C**　S3+Athena+QuickSight 自建分析链路没有异常检测和修复建议，搭建与运维开销大。
> - **漏选 B**　DevOps Guru 配置 SNS 主题，识别到异常时实时通知公司。

- **题干要点**：促销期高流量，需洞察异常行为、获得建议措施并收到通知，运营开销最小（选两项）。
- **逐项事实核查**：
  - A ✅：启用 Amazon DevOps Guru 覆盖账户内受支持的资源，通过 dashboard 查看洞察、建议和相关指标。
  - B ✅：DevOps Guru 配置 SNS 主题，识别到异常时实时通知公司。
  - C ❌：S3+Athena+QuickSight 自建分析链路没有异常检测和修复建议，搭建与运维开销大。
  - D ❌：QuickSight 邮件报告只是看板分发，不提供异常检测或修复建议。
  - E ❌：Athena 不是异常检测服务，不能自行在发现异常时发送 SNS 通知。
- **违背基本事实点**：E 的“Configure Amazon Athena to send … when anomalies are identified”不成立（Athena 不做异常检测、不会自动发 SNS）；C/D 的 Athena/QuickSight 不提供异常检测和推荐修复操作。

#### Q398｜正确答案 A｜你的答案 B｜AWS Backup 跨区域跨账户备份

> **作答复盘**
> - **错选 B**　用源账户的 KMS key 加密中央账户 vault 需跨账户共享密钥，扩大密钥暴露面，不符合账户隔离与最小权限，不是最安全。
> - **应选 A**　两个账户各自使用 customer managed KMS key 加密 vault。EC2 全量备份以 AMI 形式包含全部 EBS 卷。复制到中央 vault。

- **题干要点**：EC2 关键应用（RPO 24h、RTO 10min，每实例 4 个 EBS 卷），用 AWS Backup 把备份集中到新建中央账户，要求 MOST securely。
- **逐项事实核查**：
  - A ✅：两个账户各自使用 customer managed KMS key 加密 vault；EC2 全量备份以 AMI 形式包含全部 EBS 卷；复制到中央 vault。
  - B ❌：用源账户的 KMS key 加密中央账户 vault 需跨账户共享密钥，扩大密钥暴露面，不符合账户隔离与最小权限，不是最安全。
  - C ❌：AWS managed key（aws/backup）不能自定义 key policy、不能跨账户共享，安全性不足。
  - D ❌：中央账户用 AWS managed key 同样无法自定义策略控制访问。
- **违背基本事实点**：C/D 的 AWS managed key 无法修改 key policy、不支持跨账户共享；B 的“用源账户 KMS key 加密中央 vault”依赖跨账户密钥共享（备份复制应使用目标账户自己的 CMK 重新加密），违背最安全要求。

#### Q402｜正确答案 D｜你的答案 B｜IAM 最小权限与角色设计

> **作答复盘**
> - **错选 B**　如果上级仍允许全部操作，另加一条范围较小的 Allow 不会收回原来的授权。选项的条件键也拼错了，应核对 lambda:VpcIds。
> - **应选 D**　SCP 用 Null 操作符检查 lambda:VpcIds 是否缺失，缺失时 Deny lambda:CreateFunction 与 lambda:UpdateFunctionConfiguration，预防性强、零额外运维。

- **题干要点**：用 Organizations/Control Tower/Config/Terraform 管理；要求成员账户只能部署接入 VPC 的 Lambda，运营开销最小。
- **逐项事实核查**：
  - A ❌：Control Tower 没有“Lambda 必须接入 VPC”的现成 proactive control；Control Tower 控件是预定义的，不能自定义这种规则。
  - B ❌：SCP 的 Allow 语句不能限制权限（SCP 只设上限，已有 Allow * 时无效），必须用 Deny；且条件键写成 `lambd:Vpclds`（应为 `lambda:VpcIds`）。
  - C ❌：Config 自定义规则是事后（detective）检测，不能阻止部署，还要写规则 Lambda，开销大。
  - D ✅：SCP 用 `Null` 操作符检查 `lambda:VpcIds` 是否缺失，缺失时 Deny `lambda:CreateFunction` 与 `lambda:UpdateFunctionConfiguration`，预防性强、零额外运维。
- **违背基本事实点**：B 误解 SCP Allow 的作用并写错条件键名（`lambd:Vpclds` → `lambda:VpcIds`）；A 假设 Control Tower 存在可定制的 Lambda VPC proactive control；C 把事后检测当作“确保只能部署”的预防手段。

#### Q403｜正确答案 B｜你的答案 C｜AWS CDK 与 CDK Pipelines

> **作答复盘**
> - **错选 C**　TagManager 是公开类，负责构造内部的标签管理。用它代替 Tags.of(app) 没有实现应用级标签传播，把 Service Catalog 产品组合在一个栈里也没有提供题目要求的可复用 CDK 构造库。
> - **应选 B**　自定义 CDK construct library 承载可复用模式。用 Tags 类在 app 级加成本分配标签并传播到所有可标记资源。每个微服务独立 stack。
>
> AWS 文档　[TagManager](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.TagManager.html) · [Tags](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.Tags.html)

- **题干要点**：用 CDK 管理微服务 IaC，需可复用组件，并对不同微服务统一应用成本分配标签。
- **逐项事实核查**：
  - A ❌：CDK 公开的打标签 API 是 `Tags` 类（如 `Tags.of(app).add(...)`），不是 `TagManager`；且所有微服务放一个 stack，不利于独立部署。
  - B ✅：自定义 CDK construct library 承载可复用模式；用 `Tags` 类在 app 级加成本分配标签并传播到所有可标记资源；每个微服务独立 stack。
  - C ❌：`TagManager` 不是公开标签 API；AWS Service Catalog product 是 CFN 产品模板，不是 CDK construct，不能用来“写 higher-level construct”。
  - D ❌：同 C，Service Catalog products 无法作为 CDK construct 复用。
- **违背基本事实点**：A/C 的 `TagManager` 并非 CDK 公开的标签管理 API（正确为 `Tags` 类）；C/D 把 AWS Service Catalog product 当作 CDK construct 使用（Service Catalog 是产品治理/预配服务，product 不能直接在 CDK 代码中组合）。

#### Q409｜正确答案 A｜你的答案 D｜源码仓库与 CodeConnections 集成

> **作答复盘**
> - **错选 D**　CodeConnections source action + 流水线 manual approval 虽有人工确认，但没有 PR 评审工作流和 Git sync，每次部署都要人工动作，开销大于 A。
> - **应选 A**　CodeConnections 连接 Git 仓库，模板入 Git，用 PR 工作流评审。CloudFormation Git sync 让堆栈与仓库同步，回滚可通过 revert 提交完成，最省事。

- **题干要点**：CodePipeline 从 S3 取 CFN 模板部署堆栈，回退模板困难；需在部署到生产前评审模板修改，运营开销最小。
- **逐项事实核查**：
  - A ✅：CodeConnections 连接 Git 仓库，模板入 Git，用 PR 工作流评审；CloudFormation Git sync 让堆栈与仓库同步，回滚可通过 revert 提交完成，最省事。
  - B ❌：只在流水线加 manual approval，模板仍在 S3、未纳入版本管理，回退问题未解决，且每次部署都要人工审批。
  - C ❌：Lambda 自动检查是自研校验，仍无人工评审和版本管理，开发开销大。
  - D ❌：CodeConnections source action + 流水线 manual approval 虽有人工确认，但没有 PR 评审工作流和 Git sync，每次部署都要人工动作，开销大于 A。
- **违背基本事实点**：无明显不存在的服务/API（CodeConnections source action、CodePipeline manual approval、CloudFormation Git sync 都是真实功能）；D 的问题是引入持续的部署内人工审批且未使用 Git sync/PR 评审，不是最低开销。

#### Q417｜正确答案 A｜你的答案 D｜集中日志与跨账户归档

> **作答复盘**
> - **错选 D**　需在每个账户创建 Firehose 并为每个 log group 建订阅筛选器，逐账户配置量大，非最低开销，也未体现 CMK 加密。
> - **应选 A**　中央日志账户启用 CloudWatch 跨账户集中化（logs 作为数据源），加入 organization ID，用 CloudWatch 提供的模板创建 StackSet 在各账户启用。日志可用中央账户 customer managed KMS key 加密。

- **题干要点**：多账户 EC2（已装 CloudWatch agent）与 Lambda 日志须集中到中央日志账户，并用公司管理的密钥加密，运营开销最小。
- **逐项事实核查**：
  - A ✅：中央日志账户启用 CloudWatch 跨账户集中化（logs 作为数据源），加入 organization ID，用 CloudWatch 提供的模板创建 StackSet 在各账户启用；日志可用中央账户 customer managed KMS key 加密。
  - B ❌：订阅筛选器只能创建在产生日志的源账户 log group 上，中央账户的订阅收不到其他账户日志；把 ARN 放进 Parameter Store 也不会自动投递日志。
  - C ❌：每账户 S3 + OpenSearch + SQS + Lambda 的自建管道，运维开销极大，且未体现公司管理密钥加密。
  - D ❌：需在每个账户创建 Firehose 并为每个 log group 建订阅筛选器，逐账户配置量大，非最低开销，也未体现 CMK 加密。
- **违背基本事实点**：B 误以为中央账户订阅可收集其他账户日志（subscription filter 作用于本账户 log group），且 ARN 存 Parameter Store 没有投递作用；C 的复杂自建链路不满足最小运营开销。

#### Q418｜正确答案 A、E、F｜你的答案 A、B、E｜Parameter Store 与 Secrets Manager

> **作答复盘**
> - **已选对 A、E**　这些选项可以保留。
> - **错选 B**　仅在 CI/CD 账户 IAM 角色的策略里写参数 ARN 不能跨账户访问。必须由中央账户通过 AWS RAM 共享。
> - **漏选 F**　在中央账户创建 AWS RAM resource share，将参数共享给 CI/CD 账户。

- **题干要点**：CI/CD 账户需使用中央账户 Parameter Store 中的敏感数据库凭据，需创建并集成该参数（选三项）。
- **逐项事实核查**：
  - A ✅：通过 AWS RAM 跨账户共享的 Parameter Store 参数必须是 advanced tier。
  - B ❌：仅在 CI/CD 账户 IAM 角色的策略里写参数 ARN 不能跨账户访问；必须由中央账户通过 AWS RAM 共享。
  - C ❌：standard tier 参数不支持通过 AWS RAM 跨账户共享。
  - D ❌：AWS managed key（aws/ssm）不能跨账户授予解密权限，必须用 customer managed key。
  - E ✅：用 customer managed KMS key 加密，并在 key policy 中授予 CI/CD 账户解密权限。
  - F ✅：在中央账户创建 AWS RAM resource share，将参数共享给 CI/CD 账户。
- **违背基本事实点**：C 的 standard tier 参数不可共享（只有 advanced 支持 RAM）；D 的 AWS managed key 无法跨账户授权解密；B 仅靠 IAM policy 引用他账户参数的 ARN 不足（缺 RAM share，资源访问需资源所在账户授权）。

#### Q426｜正确答案 A｜你的答案 D｜CloudWatch 代理与自定义指标

> **作答复盘**
> - **错选 D**　Logs Insights 能从日志中查出延迟，但查询结果不会自动变成持续发布的自定义指标。D 还需要在应用中写日志并补上指标发布步骤。
> - **应选 A**　实例安装 CloudWatch agent 并配置采集自定义指标，应用把指标值发给 agent（如 StatsD/collectd），由 agent 统一发布到 CloudWatch。
>
> AWS 文档　[代理采集指标](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Agent-PrometheusEC2.html)

- **题干要点**：EC2 Linux 应用需跨多实例采集 API 响应时间、数据库查询延迟等自定义指标，运营开销最小。
- **逐项事实核查**：
  - A ✅：实例安装 CloudWatch agent 并配置采集自定义指标，应用把指标值发给 agent（如 StatsD/collectd），由 agent 统一发布到 CloudWatch。
  - B ❌：CloudWatch agent 不抓取 Prometheus 指标，也不负责把 Prometheus 指标转发到 CloudWatch（需 ADOT/Prometheus remote write 等）；还额外引入 Managed Service for Prometheus。
  - C ❌：Lambda 定时轮询端点/数据库得不到真实每请求响应时间和查询延迟，且需自研代码与调度，开销大。
  - D ❌：Logs Insights 是日志查询分析工具，不会从日志自动提取并发布 CloudWatch 自定义指标。
- **违背基本事实点**：D 把 Logs Insights 当作指标提取/发布服务（它只做查询，不生成指标）；B 的“用 CloudWatch agent 转发 Prometheus 指标”不是 CloudWatch agent 的能力；C 的轮询无法测量真实响应时间/查询延迟。

#### Q428｜正确答案 A｜你的答案 D｜ECS 与 EKS 容器弹性

> **作答复盘**
> - **错选 D**　重构为 IaC 工程量大，且 IaC 本身不会自动完成版本升级。
> - **应选 A**　用 aws eks update-cluster-version 指定集群名和目标版本升级控制面，沿用现有 AWS CLI 操作模式，开销最小（节点组再按需 update-nodegroup-version）。

- **题干要点**：EKS 集群用 AWS CLI `create-cluster`/`create-addon` 创建，仅用 managed node groups，需在标准支持期内持续升级版本，运营开销最小。
- **逐项事实核查**：
  - A ✅：用 `aws eks update-cluster-version` 指定集群名和目标版本升级控制面，沿用现有 AWS CLI 操作模式，开销最小（节点组再按需 `update-nodegroup-version`）。
  - B ❌：EKS Auto Mode 不会自动升级控制面 Kubernetes 版本；还要求删除全部 managed node groups，改造量大，不满足要求。
  - C ❌：eksctl 是第三方开源工具，不是 AWS CLI 组成部分；引入新工具链与现有流程不一致，开销大于 A。
  - D ❌：重构为 IaC 工程量大，且 IaC 本身不会自动完成版本升级。
- **违背基本事实点**：B 误以为 EKS Auto Mode 自动升级集群版本（Auto Mode 负责节点/计算自动化，不负责控制面版本自动升级）；C 的 eksctl 不是 AWS 官方 CLI 命令；D 的 IaC 不会自动触发升级。

#### Q431｜正确答案 C｜你的答案 A｜ECS 与 EKS 故障排查

> **作答复盘**
> - **错选 A**　awslogs 写日志的权限来自容器实例 IAM 角色（ecsInstanceRole）。“ECS infrastructure IAM role”用于 ECS 服务管理的资源操作，不负责日志驱动。
> - **应选 C**　给容器实例 IAM 角色补 logs:CreateLogStream、logs:PutLogEvents（配合 awslogs-create-group=true 还需 logs:CreateLogGroup），ECS agent 才能建日志组并写入。

- **题干要点**：ECS on EC2，awslogs 驱动且 `awslogs-create-group=true`、`awslogs-group` 不存在，任务因“无容器实例满足所有要求”无法放置。
- **逐项事实核查**：
  - A ❌：awslogs 写日志的权限来自容器实例 IAM 角色（ecsInstanceRole）；“ECS infrastructure IAM role”用于 ECS 服务管理的资源操作，不负责日志驱动。
  - B ❌：blocking/non-blocking 只是日志缓冲模式，与权限、日志组是否存在无关。
  - C ✅：给容器实例 IAM 角色补 `logs:CreateLogStream`、`logs:PutLogEvents`（配合 `awslogs-create-group=true` 还需 `logs:CreateLogGroup`），ECS agent 才能建日志组并写入。
  - D ❌：设为 false 时日志组必须预先存在，而当前没有任何日志组，只会让问题更严重。
- **违背基本事实点**：A 把“ECS infrastructure IAM role”当作 awslogs 权限来源（EC2 启动类型用的是 container instance role）；B 的 non-blocking 模式与权限无关；D 方向相反（false 要求日志组已存在）。

#### Q445｜正确答案 D｜你的答案 C｜集中日志与跨账户归档

> **作答复盘**
> - **错选 C**　要在每个 log group 上分别创建 subscription filter，log group 数量多时工作量远大于账户级筛选器。
> - **应选 D**　account-level CloudWatch Logs subscription filter 一次覆盖账户内所有 log group，指向 Firehose 再写入 S3，实施量最小。

- **题干要点**：多账户 CloudWatch 日志需集中采集、实时处理并存储到 S3，实施工作量最小。
- **逐项事实核查**：
  - A ❌：export task 是批量导出而非实时；要按 log group 逐个创建并定时触发，跨多账户实施量大。
  - B ❌：不存在“把 Kinesis data stream 设为 S3 bucket 的 source”这种配置（S3 由 Firehose 交付写入）；还多引入 Kinesis 流，更复杂。
  - C ❌：要在每个 log group 上分别创建 subscription filter，log group 数量多时工作量远大于账户级筛选器。
  - D ✅：account-level CloudWatch Logs subscription filter 一次覆盖账户内所有 log group，指向 Firehose 再写入 S3，实施量最小。
- **违背基本事实点**：B 的“Set the Kinesis data stream as the source for the S3 bucket”不是真实配置（S3 不能以 Kinesis 流为 source，Firehose 才是向 S3 投递的组件）；A 的 export task 非实时；account-level subscription filter 是真实功能。

#### Q455｜正确答案 C｜你的答案 D｜ECS 部署控制器与断路器

> **作答复盘**
> - **错选 D**　CodeDeploy 只适用于 deployment controller 为 CODE_DEPLOY 的 ECS 服务。该服务是 ECS 原生 rolling update，改用 CodeDeploy 需改控制器并建应用/部署组，开销大。
> - **应选 C**　ECS 原生 deployment circuit breaker 的失败检测 + 启用 rollback，专为 rolling update 设计，任务无法稳定时自动回滚到最近 COMPLETED 部署。

- **题干要点**：ECS 服务用 rolling update，经 CloudFormation 部署；任务启动失败导致部署失败时需自动回滚到最近一次完成的部署，运营开销最小。
- **逐项事实核查**：
  - A ❌：基于运行时指标的 CloudWatch 告警检测不到“新任务启动失败”；仍需自己设计指标和告警。
  - B ❌：EventBridge + 自写 Lambda 回滚，需开发维护自定义逻辑，不是最小开销。
  - C ✅：ECS 原生 deployment circuit breaker 的失败检测 + 启用 rollback，专为 rolling update 设计，任务无法稳定时自动回滚到最近 COMPLETED 部署。
  - D ❌：CodeDeploy 只适用于 deployment controller 为 CODE_DEPLOY 的 ECS 服务；该服务是 ECS 原生 rolling update，改用 CodeDeploy 需改控制器并建应用/部署组，开销大。
- **违背基本事实点**：D 误认为可直接对 rolling update（ECS deployment controller）服务套用 CodeDeploy；A 的运行时指标告警不能检测任务启动失败；B 需自研回滚 Lambda。

#### Q458｜正确答案 D｜你的答案 C｜CodeDeploy 与 Auto Scaling 组集成

> **作答复盘**
> - **错选 C**　CodeDeploy deployment group 没有“tag specification”配置项，不能给实例打标签。deployment group 的 tag/tag filter 只是用于匹配目标实例。
> - **应选 D**　在 launch template 的 tag specification 中把 resource type 设为 instances 并配置该标签，更新模板版本后做 instance refresh，所有新实例自动带标签。

- **题干要点**：CodeDeploy 部署到 Auto Scaling 组，实例每周由新 AMI 替换，需保证每个实例自动带上应用标签。
- **逐项事实核查**：
  - A ❌：EC2 launch template 的 tag specification 没有 `applications` 这个 resource type（合法值是 instance、volume、network-interface、spot-instances-request）。
  - B ❌：给 AMI 打的标签不会继承到由该 AMI 启动的实例。
  - C ❌：CodeDeploy deployment group 没有“tag specification”配置项，不能给实例打标签；deployment group 的 tag/tag filter 只是用于匹配目标实例。
  - D ✅：在 launch template 的 tag specification 中把 resource type 设为 instances 并配置该标签，更新模板版本后做 instance refresh，所有新实例自动带标签。
- **违背基本事实点**：A 的 resource type `applications` 不存在（应为 `instance`）；C 的“CodeDeploy deployment group tag specification”不存在；B 误以为 AMI 标签会传给实例。

#### Q459｜正确答案 B｜你的答案 D｜Application Auto Scaling 与 Lambda 并发

> **作答复盘**
> - **错选 D**　CPU 预测描述过去的负载规律。队列突然积压时 CPU 可能还很低，按峰值消息数设任务上限也没有用到每个任务的处理速度和十分钟时限。
> - **应选 B**　按“每任务积压量 = ApproximateNumberOfMessagesVisible / RunningTaskCount”做 target tracking，积压升高自动扩容、降低自动缩容。

- **题干要点**：ECS 任务处理 SQS，突发大流量导致积压处理数小时；SLO 要求消息送达后 10 分钟内处理完，并尽量减少空闲资源。
- **逐项事实核查**：
  - A ❌：用 ECSServiceAverageMemoryUtilization 做 step scaling 与队列积压无关，还需先建告警、人工调阈值。
  - B ✅：按“每任务积压量 = ApproximateNumberOfMessagesVisible / RunningTaskCount”做 target tracking，积压升高自动扩容、降低自动缩容。
  - C ❌：定时扩展只覆盖预设高峰时段，无法响应突发积压；max tasks 设为峰值消息数会长期空转。
  - D ❌：预测性缩放基于历史模式和 CPU 预测，不感知 SQS 积压，无法保证 10 分钟内处理完，也会产生空闲资源。
- **违背基本事实点**：无明显不存在的服务/API；错误在指标与策略不匹配：A 用内存、D 用 CPU 预测，均不反映 SQS 积压；C 定时扩展应对不了突发积压。

#### Q461｜正确答案 A、B｜你的答案 A、D｜Application Auto Scaling 与 Lambda 并发

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 D**　私有子网和私有端点改变网络访问路径，但不会减少新执行环境中初始化代码的耗时。题干要压低启动延迟，这些网络设置没有直接作用。
> - **漏选 B**　在受支持的运行时用 SnapStart 恢复已初始化的环境，减少冷启动时间。把每次交易的唯一值放到处理函数内生成，避免不同实例复用快照中的同一个值。
>
> AWS 文档　[SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html)

- **题干要点**：高并发金融交易应用，Lambda（最新 Python，含 PostgreSQL 库）需生成加密码，要求最小延迟（选两项）。
- **逐项事实核查**：
  - A ✅：配置 provisioned concurrency 预热执行环境；把库加载、数据库客户端初始化等移到 handler 外的初始化代码。
  - B ✅：启用 SnapStart（支持当前 Python 运行时），并把唯一数据（加密码）的生成放到 handler 内——快照恢复后不能复用快照里的随机值。
  - C ❌：reserved concurrency 只预留/限制最大并发，不预热执行环境，不降低冷启动延迟。
  - D ❌：Lambda 放入 VPC 不会降低延迟，反而在冷启动时增加 ENI/Hyperplane 创建开销；私有终端节点与降低延迟无关。
  - E ❌：Lambda layer 只是依赖打包方式，不降低冷启动延迟。
- **违背基本事实点**：C 误把 reserved concurrency 当预热（provisioned concurrency 才是）；D 的 VPC 部署只会增加冷启动/网络开销；E 的 Lambda layer 不改善延迟。

#### Q462｜正确答案 D｜你的答案 A｜缓存与 CDN 加速

> **作答复盘**
> - **错选 A**　VPC Flow Logs 只记录/检测 VPC 内流量，不能阻止直连。HTTP API 公网端点也不在客户 VPC 的流日志中。
> - **应选 D**　CloudFront 配置自定义源标头（secret header），HTTP API 上用 Lambda authorizer 校验该标头，只有带正确标头的 CloudFront 请求能通过。

- **题干要点**：CloudFront 后面是 API Gateway HTTP API，发现可绕过 CloudFront 直连，需强制连接都经过 CloudFront。
- **逐项事实核查**：
  - A ❌：VPC Flow Logs 只记录/检测 VPC 内流量，不能阻止直连；HTTP API 公网端点也不在客户 VPC 的流日志中。
  - B ❌：WAF 部署在 CloudFront 前只检查经过 CloudFront 的请求，对绕过 CloudFront 直连 HTTP API 的请求无效。
  - C ❌：CloudFront distribution 没有“identity-based policy”来要求请求认证；IAM 策略只控制 CloudFront API 管理操作，不能用于数据面请求限制。
  - D ✅：CloudFront 配置自定义源标头（secret header），HTTP API 上用 Lambda authorizer 校验该标头，只有带正确标头的 CloudFront 请求能通过。
- **违背基本事实点**：C 编造了“CloudFront 分发的 identity-based policy”（CloudFront 无此请求访问控制机制）；A 的 VPC Flow Logs 不能拦截，也不覆盖 API Gateway 公网端点；B 的 WAF 无法阻止绕过 CloudFront 的直连。

#### Q466｜正确答案 D｜你的答案 C｜Run Command 与 Session Manager

> **作答复盘**
> - **错选 C**　instance profile + NAT 路由 + Patch Manager 可行，但要给数十个实例逐个附加 instance profile，不是最高效。
> - **应选 D**　启用 Default Host Management Configuration（前提是 IMDSv2，题设已满足）自动管理符合条件的实例，无需逐个附加实例配置文件。私有子网经 NAT 出网下载补丁，用 Patch Manager 打补丁并报告合规。

- **题干要点**：Amazon Linux/Windows 实例已启 IMDSv2，私有子网无直接互联网但已有 NAT 网关；需对所有实例打补丁并报告，运营效率最高。
- **逐项事实核查**：
  - A ❌：要给所有实例创建并附加 instance profile，还要部署 SSM VPC 端点；且 Patch Manager 下载 OS 补丁仍需经 NAT 出网，选项未保证。
  - B ❌：每实例跑 Windows Update/cron yum，无集中补丁合规报告，运维量大。
  - C ❌：instance profile + NAT 路由 + Patch Manager 可行，但要给数十个实例逐个附加 instance profile，不是最高效。
  - D ✅：启用 Default Host Management Configuration（前提是 IMDSv2，题设已满足）自动管理符合条件的实例，无需逐个附加实例配置文件；私有子网经 NAT 出网下载补丁，用 Patch Manager 打补丁并报告合规。
- **违背基本事实点**：B 的“把命令结果拷到 S3 每实例一个文件”不是补丁合规报告；A 的 SSM/EC2 VPC 端点不能满足 Patch Manager 访问 yum/Windows Update 补丁源（仍需经 NAT 出网）；D 的 DHMC 确实要求 IMDSv2。

#### Q473｜正确答案 C、E｜你的答案 C、D｜ECS 与 EKS 故障排查

> **作答复盘**
> - **已选对 C**　这些选项可以保留。
> - **错选 D**　任务角色供应用在容器内调用 AWS API。启动阶段拉镜像和配置日志使用的是执行角色或实例角色，给任务角色补权限无法解决启动环节的问题。
> - **漏选 E**　essential container 退出会导致 ECS 停止整个任务，新任务随即 STOPPED。

- **题干要点**：ECS 服务更新任务定义后新任务启动不久即 STOPPED，部署不完成；任务定义引用了 CloudWatch Logs 日志组。最可能的两个原因。
- **逐项事实核查**：
  - A ❌：ELB 目标组健康检查失败只影响负载均衡是否转发流量，ECS 不会因此停止正在运行的任务。
  - B ❌：调用者缺 `ecs:RunTask` 是 API 权限问题，会在调用更新时报错，不会“任务先启动再停止”。
  - C ✅：任务定义引用的日志组不存在，awslogs 驱动初始化失败，容器启动失败，任务停止。
  - D ❌：task role（任务角色）供容器内应用调用 AWS API 使用，不负责启动任务、拉取镜像或日志配置（这些由 task execution role/EC2 实例角色负责）；它缺权限不会导致任务无法启动。
  - E ✅：essential container 退出会导致 ECS 停止整个任务，新任务随即 STOPPED。
- **违背基本事实点**：A 误认为 ELB 健康检查失败会让 ECS 停任务（不会）；D 把 task role 当作启动任务所需角色（启动/拉镜像/日志用 execution role 或 instance role）；B 的权限问题不会表现为任务已启动后停止。

#### Q477｜正确答案 A｜你的答案 D｜ECS 与 EKS 容器弹性

> **作答复盘**
> - **错选 D**　ELB connection draining/deregistration delay 只排空负载均衡连接，ECS 不会因此停止在已标记实例上调度新任务。ASG 也没有“launch template 的 blue/green”原生更新策略（AMI 更新用 instance refresh）。
> - **应选 A**　ECS managed instance draining 在实例被标记终止时将其置 DRAINING、停止调度新任务并优雅迁移/停止任务。用指定 OS 的 AMI，更新 launch template 后做滚动刷新。

- **题干要点**：ECS on EC2 集群缩容时实例上的任务被终止导致停机；需在实例被标记终止时优雅停止任务、不再向该实例调度新任务、使用指定 OS，并能平滑更新 AMI。
- **逐项事实核查**：
  - A ✅：ECS managed instance draining 在实例被标记终止时将其置 DRAINING、停止调度新任务并优雅迁移/停止任务；用指定 OS 的 AMI，更新 launch template 后做滚动刷新。
  - B ❌：Fargate 没有 EC2 实例，也无法选择指定操作系统/AMI，不满足 OS 要求，迁移开销也大。
  - C ❌：迁移到 EKS + Kubernetes 生命周期策略是重大改造，非最低开销，也不直接满足指定 OS 要求。
  - D ❌：ELB connection draining/deregistration delay 只排空负载均衡连接，ECS 不会因此停止在已标记实例上调度新任务；ASG 也没有“launch template 的 blue/green”原生更新策略（AMI 更新用 instance refresh）。
- **违背基本事实点**：B 的 Fargate 无法选择操作系统/AMI；D 误以为 connection draining 能让任务优雅停止并阻止调度（它只管 LB 连接）；ASG 更新模板应使用 instance refresh 而非 blue/green。



---

## 4.3 旧 132 道错题逐项解析




### DOP-C02 本次练习累计 132 道错题：逐选项解析（为什么错、为什么对）

> **更新（2027-01-01）**：本次练习已全部完成（477/477，241 对 / 236 错）。本文件保留 2026-12-29 的 132 道错题逐项解析；新增完成的 205 题中再错 104 道，逐题逐选项事实核查见 `Part 4.2 / Part 5` / `.html`。
>
> 覆盖本次练习截至 2026-12-29 的全部 **132 道答错题**（初始 239 题中的 114 道 + 后续 33 题新增的 18 道；新增明细另见 `archive/11_新增错题补充_2026-12-29.md（历史快照）`）。
>
> 每题列出正确思路与 A/B/C… 每个选项的对错原因，单独点出**你当时选错的选项为什么不符合题干**，并标注一个“建议错因分类（主因）”。
>
> 正确答案以题库答案键为准；题干缺少题内代码/规则片段时按服务原则解释，不死记选项文本。设计原理见 `Part 3.7（AWS 设计背景与文档索引）`。

#### 错因分类统计（累计 132 道）
| 错因分类 | 题数 | 占比 | 含义与对策 |
|---|---:|---:|---|
| A 概念/服务分工混淆 | 44 | 33.3% | 分不清该用哪个服务或机制（SCP/Config/SSM/CFN、CodeDeploy/CodeBuild、GuardDuty/SecurityHub 等）。对策：背四件套/服务决策表 + 错题选项逐项对照，先判“题干问哪一层”。 |
| B 机制细节/配置边界不清 | 79 | 59.8% | 方向大致对，但具体功能语义/API/限制记错（标签组 OR/AND、MRAP 切换 API、BaselineOverride、pull-through cache、X-Ray daemon 等）。对策：用 `07_AWS设计背景` 理解设计动机 + 每个高频服务口述。 |
| C 审题/多选条件漏判 | 4 | 3.0% | 漏掉题干限定条件或多选组合中混入违反条件的选项。对策：先圈出 NOT / ONLY / MOST / multi-select 数量，再逐项验证。 |
| D 场景目标/优化词误判 | 3 | 2.3% | LEAST/MOST/FEWEST / 成本 / 安全 / 高可用 等目标没优先满足，或方案过度设计。对策：先写题干优化目标，再排除“可行但不最优”。 |
| E 题干缺漏/低置信题 | 2 | 1.5% | 题干缺少关键策略/模式片段或题库置信度低。对策：不死记选项，回 `07` 理解原则。 |

#### 2026-12-29 新增 18 道错题概览
| 题号 | 领域 | 考点 | 你的答案 → 正确答案 | 错因 |
|---|---|---|---|---|
| Q16 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | B → A | B 机制细节/配置边界不清 |
| Q43 | 04_监控与日志 | X-Ray 与 OpenTelemetry | C、E → A、C | A 概念/服务分工混淆 |
| Q69 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D → B | B 机制细节/配置边界不清 |
| Q73 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | C → A | D 场景目标/优化词误判 |
| Q80 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | C → D | B 机制细节/配置边界不清 |
| Q112 | 02_配置管理与IaC | UpdatePolicy 与 Auto Scaling 组更新 | D → A | B 机制细节/配置边界不清 |
| Q141 | 04_监控与日志 | CloudWatch 告警与复合告警 | D → B | B 机制细节/配置边界不清 |
| Q182 | 05_事件响应 | Trusted Advisor 与服务配额监控 | C → B | A 概念/服务分工混淆 |
| Q265 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | C → D | A 概念/服务分工混淆 |
| Q300 | 04_监控与日志 | CloudWatch 代理与自定义指标 | A → C | B 机制细节/配置边界不清 |
| Q305 | 05_事件响应 | EventBridge 事件驱动响应 | B → C | B 机制细节/配置边界不清 |
| Q320 | 06_安全与合规 | 审计与取证 | B → C | A 概念/服务分工混淆 |
| Q341 | 04_监控与日志 | CloudWatch 指标流 | D → A | A 概念/服务分工混淆 |
| Q364 | 01_SDLC自动化 | 流水线自动化测试分层 | A → D | A 概念/服务分工混淆 |
| Q375 | 03_弹性云方案 | 故障隔离与混沌工程 | A → C | B 机制细节/配置边界不清 |
| Q421 | 03_弹性云方案 | 缓存与 CDN 加速 | A → B | B 机制细节/配置边界不清 |
| Q432 | 05_事件响应 | 安全事件响应 | A、E → B、E | B 机制细节/配置边界不清 |
| Q433 | 06_安全与合规 | Secrets Manager 凭证轮换 | A → D | B 机制细节/配置边界不清 |

#### 按错因分类的题号索引
- **A 概念/服务分工混淆**（44 题）：Q4, Q8, Q10, Q26, Q29, Q35, Q39, Q43, Q46, Q52, Q61, Q76, Q122, Q123, Q125, Q133, Q155, Q162, Q170, Q182, Q205, Q221, Q225, Q228, Q233, Q239, Q247, Q250, Q265, Q266, Q293, Q302, Q308, Q319, Q320, Q331, Q341, Q357, Q364, Q414, Q434, Q470, Q471, Q480
- **B 机制细节/配置边界不清**（79 题）：Q16, Q19, Q47, Q58, Q62, Q63, Q69, Q74, Q77, Q80, Q83, Q90, Q94, Q106, Q112, Q118, Q121, Q131, Q141, Q146, Q152, Q157, Q159, Q163, Q168, Q169, Q174, Q191, Q195, Q204, Q211, Q213, Q217, Q219, Q230, Q235, Q237, Q238, Q255, Q256, Q262, Q270, Q271, Q272, Q274, Q276, Q282, Q288, Q289, Q298, Q300, Q305, Q312, Q322, Q332, Q333, Q349, Q356, Q359, Q374, Q375, Q376, Q382, Q390, Q396, Q404, Q410, Q413, Q421, Q432, Q433, Q447, Q452, Q463, Q464, Q465, Q468, Q478, Q479
- **C 审题/多选条件漏判**（4 题）：Q184, Q186, Q391, Q397
- **D 场景目标/优化词误判**（3 题）：Q66, Q73, Q400
- **E 题干缺漏/低置信题**（2 题）：Q79, Q190

---

#### 06_安全与合规 · IAM 最小权限与角色设计（错 15 题）

#### Q26｜正确答案 A｜你的答案 D｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　给审计角色加权限边界，只限制这个角色能调用哪些 API。其他人删除或修改它时，用的是他们自己的权限，边界拦不住这次调用。
> - **应选 A**　在组织根挂 SCP，拒绝受约束的成员账户主体修改审计角色，用条件排除受信任管理员。管理账户和服务关联角色不受 SCP 限制。
>
> AWS 文档　[SCP 作用范围](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html)

**题干**
A company hosts a security auditing application in an AWS account. The auditing application uses an IAM role to access other AWS accounts. All the accounts are in the same organization in AWS Organizations.
A recent security audit revealed that users in the audited AWS accounts could modify or delete the auditing application's IAM role. The company needs to prevent any modification to the auditing application's IAM role by any entity other than a trusted administrator IAM role.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an SCP that includes a Deny statement for changes to the auditing application's IAM role. Include a condition that allows the trusted administrator IAM role to make changes. Attach the SCP to the root of the organization.
- **B.** Create an SCP that includes an Allow statement for changes to the auditing application's IAM role by the trusted administrator IAM role. Include a Deny statement for changes by all other IAM principals. Attach the SCP to the IAM service in each AWS account where the auditing application has an IAM role.
- **C.** Create an IAM permissions boundary that includes a Deny statement for changes to the auditing application's IAM role. Include a condition that allows the trusted administrator IAM role to make changes. Attach the permissions boundary to the audited AWS accounts.
- **D.** Create an IAM permissions boundary that includes a Deny statement for changes to the auditing application’s IAM role. Include a condition that allows the trusted administrator IAM role to make changes. Attach the permissions boundary to the auditing application's IAM role in the AWS accounts.

**逐项解析**
- **A ✅ 正确**：根级 SCP 的 Deny 加白名单条件，可跨所有账户阻止非受信任主体修改该角色。
- **B ❌ 错误**：SCP 只能附加到组织根、OU 或账户，不能附加到 IAM 服务，作用对象错误。
- **C ❌ 错误**：权限边界只能附加到 IAM 用户/角色，不能附加到账户；且限制的是被附主体最大权限。
- **D ❌ 错误（你的选择）**：权限边界附加到该角色只限定该角色自身能做什么，无法阻止他人修改或删除它。用户选 D 混淆了边界作用对象。

**你为什么错**
- 你选了 **D**：权限边界附加到该角色只限定该角色自身能做什么，无法阻止他人修改或删除它。用户选 D 混淆了边界作用对象。

**正确思路**：SCP 是账户/OU 级护栏，对组织内账户统一生效。创建含 Deny 的 SCP 禁止修改/删除审计应用角色，并用条件豁免受信任管理员角色，附加到组织根，即可阻止其他任何实体修改该角色。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q61｜正确答案 D｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　cloudformation:* 开放了不必要的栈操作，又没有授权开发者把指定的服务角色传给 CloudFormation，资源权限仍无法生效。
> - **应选 D**　让服务角色持有所需的资源权限。开发者保留必要的栈操作权限，另授予只针对该角色的 iam:PassRole，部署时即可使用它。
>
> AWS 文档　[服务角色](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)

**题干**
A development team wants to use AWS CloudFormation stacks to deploy an application. However, the developer IAM role does not have the required permissions to provision the resources that are specified in the AWS CloudFormation template. A DevOps engineer needs to implement a solution that allows the developers to deploy the stacks. The solution must follow the principle of least privilege.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an IAM policy that allows the developers to provision the required resources. Attach the policy to the developer IAM role.
- **B.** Create an IAM policy that allows full access to AWS CloudFormation. Attach the policy to the developer IAM role.
- **C.** Create an AWS CloudFormation service role that has the required permissions. Grant the developer IAM role a cloudformation:* action. Use the new service role during stack deployments.
- **D.** Create an AWS CloudFormation service role that has the required permissions. Grant the developer IAM role the iam:PassRole permission. Use the new service role during stack deployments.

**逐项解析**
- **A ❌ 错误**：把资源创建权限直接给开发者角色会让其长期持有这些权限，超出部署栈所需。
- **B ❌ 错误**：CloudFormation 完全访问权限过大，违反最小权限。
- **C ❌ 错误（你的选择）**：cloudformation:* 范围过大，且没给 iam:PassRole，CloudFormation 无法代入服务角色。用户选 C。
- **D ✅ 正确**：服务角色承载资源权限，开发者仅需 PassRole 即可用其部署，满足最小权限。

**你为什么错**
- 你选了 **C**：cloudformation:* 范围过大，且没给 iam:PassRole，CloudFormation 无法代入服务角色。用户选 C。

**正确思路**：用具备所需资源权限的 CloudFormation service role 部署栈，开发者只需 iam:PassRole 将该角色传给 CloudFormation，栈即可创建资源，符合最小权限。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q66｜正确答案 D｜你的答案 B｜已标记｜错因：D 场景目标/优化词误判

> **作答复盘**
> - **错选 B**　给管理员访问权限没有限制他们修改或删除基线资源。即使基线已经部署，账户管理员仍可以破坏它。
> - **应选 D**　StackSets 统一部署基线，SCP 仅保护基线资源防止账户管理员改删，且保留其管理自有资源的能力。

**题干**
A DevOps engineer needs to apply a core set of security controls to an existing set of AWS accounts. The accounts are in an organization in AWS Organizations. Individual teams will administer individual accounts by using the AdministratorAccess AWS managed policy. For all accounts. AWS CloudTrail and AWS Config must be turned on in all available AWS Regions. Individual account administrators must not be able to edit or delete any of the baseline resources. However, individual account administrators must be able to edit or delete their own CloudTrail trails and AWS Config rules.
Which solution will meet these requirements in the MOST operationally efficient way?

**选项文本**
- **A.** Create an AWS CloudFormation template that defines the standard account resources. Deploy the template to all accounts from the organization's management account by using CloudFormation StackSets. Set the stack policy to deny Update:Delete actions.
- **B.** Enable AWS Control Tower. Enroll the existing accounts in AWS Control Tower. Grant the individual account administrators access to CloudTrail and AWS Config.
- **C.** Designate an AWS Config management account. Create AWS Config recorders in all accounts by using AWS CloudFormation StackSets. Deploy AWS Config rules to the organization by using the AWS Config management account. Create a CloudTrail organization trail in the organization’s management account. Deny modification or deletion of the AWS Config recorders by using an SCP.
- **D.** Create an AWS CloudFormation template that defines the standard account resources. Deploy the template to all accounts from the organization's management account by using CloudFormation StackSets Create an SCP that prevents updates or deletions to CloudTrail resources or AWS Config resources unless the principal is an administrator of the organization's management account.

**逐项解析**
- **A ❌ 错误**：Stack policy 仅在通过 CloudFormation 更新栈时生效，无法阻止管理员经控制台/API 直接修改删除资源。
- **B ❌ 错误（你的选择）**：Control Tower 未阻止各账户管理员修改基线资源，仅授予访问权限不满足保护要求。用户选 B。
- **C ❌ 错误**：SCP 统一拒绝 Config 记录器修改删除会连管理员管理自己的 Config 规则受影响，也未覆盖 CloudTrail 基线。
- **D ✅ 正确**：StackSets 统一部署基线，SCP 仅保护基线资源防止账户管理员改删，且保留其管理自有资源的能力。

**你为什么错**
- 你选了 **B**：Control Tower 未阻止各账户管理员修改基线资源，仅授予访问权限不满足保护要求。用户选 B。

**正确思路**：用 CloudFormation StackSets 把基线 CloudTrail/Config 资源模板统一部署到所有账户，一次纳管多账户；再用 SCP 针对基线资源拒绝更新/删除（仅管理账户管理员可改），阻止账户管理员改动基线，同时不影响其管理自己的 trails 与 Config 规则，运维最高效。

**错因分类（主因）**：D 场景目标/优化词误判

#### Q174｜正确答案 C｜你的答案 A｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　AdministratorAccess 已含 EC2 权限，再加 AmazonEC2FullAccess 也无法突破 SCP 拒绝边界。
> - **应选 C**　修改子 OU SCP 允许 EC2 动作，使该 OU 下账户的 IAM 权限得以生效。

**题干**
A company uses AWS Organizations to manage its AWS accounts. The company has a root OU that has a child OU. The root OU has an SCP that allows all actions on all resources. The child OU has an SCP that allows all actions for Amazon DynamoDB and AWS Lambda, and denies all other actions.
The company has an AWS account that is named vendor-data in the child OU. A DevOps engineer has an IAM user that is attached to the Administrator Access IAM policy in the vendor-data account. The DevOps engineer attempts to launch an Amazon EC2 instance in the vendor-data account but receives an access denied error.
Which change should the DevOps engineer make to launch the EC2 instance in the vendor-data account?

**选项文本**
- **A.** Attach the AmazonEC2FullAccess IAM policy to the IAM user.
- **B.** Create a new SCP that allows all actions for Amazon EC2. Attach the SCP to the vendor-data account.
- **C.** Update the SCP in the child OU to allow all actions for Amazon EC2.
- **D.** Create a new SCP that allows all actions for Amazon EC2. Attach the SCP to the root OU.

**逐项解析**
- **A ❌ 错误（你的选择）**：AdministratorAccess 已含 EC2 权限，再加 AmazonEC2FullAccess 也无法突破 SCP 拒绝边界。用户选 A 忽略了 SCP 优先于 IAM 策略。
- **B ❌ 错误**：SCP 需在层级每一级都被允许，账户级新增允许 SCP 不能覆盖父 OU SCP 的拒绝。
- **C ✅ 正确**：修改子 OU SCP 允许 EC2 动作，使该 OU 下账户的 IAM 权限得以生效。
- **D ❌ 错误**：根 OU 已有允许所有动作的 SCP，再附加允许 EC2 无助于消除子 OU 层拒绝，SCP 权限是各级交集。

**你为什么错**
- 你选了 **A**：AdministratorAccess 已含 EC2 权限，再加 AmazonEC2FullAccess 也无法突破 SCP 拒绝边界。用户选 A 忽略了 SCP 优先于 IAM 策略。

**正确思路**：SCP 是权限上限：子 OU 的 SCP 只允许 DynamoDB 与 Lambda 并拒绝其他动作，该 OU 下账户的任何 IAM 实体即使有 AdministratorAccess 也无法启动 EC2。必须修改子 OU 的 SCP 增加允许 EC2。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q184｜正确答案 A、B｜你的答案 B、C｜错因：C 审题/多选条件漏判

> **作答复盘**
> - **已选对 B**　这些选项可以保留。
> - **错选 C**　每小时轮询告警不及时，且需逐区域部署，新区域出现时不会自动启用。
> - **漏选 A**　根级 SCP 限制非全球服务仅限美国区域，自动覆盖现有与未来新区域，满足治理限制。

**题干**
A DevOps engineer is implementing governance controls for a company that requires its infrastructure to be housed within the United States. The engineer must restrict which AWS Regions can be used, and ensure an alert is sent as soon as possible if any activity outside the governance policy takes place. The controls should be automatically enabled on any new Region outside the United States (US).
Which combination of actions will meet these requirements? (Choose two.)

**选项文本**
- **A.** Create an AWS Organizations SCP that denies access to all non-global services in non-US Regions. Attach the policy to the root of the organization.
- **B.** Configure AWS CloudTrail to send logs to Amazon CloudWatch Logs and enable it for all Regions. Use a CloudWatch Logs metric filter to send an alert on any service activity in non-US Regions.
- **C.** Use an AWS Lambda function that checks for AWS service activity and deploy it to all Regions. Write an Amazon EventBridge rule that runs the Lambda function every hour, sending an alert if activity is found in a non-US Region.
- **D.** Use an AWS Lambda function to query Amazon Inspector to look for service activity in non-US Regions and send alerts if any activity is found.
- **E.** Write an SCP using the aws:RequestedRegion condition key limiting access to US Regions. Apply the policy to all users, groups, and roles.

**逐项解析**
- **A ✅ 正确**：根级 SCP 限制非全球服务仅限美国区域，自动覆盖现有与未来新区域，满足治理限制。
- **B ✅ 正确（你的选择）**：全区域 CloudTrail 加 CloudWatch Logs 指标过滤，可对非美区服务活动近实时告警。
- **C ❌ 错误（你的选择）**：每小时轮询告警不及时，且需逐区域部署，新区域出现时不会自动启用。用户选 C。
- **D ❌ 错误**：Inspector 是漏洞与软件清单评估服务，不用于查询服务活动区域。
- **E ❌ 错误**：SCP 只能附加到根、OU、账户，不能附加到 IAM 用户/组/角色；只覆盖现有主体也无法自动应对新区域/新主体。

**你为什么错**
- 你选了 **C**：每小时轮询告警不及时，且需逐区域部署，新区域出现时不会自动启用。用户选 C。

**正确思路**：用 SCP 以 aws:RequestedRegion 限制为美国区域并附加组织根，可阻止所有账户使用非美区服务，且对新区域自动生效；再用全区域启用的 CloudTrail 把日志送到 CloudWatch Logs，以指标过滤器对非美区服务活动实时告警，满足尽早发现。

**错因分类（主因）**：C 审题/多选条件漏判

#### Q190｜正确答案 A、D、E｜你的答案 C、D｜已标记｜错因：E 题干缺漏/低置信题

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 C**　审批模板约束拉取请求合入前需要哪些审批。直接推送或写入 main 不经过这套审批，模板也不能用 IAM 的团队标签条件统一拒绝这些写入。
> - **漏选 A**　把团队名随 SAML 断言传入，角色信任策略允许传递会话标签，访问仓库时才能取到调用方的 access-team 值。
> - **漏选 E**　SCP 同时检查 main 分支引用和团队标签。当调用者与仓库的 access-team 不匹配时，直接拒绝推送、写文件或合并，补上审批模板覆盖不到的路径。

**题干**
A company's application teams use AWS CodeCommit repositories for their applications. The application teams have repositories in multiple AWS accounts. All accounts are in an organization in AWS Organizations.
Each application team uses AWS IAM Identity Center (AWS Single Sign-On) configured with an external IdP to assume a developer IAM role. The developer role allows the application teams to use Git to work with the code in the repositories.
A security audit reveals that the application teams can modify the main branch in any repository. A DevOps engineer must implement a solution that allows the application teams to modify the main branch of only the repositories that they manage.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Update the SAML assertion to pass the user's team name. Update the IAM role's trust policy to add an access-team session tag that has the team name.
- **B.** Create an approval rule template for each team in the Organizations management account. Associate the template with all the repositories. Add the developer role ARN as an approver.
- **C.** Create an approval rule template for each account. Associate the template with all repositories. Add the "aws:ResourceTag/access-team": "$ ;{aws:PrincipalTag/access-team}" condition to the approval rule template.
- **D.** For each CodeCommit repository, add an access-team tag that has the value set to the name of the associated team.
- **E.** Attach an SCP to the accounts. Include the following statement:
- **F.** Create an IAM permissions boundary in each account. Include the following statement:

**逐项解析**
- **A ✅ 正确**：SAML 断言传团队名并在角色会话标签写入 PrincipalTag，为标签比对提供身份依据。
- **B ❌ 错误**：审批规则模板须在仓库所在账户创建，不能从管理账户跨账户关联；且审批规则不限制谁能推送 main。
- **C ❌ 错误（你的选择）**：按账户逐建模板运维繁杂，且审批规则只要求获批而非基于团队标签强制拒绝越权推送。用户选 C 未形成强制限制。
- **D ✅ 正确（你的选择）**：给每个仓库打上所属团队的 access-team 标签，作为资源侧比对依据。
- **E ✅ 正确**：SCP 在账户级按 PrincipalTag 与 ResourceTag 的 access-team 不一致时拒绝 git push 到 main，统一覆盖组织账户；具体语句输入未完整展示，但机制是标签条件强制拒绝。
- **F ❌ 错误**：权限边界附加到角色只限制其最大权限，不能按仓库资源标签动态比较团队标签；语句亦未完整给出，不能替代 SCP。

**你为什么错**
- 你选了 **C**：按账户逐建模板运维繁杂，且审批规则只要求获批而非基于团队标签强制拒绝越权推送。用户选 C 未形成强制限制。

**正确思路**：外部 IdP 登录时在 SAML 断言中传递团队名，角色信任策略据此写入 aws:PrincipalTag/access-team；给 CodeCommit 仓库打 access-team 资源标签；再用 SCP 在角色标签与仓库资源标签不匹配时拒绝向 main 推送，团队就只能在自管仓库改 main。

**错因分类（主因）**：E 题干缺漏/低置信题

#### Q221｜正确答案 C｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　权限边界附加到 OrganizationAccountAccessRole 只影响该角色，OU 内其他用户/角色仍可访问，作用范围过窄。
> - **应选 C**　更新桶策略允许新 IP 段，并把拒绝 S3 访问的 SCP 附加到两个 OU，同时满足改 IP 与撤销两个 OU 权限。

**题干**
A company manages multiple AWS accounts by using AWS Organizations with OUs for the different business divisions. The company is updating their corporate network to use new IP address ranges. The company has 10 Amazon S3 buckets in different AWS accounts. The S3 buckets store reports for the different divisions. The S3 bucket configurations allow only private corporate network IP addresses to access the S3 buckets.
A DevOps engineer needs to change the range of IP addresses that have permission to access the contents of the S3 buckets. The DevOps engineer also needs to revoke the permissions of two OUs in the company.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a new SCP that has two statements, one that allows access to the new range of IP addresses for all the S3 buckets and one that denies access to the old range of IP addresses for all the S3 buckets. Set a permissions boundary for the OrganizationAccountAccessRole role in the two OUs to deny access to the S3 buckets.
- **B.** Create a new SCP that has a statement that allows only the new range of IP addresses to access the S3 buckets. Create another SCP that denies access to the S3 buckets. Attach the second SCP to the two OUs.
- **C.** On all the S3 buckets, configure resource-based policies that allow only the new range of IP addresses to access the S3 buckets. Create a new SCP that denies access to the S3 buckets. Attach the SCP to the two OUs.
- **D.** On all the S3 buckets, configure resource-based policies that allow only the new range of IP addresses to access the S3 buckets. Set a permissions boundary for the OrganizationAccountAccessRole role in the two OUs to deny access to the S3 buckets.

**逐项解析**
- **A ❌ 错误**：SCP 的 Allow 不能替代桶策略限制来源 IP；给 OrganizationAccountAccessRole 设权限边界只限该角色，覆盖不到其他主体。
- **B ❌ 错误**：允许新 IP 的 SCP 不能更新桶上旧 IP 白名单，且未以资源策略限定桶访问，未满足更改 IP 范围。
- **C ✅ 正确**：更新桶策略允许新 IP 段，并把拒绝 S3 访问的 SCP 附加到两个 OU，同时满足改 IP 与撤销两个 OU 权限。
- **D ❌ 错误（你的选择）**：权限边界附加到 OrganizationAccountAccessRole 只影响该角色，OU 内其他用户/角色仍可访问，作用范围过窄。用户选 D。

**你为什么错**
- 你选了 **D**：权限边界附加到 OrganizationAccountAccessRole 只影响该角色，OU 内其他用户/角色仍可访问，作用范围过窄。用户选 D。

**正确思路**：S3 的来源 IP 限制由桶资源策略控制，更新 10 个桶策略为仅允许新 IP 段即可；撤销两个 OU 的权限需用 SCP，因 SCP 对 OU 下账户的所有主体生效，将拒绝访问这些 S3 桶的 SCP 附加到两个 OU 即可。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q225｜正确答案 A、B｜你的答案 C、E｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　IAM 用户长期密钥不会自动轮换，不是临时凭证，多实例共享风险高。
> - **错选 E**　将密钥写入用户数据会把长期密钥暴露在启动模板中，不安全。
> - **漏选 A**　IAM 角色放入实例配置，供 EC2 获取临时凭证，符合最小权限。
> - **漏选 B**　启动模板指定实例配置，使 ASG 启动的所有实例都自动绑定该角色。

**题干**
A company wants to deploy a workload on several hundred Amazon EC2 instances. The company will provision the EC2 instances in an Auto Scaling group by using a launch template.
The workload will pull files from an Amazon S3 bucket, process the data, and put the results into a different S3 bucket. The EC2 instances must have least-privilege permissions and must use temporary security credentials.
Which combination of steps will meet these requirements? (Choose two.)

**选项文本**
- **A.** Create an IAM role that has the appropriate permissions for S3 buckets. Add the IAM role to an instance profile.
- **B.** Update the launch template to include the IAM instance profile.
- **C.** Create an IAM user that has the appropriate permissions for Amazon S3. Generate a secret key and token.
- **D.** Create a trust anchor and profile. Attach the IAM role to the profile.
- **E.** Update the launch template. Modify the user data to use the new secret key and token.

**逐项解析**
- **A ✅ 正确**：IAM 角色放入实例配置，供 EC2 获取临时凭证，符合最小权限。
- **B ✅ 正确**：启动模板指定实例配置，使 ASG 启动的所有实例都自动绑定该角色。
- **C ❌ 错误（你的选择）**：IAM 用户长期密钥不会自动轮换，不是临时凭证，多实例共享风险高。
- **D ❌ 错误**：trust anchor 与 profile 是 IAM Roles Anywhere 机制，用于 AWS 外服务器，不适用于 EC2。
- **E ❌ 错误（你的选择）**：将密钥写入用户数据会把长期密钥暴露在启动模板中，不安全。用户选 C、E 均不满足临时凭证要求。

**你为什么错**
- 你选了 **C**：IAM 用户长期密钥不会自动轮换，不是临时凭证，多实例共享风险高。
- 你选了 **E**：将密钥写入用户数据会把长期密钥暴露在启动模板中，不安全。用户选 C、E 均不满足临时凭证要求。

**正确思路**：为 EC2 创建带最小 S3 权限的 IAM 角色并加入实例配置（instance profile），在 ASG 启动模板中指定该实例配置，实例即通过实例元数据自动获得有期限的临时凭证，按最小权限访问 S3。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q233｜正确答案 A、E｜你的答案 A、B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 B**　端点策略先于 API 的 Lambda 授权器检查请求。Bearer token 在这一步仍被当作匿名身份，请求到达授权器之前就被拒绝。
> - **漏选 E**　用 AWS 凭证对请求做 SigV4 签名，端点才能识别调用方的 IAM 身份并与策略中的主体匹配。
>
> AWS 文档　[VPC 端点策略](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-vpc-endpoint-policies.html)

**题干**
A company groups its AWS accounts in OUs in an organization in AWS Organizations. The company has deployed a set of Amazon API Gateway APIs in one of the Organizations accounts. The APIs are bound to the account's VPC and have no existing authentication mechanism. Only principals in a specific OU can have permissions to invoke the APIs.
The company applies the following policy to the API Gateway interface VPC endpoint:
The company also updates the API Gateway resource policies to deny invocations that do not come through the interface VPC endpoint. After the updates, the following error message appears during attempts to use the interface VPC endpoint URL to invoke an API: "User: anonymous is not authorized." Which combination of steps will solve this problem? (Choose two.)

**选项文本**
- **A.** Enable IAM authentication on all API methods by setting AWS JAM as the authorization method.
- **B.** Create a token-based AWS Lambda authorizer that passes the caller's identity in a bearer token.
- **C.** Create a request parameter-based AWS Lambda authorizer that passes the caller's identity in a combination of headers, query string parameters, stage variables, and $cortext variables.
- **D.** Use Amazon Cognito user pools as the authorizer to control access to the API.
- **E.** Verify the identity of the requester by using Signature Version 4 to sign client requests by using AWS credentials.

**逐项解析**
- **A ✅ 正确（你的选择）**：为所有方法启用 IAM 认证（AWS_IAM），让请求携带可验证的 IAM 身份，匹配端点策略。
- **B ❌ 错误（你的选择）**：基于令牌的 Lambda 授权器只在应用层校验 bearer token，端点策略仍视请求为匿名。用户选 B 混淆应用层 token 与 IAM 身份。
- **C ❌ 错误**：请求参数型 Lambda 授权器同样不提供 IAM 身份与 SigV4 签名，端点策略仍不认可。
- **D ❌ 错误**：Cognito 用户池授权器是应用层身份认证，不是 IAM 授权，无法通过端点 IAM 主体校验。
- **E ✅ 正确**：用 AWS 凭证做 SigV4 签名客户端请求，端点可验证调用者 IAM 身份。

**你为什么错**
- 你选了 **B**：基于令牌的 Lambda 授权器只在应用层校验 bearer token，端点策略仍视请求为匿名。用户选 B 混淆应用层 token 与 IAM 身份。

**正确思路**：接口 VPC 端点策略要求调用者具有可校验的 IAM 身份且来自指定 OU。需将 API 方法授权类型设为 AWS_IAM 启用 IAM 认证，并在客户端用 SigV4 以 AWS 凭证签名请求，端点才能识别并授权调用者。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q302｜正确答案 B｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　改用 SQS 作 S3 通知目标并改 Lambda 消费会改动原架构、增加组件与延迟。根因仍是缺 Lambda 资源策略。
> - **应选 B**　为 Lambda 添加允许 S3 调用的资源策略，直接修复事件触发被拒的根因，不引入额外组件。

**题干**
A company configured an Amazon S3 event source for an AWS Lambda function. The company needs the Lambda function to run when a new object is created or an existing object is modified in a specific S3 bucket. The Lambda function will use the S3 bucket name and the S3 object key of the incoming event to read the contents of the new or modified S3 object. The Lambda function will parse the contents and save the parsed contents to an Amazon DynamoDB table.
The Lambda function's execution role has permissions to read from the S3 bucket and to write to the DynamoDB table. During testing, a DevOps engineer discovers that the Lambda function does not run when objects are added to the S3 bucket or when existing objects are modified.
Which solution will resolve these problems?

**选项文本**
- **A.** Create an S3 bucket policy for the S3 bucket that grants the S3 bucket permission to invoke the Lambda function.
- **B.** Create a resource policy for the Lambda function to grant Amazon S3 permission to invoke the Lambda function on the S3 bucket.
- **C.** Configure an Amazon Simple Queue Service (Amazon SQS) queue as an OnFailure destination for the Lambda function. Update the Lambda function to process messages from the SQS queue and the S3 event notifications.
- **D.** Configure an Amazon Simple Queue Service (Amazon SQS) queue as the destination for the S3 bucket event notifications. Update the Lambda function's execution role to have permission to read from the SQS queue. Update the Lambda function to consume messages from the SQS queue.

**逐项解析**
- **A ❌ 错误**：方向反了：应是 Lambda 资源策略授权 S3 调用 Lambda，而非 S3 桶策略授予桶调用 Lambda 的权限。
- **B ✅ 正确**：为 Lambda 添加允许 S3 调用的资源策略，直接修复事件触发被拒的根因，不引入额外组件。
- **C ❌ 错误**：SQS 作 OnFailure 目标只记录调用失败，不能解决 S3 事件从未成功触发函数的问题。
- **D ❌ 错误（你的选择）**：改用 SQS 作 S3 通知目标并改 Lambda 消费会改动原架构、增加组件与延迟；根因仍是缺 Lambda 资源策略。用户选 D。

**你为什么错**
- 你选了 **D**：改用 SQS 作 S3 通知目标并改 Lambda 消费会改动原架构、增加组件与延迟；根因仍是缺 Lambda 资源策略。用户选 D。

**正确思路**：S3 事件直接触发 Lambda 时，除执行角色有 S3/DynamoDB 权限外，还需 Lambda 函数资源策略允许 S3 服务调用该函数（控制台/API 通常自动创建）。缺少该策略导致 S3 调用被拒、函数不运行；创建允许 S3 调用的 Lambda 资源策略即可恢复直接触发。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q319｜正确答案 B｜你的答案 D｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　设置 STS 端点只改变凭证请求发到哪里。它没有把 Pod 的服务账号与 IAM 角色关联起来，不能完成 Pod Identity 授权。
> - **应选 B**　确保节点可达 EKS Auth API 并部署配置 Pod Identity Agent 插件，是 Pod Identity 正常工作的必要前提。

**题干**
A company is using Amazon Elastic Kubernetes Service (Amazon EKS) to run its applications. The EKS cluster is successfully running multiple pods. The company stores the pod images in Amazon Elastic Container Registry (Amazon ECR).
The company needs to configure Pod Identity access for the EKS cluster. The company has already updated the node IAM role by using the permissions for Pod Identity access.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an IAM OpenID Connect (OIDC) provider for the EKS cluster.
- **B.** Ensure that the nodes can reach the EKS Auth API. Add and configure the EKS Pod Identity Agent add-on for the EKS cluster.
- **C.** Create an EKS access entry that uses the API_AND-CONFIG_MAP cluster authentication mode.
- **D.** Configure the AWS Security Token Service (AWS STS) endpoint for the Kubernetes service account that the pods in the EKS cluster use.

**逐项解析**
- **A ❌ 错误**：创建 OIDC provider 是 IRSA（服务账号 IAM 角色）的步骤，不是 Pod Identity 所需。
- **B ✅ 正确**：确保节点可达 EKS Auth API 并部署配置 Pod Identity Agent 插件，是 Pod Identity 正常工作的必要前提。
- **C ❌ 错误**：访问条目用于 IAM 身份认证集群并映射 Kubernetes RBAC，属于集群访问管理，与 Pod 获取 IAM 凭证无关。
- **D ❌ 错误（你的选择）**：为服务账号配置 STS 端点属于 IRSA 机制，与 Pod Identity 不同。用户选 D 混淆了 Pod Identity 与 IRSA。

**你为什么错**
- 你选了 **D**：为服务账号配置 STS 端点属于 IRSA 机制，与 Pod Identity 不同。用户选 D 混淆了 Pod Identity 与 IRSA。

**正确思路**：EKS Pod Identity 依赖 EKS Pod Identity Agent 插件：节点需能访问 EKS Auth API，且集群要安装并配置 EKS Pod Identity Agent add-on；完成后 Pod 才能通过关联 IAM 角色获取临时凭证。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q331｜正确答案 A｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　API Gateway 的公有端点不通过安全组控制入站（安全组作用于 VPC 内 ENI），无法把安全组“加到 API”上。且按 IP 段也不等同于按 VPC ID 限定。
> - **应选 A**　资源策略用 aws:SourceVpc 仅允许指定 VPC ID 访问 API，直接满足“仅特定 VPC 可访问”，是 API Gateway 原生支持的方式。

**题干**
A company has deployed a new REST API by using Amazon API Gateway. The company uses the API to access confidential data. The API must be accessed from only specific VPCs in the company.
Which solution will meet these requirements?

**选项文本**
- **A.** Create and attach a resource policy to the API Gateway API. Configure the resource policy to allow only the specific VPC IDs.
- **B.** Add a security group to the API Gateway API. Configure the inbound rules to allow only the specific VPC IP address ranges.
- **C.** Create and attach an IAM role to the API Gateway API. Configure the IAM role to allow only the specific VPC IDs.
- **D.** Add an ACL to the API Gateway API. Configure the outbound rules to allow only the specific VPC IP address ranges.

**逐项解析**
- **A ✅ 正确**：资源策略用 aws:SourceVpc 仅允许指定 VPC ID 访问 API，直接满足“仅特定 VPC 可访问”，是 API Gateway 原生支持的方式。
- **B ❌ 错误（你的选择）**：错选。API Gateway 的公有端点不通过安全组控制入站（安全组作用于 VPC 内 ENI），无法把安全组“加到 API”上；且按 IP 段也不等同于按 VPC ID 限定。
- **C ❌ 错误**：IAM 角色是授予调用方或服务的身份凭证，不能附加到 API 上限制来源；角色策略也没有按 VPC ID 放行的语义。
- **D ❌ 错误**：API Gateway 没有 S3 式 ACL 机制，且出站规则控制的是离开 API 的流量，而非入站调用来源，方向错误。

**你为什么错**
- 你选了 **B**：错选。API Gateway 的公有端点不通过安全组控制入站（安全组作用于 VPC 内 ENI），无法把安全组“加到 API”上；且按 IP 段也不等同于按 VPC ID 限定。

**正确思路**：API Gateway REST API 的资源策略支持 aws:SourceVpc 条件，可直接按 VPC ID（或 VPC 端点）限定调用来源，在 API 层集中拦截非指定 VPC 的请求。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q356｜正确答案 D｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　Config 托管规则只检测桶是否启用加密并报告/发 SNS 通知，属于发现合规偏差，不能阻止未加密对象上传，不满足“ensure”。
> - **应选 D**　SCP 拒绝 s3:putObject 且条件为加密头不是 aws:kms，挂在组织根覆盖所有账户，从源头上强制 KMS 加密。

**题干**
A company uses an organization in AWS Organizations to manage many AWS accounts. The company has enabled all features for the organization. The company uses AWS CloudFormation StackSets to deploy configurations to the accounts. The company uses AWS Config to monitor an Amazon S3 bucket.
The company needs to ensure that all object uploads to the S3 bucket use AWS Key Management Service (AWS KMS) encryption.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an AWS Config conformance pack that includes the s3-bucket-server-side-encryption-enabled rule. Deploy the conformance pack to the accounts. Configure the rule to target an Amazon Simple Notification Service (Amazon SNS) topic.
- **B.** Create an SCP that includes a deny statement for the s3:createBucket action and a condition statement where s3:x-amz-server-side-encryption is not aws:kms. Attach the SCP to the root of the organization.
- **C.** Create an AWS CloudFormation stack set to enable an AWS CloudTrail trail to capture S3 data events for the organization. In the stack set, create an Amazon EventBridge rule to match S3 PutObject events that do not use AWS KMS encryption. Configure the rule to target an Amazon Simple Notification Service (Amazon SNS) topic.
- **D.** Create an SCP that includes a deny statement for the s3:putObject action and a condition where s3:x- amz-server-side-encryption is not aws:kms. Attach the SCP to the root of the organization.

**逐项解析**
- **A ❌ 错误（你的选择）**：错选。Config 托管规则只检测桶是否启用加密并报告/发 SNS 通知，属于发现合规偏差，不能阻止未加密对象上传，不满足“ensure”。
- **B ❌ 错误**：只拒绝 s3:createBucket，仅阻止新建桶请求，已存在的桶仍可上传未用 KMS 加密的对象，管不住 PutObject。
- **C ❌ 错误**：CloudTrail 数据事件加 EventBridge 通知属于事后发现，延迟且不阻止上传，还需额外采集开销。
- **D ✅ 正确**：SCP 拒绝 s3:putObject 且条件为加密头不是 aws:kms，挂在组织根覆盖所有账户，从源头上强制 KMS 加密。

**你为什么错**
- 你选了 **A**：错选。Config 托管规则只检测桶是否启用加密并报告/发 SNS 通知，属于发现合规偏差，不能阻止未加密对象上传，不满足“ensure”。

**正确思路**：SCP 在组织根附加后作用于组织内所有账户和主体，拒绝未带 s3:x-amz-server-side-encryption=aws:kms 的 s3:PutObject，可在请求时强制所有上传使用 KMS 加密。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q391｜正确答案 A｜你的答案 C｜错因：C 审题/多选条件漏判

> **作答复盘**
> - **错选 C**　让 DevOps 组直接承担 pipeline 角色，等于允许团队绕过流水线自行部署。SCP 又仅排除 DevOps 工程师，而非限定只有 pipeline 角色可改资源，违背核心要求。
> - **应选 A**　组只读 + 工程师独立管理员权限集并可 AssumeRole pipeline 角色 + SCP 仅允许 pipeline 角色改资源，同时满足隔离与应急，运维效率最高。

**题干**
A company manages environments for its application in multiple AWS accounts. Each environment account is in a different OU in AWS Organizations.
A DevOps team is responsible for the application deployment process across the environments. The deployment process uses an AWS CodePipeline pipeline in a Shared Services account. The DevOps team members are in the same user group. The team members have administrative access to all accounts through AWS IAM Identity Center.
A recent deployment problem in the development environment required the DevOps team to perform manual steps. The deployment to the production environment then resulted in an incident that caused the pipeline to fail, which blocked new deployments for several hours.
A DevOps engineer needs to ensure that only the pipeline can perform deployments in the production environment. The DevOps engineer must have access to the environment in case of an emergency.
Which solution will meet these requirements with the MOST operational efficiency?

**选项文本**
- **A.** Update the DevOps group to have the ReadOnlyAccess permission set for the production accounts. Configure the DevOps engineer user with a new permission set that has AdministratorAccess permissions and that allows the user to assume the pipeline role. Add an SCP that denies modification of resources by any entity other than the pipeline role.
- **B.** Create an SCP that denies all write actions for the DevOps team members on the production OU. Configure a new user in IAM Identity Center for the DevOps engineer with a new permission set that has AdministratorAccess permissions. Add an SCP that denies modification of resources by any entity other than the pipeline role.
- **C.** Update the DevOps group to be able to assume the pipeline role for the production accounts. Configure a new user in IAM Identity Center for the DevOps engineer with a new permission set that has AdministratorAccess permissions. Add an SCP that denies modification of resources by any entity other than the DevOps engineer.
- **D.** Create an SCP that denies all write actions for the DevOps team members on the production OU. Use a specific tag to tag the resources that CodePipeline provisions. Add an SCP that denies modification of tagged resources by any entity other than the DevOps engineer.

**逐项解析**
- **A ✅ 正确**：组只读 + 工程师独立管理员权限集并可 AssumeRole pipeline 角色 + SCP 仅允许 pipeline 角色改资源，同时满足隔离与应急，运维效率最高。
- **B ❌ 错误**：SCP 笼统拒绝 DevOps 成员的写操作，会连拥有管理员权限的应急工程师一并限制，且未提供承担 pipeline 角色的应急路径。
- **C ❌ 错误（你的选择）**：错选。让 DevOps 组直接承担 pipeline 角色，等于允许团队绕过流水线自行部署；SCP 又仅排除 DevOps 工程师，而非限定只有 pipeline 角色可改资源，违背核心要求。
- **D ❌ 错误**：依赖为流水线创建的资源打标签来套 SCP，覆盖不全、易被绕过；也未解决 DevOps 组降权与工程师应急模拟角色的问题。

**你为什么错**
- 你选了 **C**：错选。让 DevOps 组直接承担 pipeline 角色，等于允许团队绕过流水线自行部署；SCP 又仅排除 DevOps 工程师，而非限定只有 pipeline 角色可改资源，违背核心要求。

**正确思路**：把 DevOps 组在生产账户降为只读，为工程师单独配置可承担 pipeline 角色的管理员权限集作为应急通道，再用 SCP 拒绝除 pipeline 角色外任何实体修改生产资源，既满足要求又改动最小。

**错因分类（主因）**：C 审题/多选条件漏判

#### Q413｜正确答案 A、B、C｜你的答案 A、D、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 D**　策略附在角色而不是用户上，普通用户没有 AssumeRole 权限，无法承担对应角色，链路的起点缺失。
> - **错选 F**　用 IAM 组按项目组织用户不能实现基于标签的细粒度匹配，组本身也不能作为 AssumeRole 的标签条件对象，仍缺少用户侧 AssumeRole 策略。
> - **漏选 B**　在既有岗位策略中加 StringEquals 比较资源标签与 PrincipalTag，使用户只能访问本项目资源，同时保留开发/数据库管理员的服务边界。
> - **漏选 C**　把允许 AssumeRole 的策略附加到所有 IAM 用户，并以 ResourceTag 与 PrincipalTag 匹配为条件，员工只能承担所属项目与岗位的角色。

**题干**
A company wants to improve its security practices by enforcing least privilege across all projects.
Developers must be able to access Amazon EC2 resources but not Amazon RDS resources. Database administrators must have access only to Amazon RDS resources.
Every employee has a unique IAM user. There are already pre-existing IAM policies for developer and database administrator job functions. All AWS resources are already tagged with appropriate project tags.
All the IAM users are tagged with the appropriate project and job function.
The company must ensure that each employee can access only the project that the employee is working on.
Which solution will meet these requirements? (Choose three.)

**选项文本**
- **A.** For each project, create one IAM role for developers and one IAM role for database administrators. Tag the IAM roles with the corresponding projects and job functions.
- **B.** Modify the pre-existing IAM policies to include a StringEquals ResourceTag condition for projects that match the PrincipalTag value. Attach the modified policies to the IAM roles for each job function.
- **C.** Create an IAM policy that allows users to assume a role when the ResourceTag value matches the PrincipalTag value for project tags and job title tags. Attach the new policy to all IAM users.
- **D.** Create an IAM policy that allows users to assume a role when the ResourceTag value matches the PrincipalTag value for project tags and job title tags. Attach the new policy to the IAM roles for each job function.
- **E.** Tag the pre-existing IAM policies with the appropriate projects and job functions. Attach the modified policies to IAM roles for each job function.
- **F.** For each project, create one IAM group for developers and one IAM group for database administrators. Add the appropriate users to each group so the users can assume their respective IAM roles.

**逐项解析**
- **A ✅ 正确（你的选择）**：按项目和岗位创建角色并打标签，角色成为可被标签条件匹配的权限载体，是后续 ABAC 授权的基础。
- **B ✅ 正确**：在既有岗位策略中加 StringEquals 比较资源标签与 PrincipalTag，使用户只能访问本项目资源，同时保留开发/数据库管理员的服务边界。
- **C ✅ 正确**：把允许 AssumeRole 的策略附加到所有 IAM 用户，并以 ResourceTag 与 PrincipalTag 匹配为条件，员工只能承担所属项目与岗位的角色。
- **D ❌ 错误（你的选择）**：错选。策略附在角色而不是用户上，普通用户没有 AssumeRole 权限，无法承担对应角色，链路的起点缺失。
- **E ❌ 错误**：IAM 策略本身不能打标签，标签只能打在用户、角色或资源上，无法用项目/岗位标签驱动访问控制。
- **F ❌ 错误（你的选择）**：错选。用 IAM 组按项目组织用户不能实现基于标签的细粒度匹配，组本身也不能作为 AssumeRole 的标签条件对象，仍缺少用户侧 AssumeRole 策略。

**你为什么错**
- 你选了 **D**：错选。策略附在角色而不是用户上，普通用户没有 AssumeRole 权限，无法承担对应角色，链路的起点缺失。
- 你选了 **F**：错选。用 IAM 组按项目组织用户不能实现基于标签的细粒度匹配，组本身也不能作为 AssumeRole 的标签条件对象，仍缺少用户侧 AssumeRole 策略。

**正确思路**：为每个项目、每种岗位各建角色并按项目与岗位打标签作为权限载体；修改既有岗位策略加入 ResourceTag 匹配 PrincipalTag 的条件；给所有用户附加条件化 AssumeRole 策略，用户只能承担与自身标签匹配的角色，从而同时满足岗位隔离与项目隔离。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · S3 跨区域复制与多区域接入点（错 6 题）

#### Q35｜正确答案 A｜你的答案 D｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　同区域复制是 S3 桶之间的复制，Storage Gateway 不是 S3 复制目标，无法把直接写入 S3 的变更复制到网关缓存。必须通过 RefreshCache 刷新。
> - **应选 A**　每晚由 EventBridge 定时触发 Lambda 执行 RefreshCache，刷新网关缓存，使第三方直接写入 S3 的对象早晨可见。

**题干**
A company uses AWS Storage Gateway in file gateway mode in front of an Amazon S3 bucket that is used by multiple resources. In the morning when business begins, users do not see the objects processed by a third party the previous evening. When a DevOps engineer looks directly at the S3 bucket, the data is there, but it is missing in Storage Gateway.
Which solution ensures that all the updated third-party files are available in the morning?

**选项文本**
- **A.** Configure a nightly Amazon EventBridge event to invoke an AWS Lambda function to run the RefreshCache command for Storage Gateway.
- **B.** Instruct the third party to put data into the S3 bucket using AWS Transfer for SFTP.
- **C.** Modify Storage Gateway to run in volume gateway mode.
- **D.** Use S3 Same-Region Replication to replicate any changes made directly in the S3 bucket to Storage Gateway.

**逐项解析**
- **A ✅ 正确**：每晚由 EventBridge 定时触发 Lambda 执行 RefreshCache，刷新网关缓存，使第三方直接写入 S3 的对象早晨可见。
- **B ❌ 错误**：SFTP 写入 S3 仍不经过 File Gateway 缓存，对象同样需要刷新缓存才可见，不能解决问题。
- **C ❌ 错误**：Volume Gateway 提供块卷，不提供 S3 桶的文件共享视图，改为卷模式无法满足访问同一 S3 数据的需求。
- **D ❌ 错误（你的选择）**：你选错的选项。同区域复制是 S3 桶之间的复制，Storage Gateway 不是 S3 复制目标，无法把直接写入 S3 的变更复制到网关缓存；必须通过 RefreshCache 刷新。

**你为什么错**
- 你选了 **D**：你选错的选项。同区域复制是 S3 桶之间的复制，Storage Gateway 不是 S3 复制目标，无法把直接写入 S3 的变更复制到网关缓存；必须通过 RefreshCache 刷新。

**正确思路**：File Gateway 对 S3 桶内容有本地缓存，第三方直接写入 S3 的对象不会自动出现在网关缓存中。需调用 Storage Gateway 的 RefreshCache 刷新缓存，可用 EventBridge 每晚定时触发 Lambda 调用 RefreshCache，早晨用户即可看到新文件。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q213｜正确答案 D｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　下载对象再 PutObject 只是手工拷贝，不保留原对象的元数据、标签和复制状态，也不会按复制配置处理版本。在双向复制场景还可能与复制规则冲突，不是原生重试复制。
> - **应选 D**　Lambda 用 S3 Batch Operations 的 Replicate 操作对失败对象原生重试复制，保留元数据与复制状态，由复制失败通知触发，符合要求。

**题干**
A company deploys an application to two AWS Regions. The application creates and stores objects in an Amazon S3 bucket that is in the same Region as the application. Both deployments of the application need to have access to all the objects and their metadata from both Regions. The company has configured two- way replication between the S3 buckets and has enabled S3 Replication metrics on each S3 bucket.
A DevOps engineer needs to implement a solution that retries the replication process if an object fails to replicate.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an Amazon EventBridge rule that listens to S3 event notifications for failed replication events. Create an AWS Lambda function that downloads the failed replication object and then runs a PutObject command for the object to the destination bucket. Configure the EventBridge rule to invoke the Lambda function to handle the object that failed to replicate.
- **B.** Create an Amazon Simple Queue Service (Amazon SQS) queue. Configure S3 event notifications to send failed replication notifications to the SQS queue. Create an AWS Lambda function that downloads the failed replication object and then runs a PutObject command for the object to the destination bucket. Configure the Lambda function to poll the queue for notifications to process.
- **C.** Create an Amazon EventBridge rule that listens to S3 event notifications for failed replications. Create an AWS Lambda function that downloads the failed replication object and then runs a PutObject command for the object to the destination bucket.
- **D.** Create an AWS Lambda function that will use S3 batch operations to retry the replication on the existing object for a failed replication. Configure S3 event notifications to send failed replication notifications to the Lambda function.

**逐项解析**
- **A ❌ 错误（你的选择）**：你选错的选项。下载对象再 PutObject 只是手工拷贝，不保留原对象的元数据、标签和复制状态，也不会按复制配置处理版本；在双向复制场景还可能与复制规则冲突，不是原生重试复制。
- **B ❌ 错误**：同样是下载加 PutObject 的手工复制，且额外引入 SQS 轮询增加复杂度，未解决保留元数据与复制状态的问题。
- **C ❌ 错误**：EventBridge 规则未配置将事件传递给 Lambda 的调用目标，Lambda 不会被触发；且手工 PutObject 复制方式本身也不正确。
- **D ✅ 正确**：Lambda 用 S3 Batch Operations 的 Replicate 操作对失败对象原生重试复制，保留元数据与复制状态，由复制失败通知触发，符合要求。

**你为什么错**
- 你选了 **A**：你选错的选项。下载对象再 PutObject 只是手工拷贝，不保留原对象的元数据、标签和复制状态，也不会按复制配置处理版本；在双向复制场景还可能与复制规则冲突，不是原生重试复制。

**正确思路**：S3 Batch Operations 提供 Replicate 操作，可对已有对象重新执行复制，沿用复制配置并保留对象元数据、标签和复制状态，适合复制失败后重试；用 S3 事件通知把复制失败对象发送给 Lambda，由 Lambda 执行 Batch Operations 复制任务即可。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q219｜正确答案 A、D、F｜你的答案 A、C、D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A、D**　这些选项可以保留。
> - **错选 C**　单向 CRR 规则只复制规则启用后的新对象，不覆盖源桶已有对象，也无法实现双向故障切换，缺少已有对象复制且方向不对。
> - **漏选 F**　用 S3 Batch Operations 复制操作把源桶已有对象批量复制到目标桶，覆盖存量对象，无需自写同步脚本。

**题干**
A company deploys an application in two AWS Regions. The application currently uses an Amazon S3 bucket in the primary Region to store data.
A DevOps engineer needs to ensure that the application is highly available in both Regions. The DevOps engineer has created a new S3 bucket in the secondary Region. All existing and new objects must be in both S3 buckets. The application must fail over between the Regions with no data loss.
Which combination of steps will meet these requirements with the MOST operational efficiency? (Choose three.)

**选项文本**
- **A.** Create a new IAM role that allows the Amazon S3 and S3 Batch Operations service principals to assume the role that has the necessary permissions for S3 replication.
- **B.** Create a new IAM role that allows the AWS Batch service principal to assume the role that has the necessary permissions for S3 replication.
- **C.** Create an S3 Cross-Region Replication (CRR) rule on the source S3 bucket. Configure the rule to use the IAM role for Amazon S3 to replicate to the target S3 bucket.
- **D.** Create a two-way replication rule on the source S3 bucket. Configure the rule to use the IAM role for Amazon S3 to replicate to the target S3 bucket.
- **E.** Create an AWS Batch job that has an AWS Fargate orchestration type. Configure the job to use the IAM role for AWS Batch. Specify a Bash command to use the AWS CLI to synchronize the contents of the source S3 bucket and the target S3 bucket
- **F.** Create an operation in S3 Batch Operations to replicate the contents of the source S3 bucket to the target S3 bucket. Configure the operation to use the IAM role for Amazon S3.

**逐项解析**
- **A ✅ 正确（你的选择）**：创建信任 Amazon S3 与 S3 Batch Operations 服务主体并具备复制权限的 IAM 角色，供复制规则和批处理复制任务使用。
- **B ❌ 错误**：复制由 Amazon S3 服务（及 S3 Batch Operations 服务）执行，不是 AWS Batch 服务主体，角色信任关系错误。
- **C ❌ 错误（你的选择）**：你选错的选项。单向 CRR 规则只复制规则启用后的新对象，不覆盖源桶已有对象，也无法实现双向故障切换，缺少已有对象复制且方向不对。
- **D ✅ 正确（你的选择）**：在源桶配置使用该 IAM 角色的双向复制规则，可双向复制新对象，支持两个区域互相故障切换。
- **E ❌ 错误**：AWS Batch 用 CLI sync 不是 S3 原生复制，无法保留复制元数据、实时性差、运维开销大，也不支持双向同步。
- **F ✅ 正确**：用 S3 Batch Operations 复制操作把源桶已有对象批量复制到目标桶，覆盖存量对象，无需自写同步脚本。

**你为什么错**
- 你选了 **C**：你选错的选项。单向 CRR 规则只复制规则启用后的新对象，不覆盖源桶已有对象，也无法实现双向故障切换，缺少已有对象复制且方向不对。

**正确思路**：需要已有和新对象都在两个桶中、支持双向故障切换且运维最省：创建允许 S3 和 S3 Batch Operations 服务主体代入的 IAM 角色（A）；在源桶配置双向复制规则（D）处理新对象；用 S3 Batch Operations 的复制操作（F）把已有对象复制到目标桶，均使用该角色。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q272｜正确答案 A、B、C｜你的答案 B、D、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 B**　这些选项可以保留。
> - **错选 D**　S3 Transfer Acceleration 只加速客户端上传下载，不控制复制时限，也不能实现区域故障切换。
> - **错选 F**　UpdateRoutingControlStates 是 Route 53 ARC 的 API，用于操作路由控制，不适用于 MRAP 的桶路由。
> - **漏选 A**　S3 RTC 为复制提供 15 分钟内完成的服务等级目标，直接满足复制时限要求。
> - **漏选 C**　SubmitMultiRegionAccessPointRoutes 可更新 MRAP 路由，把流量切到另一区域的桶，无需改应用或改 DNS。

**题干**
A company runs an application that uses an Amazon S3 bucket to store images. A DevOps engineer needs to implement a multi-Region strategy for the objects that are stored in the S3 bucket. The company needs to be able to fail over to an S3 bucket in another AWS Region. When an image is added to either S3 bucket, the image must be replicated to the other S3 bucket within 15 minutes.
The DevOps engineer enables two-way replication between the S3 buckets.
Which combination of steps should the DevOps engineer take next to meet the requirements? (Choose three.)

**选项文本**
- **A.** Enable S3 Replication Time Control (S3 RTC) on each replication rule.
- **B.** Create an S3 Multi-Region Access Point in an active-passive configuration.
- **C.** Call the SubmitMultiRegionAccessPointRoutes operation in the AWS API when the company needs to fail over to the S3 bucket in the other Region.
- **D.** Enable S3 Transfer Acceleration on both S3 buckets.
- **E.** Configure a routing control in Amazon Route 53 Recovery Controller. Add the S3 buckets in an active- passive configuration.
- **F.** Call the UpdateRoutingControlStates operation in the AWS API when the company needs to fail over to the S3 bucket in the other Region.

**逐项解析**
- **A ✅ 正确**：S3 RTC 为复制提供 15 分钟内完成的服务等级目标，直接满足复制时限要求。
- **B ✅ 正确（你的选择）**：多区域接入点把一个全局端点映射到两个区域的桶，主备配置便于集中做故障切换。
- **C ✅ 正确**：SubmitMultiRegionAccessPointRoutes 可更新 MRAP 路由，把流量切到另一区域的桶，无需改应用或改 DNS。
- **D ❌ 错误（你的选择）**：S3 Transfer Acceleration 只加速客户端上传下载，不控制复制时限，也不能实现区域故障切换；用户误选。
- **E ❌ 错误**：Route 53 ARC 的路由控制面向可用区或终端节点的流量切换，不能直接把 S3 桶作为故障切换终点，配置也更复杂。
- **F ❌ 错误（你的选择）**：UpdateRoutingControlStates 是 Route 53 ARC 的 API，用于操作路由控制，不适用于 MRAP 的桶路由；用户误选。

**你为什么错**
- 你选了 **D**：S3 Transfer Acceleration 只加速客户端上传下载，不控制复制时限，也不能实现区域故障切换；用户误选。
- 你选了 **F**：UpdateRoutingControlStates 是 Route 53 ARC 的 API，用于操作路由控制，不适用于 MRAP 的桶路由；用户误选。

**正确思路**：要在两个桶间 15 分钟内双向复制并提供跨区域故障切换入口，需要：复制规则启用 S3 RTC 获得 15 分钟复制 SLA；用主备模式的 S3 多区域接入点提供单一全局端点；通过 SubmitMultiRegionAccessPointRoutes API 把路由切到另一区域。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q400｜正确答案 A、C、E｜你的答案 C、E、F｜错因：D 场景目标/优化词误判

> **作答复盘**
> - **已选对 C、E**　这些选项可以保留。
> - **错选 F**　重新部署镜像需要自行维护两地同步，故障转移路由还会让备区在正常时不分担流量。与镜像复制和按延迟路由相比，额外操作更多。
> - **漏选 A**　ECR 复制复用镜像更省改动，延迟路由把用户导向较低延迟区域，符合高可用且配置最少的要求。

**题干**
A company uses a CI/CD pipeline to deploy its workload in the ap-southeast-2 Region. The company receives images through a Network Load Balancer (NLB) and processes the images in AWS Fargate tasks on an Amazon Elastic Container Service (Amazon ECS) cluster.
An Amazon Elastic Container Registry (Amazon ECR) repository stores the images as Docker images.
The company uses Amazon Route 53 to configure DNS. The company saves the images in an Amazon S3 bucket and saves the metadata from the images in an Amazon DynamoDB table.
The company wants to expand the workload to a second Region. A DevOps engineer needs to build a highly available and resilient design to expand the workload to the eu-west-2 Region.
Which combination of steps will meet these requirements with the FEWEST configuration changes?
(Choose three.)

**选项文本**
- **A.** Configure ECR replication to eu-west-2 on the repository. Configure an NLB in eu-west-2 that resolves to Fargate tasks in an ECS cluster in eu-west-2. Configure a latency routing policy in Route 53 for the two workloads.
- **B.** Configure the DynamoDB table as a global table with a replica in eu-west-2. Configure the Fargate tasks to interact with the DynamoDB table in ap-southeast-2.
- **C.** Configure the DynamoDB table as a global table with a replica in eu-west-2. Configure the Fargate tasks to interact with the DynamoDB table in the same Region that the tasks run in.
- **D.** Configure a new S3 bucket in eu-west-2. Configure data replication between the S3 bucket in ap- southeast-2 and the S3 bucket in eu-west-2. Configure the Fargate tasks to use the S3 bucket in the same Region that the tasks run in to perform S3 PUT operations and GET operations.
- **E.** Configure an S3 Multi-Region Access Point for the S3 bucket in ap-southeast-2 and a new S3 bucket in eu-west-2. Configure two-way replication on the S3 buckets. Configure the workloads to use the Multi- Region Access Point for S3 PUT operations and GET operations.
- **F.** Configure the CI/CD pipeline to deploy ECR images to both Regions. Configure an NLB in eu-west-2 that resolves to Fargate tasks in an ECS cluster in eu-west-2. Configure a failover routing policy in Route 53 for the two workloads.

**逐项解析**
- **A ✅ 正确**：ECR 复制复用镜像更省改动，延迟路由把用户导向较低延迟区域，符合高可用且配置最少的要求。
- **B ❌ 错误**：跨区域访问 ap-southeast-2 的 DynamoDB 增加延迟，且区域故障时无法本地读写，不符合弹性设计要求。
- **C ✅ 正确（你的选择）**：DynamoDB 全局表自动复制到 eu-west-2，任务访问本区域副本可降低延迟并在区域故障时继续工作。
- **D ❌ 错误**：需在两个桶间配置复制并让应用按所在区域选择桶，应用配置改动较多，不如 MRAP 统一端点简洁。
- **E ✅ 正确（你的选择）**：多区域接入点加双向复制为应用提供单一端点，读写自动就近路由，配置改动最少。
- **F ❌ 错误（你的选择）**：把镜像重新部署到两区域而非 ECR 复制改动更多，且故障转移路由是主备模式，主区正常时备区闲置，不如延迟路由体现高可用弹性；用户误选。

**你为什么错**
- 你选了 **F**：把镜像重新部署到两区域而非 ECR 复制改动更多，且故障转移路由是主备模式，主区正常时备区闲置，不如延迟路由体现高可用弹性；用户误选。

**正确思路**：要求最少配置改动扩展到第二区域：ECR 配置跨区域复制并在 eu-west-2 部署 NLB 与 ECS Fargate，Route 53 用延迟路由实现跨区流量分发；DynamoDB 配为全局表并让任务访问本区域副本；S3 用多区域接入点加双向复制，应用无需改桶地址。

**错因分类（主因）**：D 场景目标/优化词误判

#### Q404｜正确答案 A、B、C｜你的答案 A、C、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A、C**　这些选项可以保留。
> - **错选 F**　用 Route 53 ARC 迁移流量涉及 DNS 与健康检查协调，不能直接切换 S3 桶路由，运维效率低。正确 API 是 SubmitMultiRegionAccessPointRoutes。
> - **漏选 B**　主备模式的多区域接入点提供单一全局端点，集中管理两个区域的桶。

**题干**
A company runs an application that uses an Amazon S3 bucket to store images. A DevOps engineer needs to implement a multi-Region disaster recover (DR) strategy for the S3 objects. The DevOps engineer enables two-way replication between the S3 buckets.
The company must be able to fail over to a second S3 bucket that is in a second AWS Region. When an image is added to either S3 bucket, the image must be replicated to the other S3 bucket within 15 minutes.
Which combination of steps will meet these requirements in the MOST operationally efficient way?
(Choose three.)

**选项文本**
- **A.** Enable S3 Replication Time Control (S3 RTC) for each replication rule used in the configuration.
- **B.** Create an S3 Multi-Region Access Point in an active-passive configuration.
- **C.** Call the SubmitMultiRegionAccessPointRoutes operation in the Amazon S3 API when the company needs to fail over to the S3 bucket in the second Region.
- **D.** Enable S3 Transfer Acceleration on both S3 buckets.
- **E.** Configure a routing control in Amazon Route 53 Application Recovery Controller. Add both S3 buckets in an active-passive configuration.
- **F.** Use an Amazon Route 53 Application Recovery Controller to shift traffic from the primary bucket to the failover bucket in the second Region.

**逐项解析**
- **A ✅ 正确（你的选择）**：S3 RTC 提供 15 分钟内复制完成的 SLA，满足时限要求。
- **B ✅ 正确**：主备模式的多区域接入点提供单一全局端点，集中管理两个区域的桶。
- **C ✅ 正确（你的选择）**：调用 SubmitMultiRegionAccessPointRoutes 更新 MRAP 路由即可切到第二区域的桶，运维最简单。
- **D ❌ 错误**：Transfer Acceleration 只加速传输，不保证复制时限，也不提供故障切换能力。
- **E ❌ 错误**：Route 53 ARC 路由控制不能直接把 S3 桶作为端点，需额外配置 DNS 与健康检查，运维更复杂。
- **F ❌ 错误（你的选择）**：用 Route 53 ARC 迁移流量涉及 DNS 与健康检查协调，不能直接切换 S3 桶路由，运维效率低；正确 API 是 SubmitMultiRegionAccessPointRoutes；用户误选。

**你为什么错**
- 你选了 **F**：用 Route 53 ARC 迁移流量涉及 DNS 与健康检查协调，不能直接切换 S3 桶路由，运维效率低；正确 API 是 SubmitMultiRegionAccessPointRoutes；用户误选。

**正确思路**：以最省运维的方式实现 15 分钟内双向复制与主备切换：复制规则启用 S3 RTC；使用主备模式的 S3 多区域接入点；故障时调用 SubmitMultiRegionAccessPointRoutes 切换 MRAP 路由。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · CodeDeploy 部署与生命周期钩子（错 5 题）

#### Q46｜正确答案 D｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　CodeDeploy 部署组不负责单元测试，测试应由 CodeBuild 完成，仅靠部署组无法实现功能迁移。
> - **应选 D**　CodePipeline 触发 CodeBuild 测试，CodeDeploy 用 appspec 钩子重启服务、files 更新权限，部署组关联 ALB 自动处理注册。

**题干**
A company wants to use AWS development tools to replace its current bash deployment scripts. The company currently deploys a LAMP application to a group of Amazon EC2 instances behind an Application Load Balancer (ALB). During the deployments, the company unit tests the committed application, stops and starts services, unregisters and re-registers instances with the load balancer, and updates file permissions. The company wants to maintain the same deployment functionality through the shift to using AWS services.
Which solution will meet these requirements?

**选项文本**
- **A.** Use AWS CodeBuild to test the application. Use bash scripts invoked by AWS CodeDeploy's appspec.yml file to restart services, and deregister and register instances with the ALB. Use the appspec.yml file to update file permissions without a custom script.
- **B.** Use AWS CodePipeline to move the application from the AWS CodeCommit repository to AWS CodeDeploy. Use CodeDeploy's deployment group to test the application, unregister and re-register instances with the ALB. and restart services. Use the appspec.yml file to update file permissions without a custom script.
- **C.** Use AWS CodePipeline to move the application source code from the AWS CodeCommit repository to AWS CodeDeploy. Use CodeDeploy to test the application. Use CodeDeploy's appspec.yml file to restart services and update permissions without a custom script. Use AWS CodeBuild to unregister and re-register instances with the ALB.
- **D.** Use AWS CodePipeline to trigger AWS CodeBuild to test the application. Use bash scripts invoked by AWS CodeDeploy's appspec.yml file to restart services. Unregister and re-register the instances in the AWS CodeDeploy deployment group with the ALB. Update the appspec.yml file to update file permissions without a custom script.

**逐项解析**
- **A ❌ 错误**：错误。未用 CodePipeline 串联提交、构建测试与部署；且手工脚本注销/注册 ALB 多余，部署组关联 ALB 即可自动处理。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：CodeDeploy 部署组不负责单元测试，测试应由 CodeBuild 完成，仅靠部署组无法实现功能迁移。
- **C ❌ 错误**：错误。CodeBuild 不能注销/注册实例到 ALB，这不是它的职责；测试交给 CodeDeploy 也不对。
- **D ✅ 正确**：正确。CodePipeline 触发 CodeBuild 测试，CodeDeploy 用 appspec 钩子重启服务、files 更新权限，部署组关联 ALB 自动处理注册。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：CodeDeploy 部署组不负责单元测试，测试应由 CodeBuild 完成，仅靠部署组无法实现功能迁移。

**正确思路**：CodePipeline 编排，CodeBuild 执行单元测试；CodeDeploy 通过 appspec.yml 钩子脚本重启服务，通过 files 节的 permissions 更新文件权限；部署组关联 ALB 后由 CodeDeploy 自动注销和重新注册实例。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q77｜正确答案 C｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　同一部署组可以覆盖多个伸缩组，但把所有实例放进同一部署组，没有分别定义每个 ALB 与其专属实例组的部署关系，也没有独立的并行动作。
> - **应选 C**　每对 ALB 和伸缩组使用独立部署组，共用应用和流水线。让这些部署动作以相同顺序号并行运行，就能同时发布又保留各自的目标范围。
>
> AWS 文档　[部署组与负载均衡器](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployment-groups-create-load-balancer.html)

**题干**
A DevOps engineer is architecting a continuous development strategy for a company’s software as a service (SaaS) web application running on AWS. For application and security reasons, users subscribing to this application are distributed across multiple Application Load Balancers (ALBs), each of which has a dedicated Auto Scaling group and fleet of Amazon EC2 instances. The application does not require a build stage, and when it is committed to AWS CodeCommit, the application must trigger a simultaneous deployment to all ALBs, Auto Scaling groups, and EC2 fleets.
Which architecture will meet these requirements with the LEAST amount of configuration?

**选项文本**
- **A.** Create a single AWS CodePipeline pipeline that deploys the application in parallel using unique AWS CodeDeploy applications and deployment groups created for each ALB-Auto Scaling group pair.
- **B.** Create a single AWS CodePipeline pipeline that deploys the application using a single AWS CodeDeploy application and single deployment group.
- **C.** Create a single AWS CodePipeline pipeline that deploys the application in parallel using a single AWS CodeDeploy application and unique deployment group for each ALB-Auto Scaling group pair.
- **D.** Create an AWS CodePipeline pipeline for each ALB-Auto Scaling group pair that deploys the application using an AWS CodeDeploy application and deployment group created for the same ALB- Auto Scaling group pair.

**逐项解析**
- **A ❌ 错误**：错误。为每个 ALB-ASG 对单建 CodeDeploy 应用是多余配置，应用可复用，只需多个部署组。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：单个部署组只能关联一个 ASG/负载均衡目标，无法覆盖多个 ALB-ASG 对。
- **C ✅ 正确**：正确。单应用多部署组是资源复用的最少配置，单流水线并行动作可同时触发全部部署组。
- **D ❌ 错误**：错误。每对建一条流水线配置重复、维护成本高，也不符合用单条流水线同时触发的需求。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：单个部署组只能关联一个 ASG/负载均衡目标，无法覆盖多个 ALB-ASG 对。

**正确思路**：一个 CodeDeploy 应用可包含多个部署组，为每个 ALB-ASG 对建独立部署组；单条 CodePipeline 用并行动作同时部署所有部署组，配置最少且满足同时部署。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q83｜正确答案 A、D｜你的答案 B、C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　如果发起人无权创建部署，请求会在调用 API 时就被拒绝。题中已经产生了部署记录，而且实例上的生命周期事件全部是 Skipped，故障发生在后面的执行环节。
> - **错选 C**　EC2 实例通过伸缩组或标签进入部署组，无需逐台向 CodeDeploy 端点注册。题中实例已在部署组内，选错目标解释不了这些实例的所有步骤都被跳过。
> - **漏选 A**　实例无法访问 CodeDeploy 端点时，代理收不到部署指令，生命周期脚本根本没有开始执行，所以全部显示 Skipped。
> - **漏选 D**　代理用实例配置文件里的角色权限获取部署所需的资源。缺少合适的角色时，即使部署请求已受理，实例也无法完成部署准备。
>
> AWS 文档　[排查部署失败](https://docs.aws.amazon.com/codedeploy/latest/userguide/troubleshooting-deployments.html)

**题干**
A DevOps engineer is deploying a new version of a company’s application in an AWS CodeDeploy deployment group associated with its Amazon EC2 instances. After some time, the deployment fails. The engineer realizes that all the events associated with the specific deployment ID are in a Skipped status, and code was not deployed in the instances associated with the deployment group.
What are valid reasons for this failure? (Choose two.)

**选项文本**
- **A.** The networking configuration does not allow the EC2 instances to reach the internet via a NAT gateway or internet gateway, and the CodeDeploy endpoint cannot be reached.
- **B.** The IAM user who triggered the application deployment does not have permission to interact with the CodeDeploy endpoint.
- **C.** The target EC2 instances were not properly registered with the CodeDeploy endpoint.
- **D.** An instance profile with proper permissions was not attached to the target EC2 instances.
- **E.** The appspec.yml file was not included in the application revision.

**逐项解析**
- **A ✅ 正确**：正确。实例无法经 NAT/IGW 或 VPC 端点访问 CodeDeploy 端点，代理无法通信，事件全部跳过。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：用户权限不足会在创建或触发部署调用 API 时就失败，不会生成 Skipped 事件。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：实例按标签关联到部署组，未关联的实例不会出现在部署事件中，并非全部 Skipped 的成因。
- **D ✅ 正确**：正确。实例配置文件缺少 CodeDeploy 所需权限时，代理无法拉取部署指令，事件被跳过。
- **E ❌ 错误**：错误。缺少 appspec.yml 会在部署校验阶段报错失败，而不是所有事件 Skipped。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：用户权限不足会在创建或触发部署调用 API 时就失败，不会生成 Skipped 事件。
- 你选了 **C**：错误。用户选的 C：实例按标签关联到部署组，未关联的实例不会出现在部署事件中，并非全部 Skipped 的成因。

**正确思路**：所有事件 Skipped 表示实例未真正执行生命周期钩子：实例无法访问 CodeDeploy 端点（缺少 NAT/IGW 或 VPC 端点）或实例配置文件缺少所需 IAM 权限时，部署会被跳过。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q155｜正确答案 B｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　Beanstalk 滚动部署和增强健康关注实例健康状况，不提供基于 CPU 告警阈值的自动回滚，还需迁移应用平台。
> - **应选 B**　OneAtATime 逐台部署，CPU 告警关联部署组并开启告警回滚，满足监控和自动回滚。

**题干**
A company has a mission-critical application on AWS that uses automatic scaling. The company wants the deployment lifecycle to meet the following parameters:
The application must be deployed one instance at a time to ensure the remaining fleet continues to serve traffic.
The application is CPU intensive and must be closely monitored.
The deployment must automatically roll back if the CPU utilization of the deployment instance exceeds 85%.
Which solution will meet these requirements?

**选项文本**
- **A.** Use AWS CloudFormation to create an AWS Step Functions state machine and Auto Scaling lifecycle hooks to move to one instance at a time into a wait state. Use AWS Systems Manager automation to deploy the update to each instance and move it back into the Auto Scaling group using the heartbeat timeout.
- **B.** Use AWS CodeDeploy with Amazon EC2 Auto Scaling Configure an alarm tied to the CPU utilization metric. Use the CodeDeployDefault OneAtAtime configuration as a deployment strategy. Configure automatic rollbacks within the deployment group to roll back the deployment if the alarm thresholds are breached.
- **C.** Use AWS Elastic Beanstalk for load balancing and AWS Auto Scaling. Configure an alarm tied to the CPU utilization metric. Configure rolling deployments with a fixed batch size of one instance. Enable enhanced health to monitor the status of the deployment and roll back based on the alarm previously created.
- **D.** Use AWS Systems Manager to perform a blue/green deployment with Amazon EC2 Auto Scaling. Configure an alarm tied to the CPU utilization metric. Deploy updates one at a time. Configure automatic rollbacks within the Auto Scaling group to roll back the deployment if the alarm thresholds are breached.

**逐项解析**
- **A ❌ 错误**：错误。用 Step Functions、ASG 生命周期钩子和 SSM 自建编排复杂，且没有基于 CPU 告警的自动回滚机制。
- **B ✅ 正确**：正确。OneAtATime 逐台部署，CPU 告警关联部署组并开启告警回滚，满足监控和自动回滚。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：Beanstalk 滚动部署和增强健康关注实例健康状况，不提供基于 CPU 告警阈值的自动回滚，还需迁移应用平台。
- **D ❌ 错误**：错误。Systems Manager 不是蓝绿部署编排服务，Auto Scaling 组本身也不提供基于告警的部署回滚。

**你为什么错**
- 你选了 **C**：错误。用户选的 C：Beanstalk 滚动部署和增强健康关注实例健康状况，不提供基于 CPU 告警阈值的自动回滚，还需迁移应用平台。

**正确思路**：CodeDeploy 与 EC2 Auto Scaling 集成，用 OneAtATime 一次更新一台；将 CPU 利用率 CloudWatch 告警绑定部署组并启用告警触发自动回滚，超过 85% 即回滚。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q204｜正确答案 A｜你的答案 C｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　新增 Department=Marketing 组并与原组取 AND，只会部署到有 Marketing 标签的实例（包括新实例），反而误部署。
> - **应选 A**　拆成两个标签组后需同时满足 Environment=Production 和 Name=ApplicationA，新实例不满足 Name 条件被排除。

**题干**
A company has an AWS CodeDeploy application. The application has a deployment group that uses a single tag group to identify instances for the deployment of ApplicationA. The single tag group configuration identifies instances that have Environment=Production and Name=ApplicationA tags for the deployment of ApplicationA.
The company launches an additional Amazon EC2 instance with Department=Marketing, Environment=Production, and Name=ApplicationB tags. On the next CodeDeploy deployment of Application, the additional instance has ApplicationA installed on it. A DevOps engineer needs to configure the existing deployment group to prevent ApplicationA from being installed on the additional instance.
Which solution will meet these requirements?

**选项文本**
- **A.** Change the current single tag group to include only the Environment=Production tag. Add another single tag group that includes only the Name=ApplicationA tag.
- **B.** Change the current single tag group to include the Department=Marketing, Environment=production, and Name=ApplicationA tags.
- **C.** Add another single tag group that includes only the Department=Marketing tag. Keep the Environment=Production and Name=ApplicationA tags with the current single tag group.
- **D.** Change the current single tag group to include only the Environment=Production tag. Add another single tag group that includes only the Department=Marketing tag.

**逐项解析**
- **A ✅ 正确**：正确。拆成两个标签组后需同时满足 Environment=Production 和 Name=ApplicationA，新实例不满足 Name 条件被排除。
- **B ❌ 错误**：错误。标签放在同一组内仍是 OR 关系，Department=Marketing 等任一项命中就会包含该实例，且 production 大小写也不匹配。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：新增 Department=Marketing 组并与原组取 AND，只会部署到有 Marketing 标签的实例（包括新实例），反而误部署。
- **D ❌ 错误**：错误。Environment=Production 与 Department=Marketing 取 AND 会要求实例带 Marketing 标签，原有 ApplicationA 实例无此标签将不再被部署。

**你为什么错**
- 你选了 **C**：错误。用户选的 C：新增 Department=Marketing 组并与原组取 AND，只会部署到有 Marketing 标签的实例（包括新实例），反而误部署。

**正确思路**：CodeDeploy 同一标签组内多个标签是“或”，跨标签组之间是“与”。原单组 Environment=Production 或 Name=ApplicationA 会命中新实例；拆成两组分别要求两者即实现 AND，排除 Name=ApplicationB 的实例。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · CodePipeline 流水线编排（错 5 题）

#### Q90｜正确答案 A｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　CodePipeline 没有 API Gateway 导出 SDK 的原生集成，也没有可通过 S3 动作调用 CloudFront 失效的集成。
> - **应选 A**　Lambda 封装拉取 SDK、上传 S3 和 CloudFront 缓存失效，作为部署后动作保证新 SDK 自动可用。

**题干**
A company deploys updates to its Amazon API Gateway API several times a week by using an AWS CodePipeline pipeline. As part of the update process, the company exports the JavaScript SDK for the API from the API Gateway console and uploads the SDK to an Amazon S3 bucket.
The company has configured an Amazon CloudFront distribution that uses the S3 bucket as an origin.
Web clients then download the SDK by using the CloudFront distribution’s endpoint. A DevOps engineer needs to implement a solution to make the new SDK available automatically during new API deployments.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a CodePipeline action immediately after the deployment stage of the API. Configure the action to invoke an AWS Lambda function. Configure the Lambda function to download the SDK from API Gateway, upload the SDK to the S3 bucket, and create a CloudFront invalidation for the SDK path.
- **B.** Create a CodePipeline action immediately after the deployment stage of the API. Configure the action to use the CodePipeline integration with API Gateway to export the SDK to Amazon S3. Create another action that uses the CodePipeline integration with Amazon S3 to invalidate the cache for the SDK path.
- **C.** Create an Amazon EventBridge rule that reacts to UpdateStage events from aws.apigateway. Configure the rule to invoke an AWS Lambda function to download the SDK from API Gateway, upload the SDK to the S3 bucket, and call the CloudFront API to create an invalidation for the SDK path.
- **D.** Create an Amazon EventBridge rule that reacts to CreateDeployment events from aws.apigateway. Configure the rule to invoke an AWS Lambda function to download the SDK from API Gateway, upload the SDK to the S3 bucket, and call the S3 API to invalidate the cache for the SDK path.

**逐项解析**
- **A ✅ 正确**：正确。Lambda 封装拉取 SDK、上传 S3 和 CloudFront 缓存失效，作为部署后动作保证新 SDK 自动可用。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：CodePipeline 没有 API Gateway 导出 SDK 的原生集成，也没有可通过 S3 动作调用 CloudFront 失效的集成。
- **C ❌ 错误**：错误。UpdateStage 是阶段配置更新事件，与 API 部署无关，也不保证在流水线部署后执行。
- **D ❌ 错误**：错误。S3 API 不能失效 CloudFront 缓存，必须调用 CloudFront CreateInvalidation；CreateDeployment 事件也未覆盖完整发布流程。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：CodePipeline 没有 API Gateway 导出 SDK 的原生集成，也没有可通过 S3 动作调用 CloudFront 失效的集成。

**正确思路**：CodePipeline 不支持原生导出 API Gateway SDK 或调用 CloudFront 失效；在 API 部署阶段后增加 Lambda 动作，下载 SDK、上传 S3 并调用 CloudFront 创建失效，可自动完成。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q94｜正确答案 C｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　单个 CodeBuild 内多进程并行无法让流水线中五个串行动作并行，需在流水线层面并行。
> - **应选 C**　相同阶段和相同 runOrder 的动作并行执行，各 Lambda 独立互不依赖，适合并行加速。

**题干**
A business has an application that consists of five independent AWS Lambda functions.
The DevOps engineer has built a CI/CD pipeline using AWS CodePipeline and AWS CodeBuild that builds, tests, packages, and deploys each Lambda function in sequence. The pipeline uses an Amazon EventBridge rule to ensure the pipeline starts as quickly as possible after a change is made to the application source code.
After working with the pipeline for a few months, the DevOps engineer has noticed the pipeline takes too long to complete.
What should the DevOps engineer implement to BEST improve the speed of the pipeline?

**选项文本**
- **A.** Modify the CodeBuild projects within the pipeline to use a compute type with more available network throughput.
- **B.** Create a custom CodeBuild execution environment that includes a symmetric multiprocessing configuration to run the builds in parallel.
- **C.** Modify the CodePipeline configuration to run actions for each Lambda function in parallel by specifying the same runOrder.
- **D.** Modify each CodeBuild project to run within a VPC and use dedicated instances to increase throughput.

**逐项解析**
- **A ❌ 错误**：错误。增加网络吞吐不能解决五个函数串行执行的结构性耗时瓶颈。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：单个 CodeBuild 内多进程并行无法让流水线中五个串行动作并行，需在流水线层面并行。
- **C ✅ 正确**：正确。相同阶段和相同 runOrder 的动作并行执行，各 Lambda 独立互不依赖，适合并行加速。
- **D ❌ 错误**：错误。把 CodeBuild 放进 VPC 使用专用实例不是加速手段，反而可能增加网络延迟和成本。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：单个 CodeBuild 内多进程并行无法让流水线中五个串行动作并行，需在流水线层面并行。

**正确思路**：五个函数相互独立；CodePipeline 同一阶段中 runOrder 相同的动作并行执行，把各函数的构建测试部署动作设为相同 runOrder 即可并行，显著缩短总时长。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q276｜正确答案 A、D、E｜你的答案 B、D、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 D、E**　这些选项可以保留。
> - **错选 B**　CodeDeploy 也能部署，但需要额外维护应用、部署组以及 AppSpec 等文件。题目要求尽量少的配置，增加这层部署管理没有解决新的需求。
> - **漏选 A**　CodePipeline 的 Amazon ECS 动作提供程序直接更新 ECS 服务，管理开销最低，无需 CodeDeploy 额外配置。

**题干**
A DevOps engineer needs to implement integration tests into an existing AWS CodePipeline CI/CD workflow for an Amazon Elastic Container Service (Amazon ECS) service. The CI/CD workflow retrieves new application code from an AWS CodeCommit repository and builds a container image. The CI/CD workflow then uploads the container image to Amazon Elastic Container Registry (Amazon ECR) with a new image tag version.
The integration tests must ensure that new versions of the service endpoint are reachable and that various API methods return successful response data. The DevOps engineer has already created an ECS cluster to test the service.
Which combination of steps will meet these requirements with the LEAST management overhead?
(Choose three.)

**选项文本**
- **A.** Add a deploy stage to the pipeline. Configure Amazon ECS as the action provider.
- **B.** Add a deploy stage to the pipeline. Configure AWS CodeDeploy as the action provider.
- **C.** Add an appspec.yml file to the CodeCommit repository.
- **D.** Update the image build pipeline stage to output an imagedefinitions.json file that references the new image tag.
- **E.** Create an AWS Lambda function that runs connectivity checks and API calls against the service. Integrate the Lambda function with CodePipeline by using a Lambda action stage.
- **F.** Write a script that runs integration tests against the service. Upload the script to an Amazon S3 bucket. Integrate the script in the S3 bucket with CodePipeline by using an S3 action stage.

**逐项解析**
- **A ✅ 正确**：正确。CodePipeline 的 Amazon ECS 动作提供程序直接更新 ECS 服务，管理开销最低，无需 CodeDeploy 额外配置。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：CodeDeploy 需额外编写 appspec.yml、配置部署组和任务定义，管理开销更高，非最简方案。
- **C ❌ 错误**：错误。appspec.yml 是 CodeDeploy 的部署规范，选用原生 ECS 动作无需它。
- **D ✅ 正确（你的选择）**：正确。ECS 部署动作依赖 imagedefinitions.json 指定新镜像标签，构建阶段必须输出该文件。
- **E ✅ 正确（你的选择）**：正确。Lambda 动作可执行连通性检查和 API 调用，无需额外基础设施，符合最低管理开销。
- **F ❌ 错误**：错误。S3 动作阶段只做文件来源或制品传递，不会执行上传的脚本，无法运行集成测试。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：CodeDeploy 需额外编写 appspec.yml、配置部署组和任务定义，管理开销更高，非最简方案。

**正确思路**：最简做法是用 CodePipeline 原生 ECS 部署动作：构建阶段输出 imagedefinitions.json 指向新镜像标签，部署阶段以 Amazon ECS 为提供程序更新服务，再用 Lambda 动作执行连通性和 API 集成测试。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q397｜正确答案 D｜你的答案 C｜错因：C 审题/多选条件漏判

> **作答复盘**
> - **错选 C**　两条流水线满足独立部署，但前端静态网站不能用 CodeDeploy 部署到 S3，应使用 S3 动作提供程序。
> - **应选 D**　两条独立流水线分别构建部署，后端用 CodeDeploy 到 EC2、前端用 S3 动作到存储桶，满足独立发布。

**题干**
A company is developing an ecommerce application that has a backend that runs on Amazon EC2 instances. The application has a static frontend website that is hosted in an Amazon S3 bucket.
The company uses a GitHub repository for version control and must automate builds and deployments whenever code is pushed to the main branch. The company must deploy changes to the frontend and backend independently of each other.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a single AWS CodePipeline pipeline to use for the frontend and the backend. Specify the GitHub repository as the source. Configure two build stages that use AWS CodeBuild as the action provider to build the frontend components and backend components, respectively. Configure two deployment stages that use AWS CodeDeploy as the action provider to deploy the frontend and backend, respectively.
- **B.** Create a single AWS CodePipeline pipeline to use for the frontend and the backend. Specify the GitHub repository as the source. Configure two build stages that use AWS CodeBuild as the action provider to build the frontend components and backend components, respectively. Configure two deployment stages. For the backend stage, use AWS CodeDeploy as the action provider to deploy the backend to the EC2 instances. For the frontend stage, use Amazon S3 as the action provider to deploy the frontend to the S3 bucket.
- **C.** Create two AWS CodePipeline pipelines: one for the frontend and one for the backend. Specify the GitHub repository as the source. Configure a build stage that uses AWS CodeBuild as the action provider for each pipeline to build the frontend and the backend. Configure a deployment stage that uses AWS CodeDeploy as the action provider for each pipeline to deploy the frontend and the backend.
- **D.** Create two AWS CodePipeline pipelines: one for the frontend and one for the backend. Specify the GitHub repository as the source. Configure a build stage that uses AWS CodeBuild as the action provider for each pipeline to build the frontend and the backend. For the backend pipeline, use AWS CodeDeploy as the action provider to deploy the backend to the EC2 instances. For the frontend pipeline, use Amazon S3 as the action provider to deploy the frontend to the S3 bucket.

**逐项解析**
- **A ❌ 错误**：错误。单条流水线无法独立部署前后端，每次推送都会同时执行两端；且 S3 前端不能用 CodeDeploy 部署。
- **B ❌ 错误**：错误。单条流水线虽部署目标正确，但两端共用流水线、同步执行，不满足独立部署要求。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：两条流水线满足独立部署，但前端静态网站不能用 CodeDeploy 部署到 S3，应使用 S3 动作提供程序。
- **D ✅ 正确**：正确。两条独立流水线分别构建部署，后端用 CodeDeploy 到 EC2、前端用 S3 动作到存储桶，满足独立发布。

**你为什么错**
- 你选了 **C**：错误。用户选的 C：两条流水线满足独立部署，但前端静态网站不能用 CodeDeploy 部署到 S3，应使用 S3 动作提供程序。

**正确思路**：前后端需独立部署且都由推送 main 触发，因此各建一条流水线：都以 GitHub 为源、各自 CodeBuild 构建；后端用 CodeDeploy 部署到 EC2，前端用 Amazon S3 动作提供程序部署到静态网站桶。

**错因分类（主因）**：C 审题/多选条件漏判

#### Q410｜正确答案 A｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　PR 并行验证符合要求。问题在主分支，SUPERSEDED 会让较新的执行替代仍在等待进入下一阶段的版本。即使正在部署的版本能完成，中间版本仍可能被跳过。
> - **应选 A**　PR 使用 PARALLEL 并行验证，主分支使用 QUEUED 依次部署。每次发布都排队等前一次完成，因而不会跳过中间版本。
>
> AWS 文档　[流水线执行模式](https://docs.aws.amazon.com/codepipeline/latest/userguide/concepts-how-it-works.html)

**题干**
A company uses a trunk-based development branching strategy. The company has two AWS CodePipeline pipelines that are integrated with a Git provider. The pull_request pipeline has a branch filter that matches the feature branches. The main_branch pipeline has a branch filter that matches the main branch.
When pull requests are merged into the main branch, the pull requests are deployed by using the main_branch pipeline.
The company's developers need test results for all submitted pull requests as quickly as possible from the pull_request pipeline. The company wants to ensure that the main_branch pipeline’s test results finish and that each deployment is complete before the next pipeline execution.
Which solution will meet these requirements?

**选项文本**
- **A.** Configure the pull_request pipeline to use PARALLEL mode. Configure the main_branch pipeline to use QUEUED mode.
- **B.** Configure the pull_request pipeline to use SUPERSEDED mode. Configure the main_branch pipeline to use QUEUED mode.
- **C.** Configure the pull_request pipeline to use PARALLEL mode. Configure the main_branch pipeline to use SUPERSEDED mode
- **D.** Configure the pull_request pipeline to use QUEUED mode. Configure the main_branch pipeline to use SUPERSEDED mode.

**逐项解析**
- **A ✅ 正确**：正确。PARALLEL 允许 PR 验证并发提升速度，QUEUED 保证主分支按顺序完成每个部署后再执行下一次。
- **B ❌ 错误**：错误。SUPERSEDED 会中止正在运行的 PR 测试，导致部分 PR 拿不到完整测试结果。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：主分支用 SUPERSEDED 会在新提交到来时中止正在进行的执行，部署未完成就被打断，违反要求。
- **D ❌ 错误**：错误。PR 用 QUEUED 会串行排队，测试结果变慢；主分支用 SUPERSEDED 同样会中断部署。

**你为什么错**
- 你选了 **C**：错误。用户选的 C：主分支用 SUPERSEDED 会在新提交到来时中止正在进行的执行，部署未完成就被打断，违反要求。

**正确思路**：pull_request 流水线用 PARALLEL 模式，多个 PR 的测试可同时运行，开发者最快拿到结果；main_branch 用 QUEUED 模式，执行依次排队，当前执行完成测试和部署后才开始下一次。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · CodeArtifact 制品仓库（错 4 题）

#### Q262｜正确答案 B、C、D｜你的答案 C、D、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、D**　这些选项可以保留。
> - **错选 E**　逐个团队编写资源策略是一对多维护，团队增多后开销大。用上游仓库即可集中共享。
> - **漏选 B**　域在共享服务账号集中管理，授予组织只读和 CreateRepository，各团队可在本账号建仓库加入该域。

**题干**
A company has an organization in AWS Organizations for its multi-account environment. A DevOps engineer is developing an AWS CodeArtifact based strategy for application package management across the organization. Each application team at the company has its own account in the organization. Each application team also has limited access to a centralized shared services account.
Each application team needs full access to download, publish, and grant access to its own packages.
Some common library packages that the application teams use must also be shared with the entire organization.
Which combination of steps will meet these requirements with the LEAST administrative overhead?
(Choose three.)

**选项文本**
- **A.** Create a domain in each application team's account. Grant each application team's account full read access and write access to the application team's domain.
- **B.** Create a domain in the shared services account. Grant the organization read access and CreateRepository access.
- **C.** Create a repository in each application team’s account. Grant each application team’s account full read access and write access to its own repository.
- **D.** Create a repository in the shared services account. Grant the organization read access to the repository in the shared services account Set the repository as the upstream repository in each application team's repository.
- **E.** For teams that require shared packages, create resource-based policies that allow read access to the repository from other application teams' accounts.
- **F.** Set the other application teams' repositories as upstream repositories.

**逐项解析**
- **A ❌ 错误**：错误。每个应用账号各建域导致库无法在组织内共享，共享库还需额外跨账号策略，管理开销大。
- **B ✅ 正确**：正确。域在共享服务账号集中管理，授予组织只读和 CreateRepository，各团队可在本账号建仓库加入该域。
- **C ✅ 正确（你的选择）**：正确。各团队在自身账号建仓库并拥有完整读写权限，满足下载、发布和授权自己包的需求。
- **D ✅ 正确（你的选择）**：正确。共享仓库放共享服务账号并授权组织只读，设为各团队仓库的上游即可统一获取公共库，无需逐团队授权。
- **E ❌ 错误（你的选择）**：错误。用户选的 E：逐个团队编写资源策略是一对多维护，团队增多后开销大；用上游仓库即可集中共享。
- **F ❌ 错误**：错误。把其他团队仓库互为上游只适用于同域且形成网状依赖，无法指定统一可信的共享库来源，不如共享账号仓库方案。

**你为什么错**
- 你选了 **E**：错误。用户选的 E：逐个团队编写资源策略是一对多维护，团队增多后开销大；用上游仓库即可集中共享。

**正确思路**：在共享服务账号建域，各团队在本账号建仓库加入该域；域策略授予组织读取与 CreateRepository；共享库放共享账号仓库并设为各团队仓库的上游，配置最少且集中管理。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q374｜正确答案 A｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　AWS Artifact 是合规审计报告服务，不是制品仓库。CodeBuild 本地缓存只加速构建，不是可版本管理的依赖和产物仓库。
> - **应选 A**　CodeArtifact 关联上游可缓存开源库，CodeBuild 构建并发布带语义版本的产物，一步满足全部要求。

**题干**
A company is developing code and wants to use semantic versioning. The company's DevOps team needs to create a pipeline for compiling the code. The team also needs to manage versions of the compiled code.
If the code uses any open source libraries, the libraries must also be cached in the build process.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an AWS CodeArtifact repository and associate the upstream repositories. Create an AWS CodeBuild project that builds the semantic version of the code artifacts. Configure the project to authenticate and connect to the CodeArtifact repository and publish the artifact to the repository.
- **B.** Use AWS CodeDeploy to upload the generated semantic version of the artifact to an Amazon Elastic File System (Amazon EFS) file system.
- **C.** Use an AWS CodeBuild project to build the code and to publish the generated semantic version of the artifact to AWS Artifact. Configure build caching in the CodeBuild project.
- **D.** Create a new AWS CodeArtifact repository. Create an AWS Lambda function that pulls open source packages from the internet and publishes the packages to the repository. Configure AWS CodeDeploy to build semantic versions of the code and publish the versions to the repository.

**逐项解析**
- **A ✅ 正确**：正确。CodeArtifact 关联上游可缓存开源库，CodeBuild 构建并发布带语义版本的产物，一步满足全部要求。
- **B ❌ 错误**：错误。CodeDeploy 只负责部署，不做编译也不上传产物到 EFS；EFS 也没有包版本管理能力。
- **C ❌ 错误（你的选择）**：错误。用户选的 C：AWS Artifact 是合规审计报告服务，不是制品仓库；CodeBuild 本地缓存只加速构建，不是可版本管理的依赖和产物仓库。
- **D ❌ 错误**：错误。Lambda 拉取开源包不构成编译构建，CodeDeploy 不能编译代码并生成语义版本，且无上游缓存机制。

**你为什么错**
- 你选了 **C**：错误。用户选的 C：AWS Artifact 是合规审计报告服务，不是制品仓库；CodeBuild 本地缓存只加速构建，不是可版本管理的依赖和产物仓库。

**正确思路**：CodeArtifact 仓库关联上游公共仓库后，构建拉取开源库会自动缓存；CodeBuild 可按语义版本构建并认证、发布编译产物到 CodeArtifact，满足版本管理与依赖缓存。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q390｜正确答案 B｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　开发和生产共用一个仓库无法隔离环境，也不能保证包进入生产前先独立测试。EventBridge role 的说法也不准确。
> - **应选 B**　开发与生产仓库分账号隔离，开发仓库策略限制开发者访问，EventBridge 触发流水线先测试再把包复制到生产。

**题干**
A company needs to manage shared libraries for various projects across its development AWS account and production AWS account. The company has configured IAM roles for developers and has defined an AWS CodePipeline pipeline by using the AWS Cloud Development Kit (AWS CDK).
A DevOps engineer must implement a solution to ensure that only developers can access the latest versions of the libraries. The solution must test shared packages independently before the shared packages are consumed by other applications and before they go to production.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a single AWS CodeArtifact repository for development and production in a central account. Use IAM policies for the developer roles to allow only developers to access the shared libraries. Create an Amazon EventBridge role to start an AWS CodeBuild project and to test each package before the package is copied to the production repository.
- **B.** Create an AWS CodeArtifact repository in the development account. Create another CodeArtifact repository in the production account. For the development repository, add a repository policy that allows only developers to access the shared libraries. Create an Amazon EventBridge rule to start the CodePipeline pipeline and to test each package before the package is copied to the production repository.
- **C.** Create a single Amazon S3 bucket with versioning enabled for development and production in a central account. Use IAM policies for the developer roles to allow only the developers to access the shared libraries. Create an Amazon EventBridge rule to start an AWS CodeBuild project and to test each package before the package is copied to production.
- **D.** Create an Amazon S3 bucket with versioning enabled in the development account. Create another S3 bucket with versioning enabled in the production account. For the development S3 bucket, add a bucket policy that allows only developers to access the shared libraries. Create an Amazon EventBridge role to start the CodePipeline pipeline. Configure the role to test each package when the package is copied to production and to revert the changes if the tests fail.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误。用户选的 A：开发和生产共用一个仓库无法隔离环境，也不能保证包进入生产前先独立测试；EventBridge role 的说法也不准确。
- **B ✅ 正确**：正确。开发与生产仓库分账号隔离，开发仓库策略限制开发者访问，EventBridge 触发流水线先测试再把包复制到生产。
- **C ❌ 错误**：错误。S3 桶适合存文件，不具备包管理和依赖解析能力，不适合共享库。
- **D ❌ 错误**：错误。测试在复制到生产之后才执行并回滚，违背测试通过前不得被应用消费和进入生产的要求。

**你为什么错**
- 你选了 **A**：错误。用户选的 A：开发和生产共用一个仓库无法隔离环境，也不能保证包进入生产前先独立测试；EventBridge role 的说法也不准确。

**正确思路**：开发账号和生产账号各建 CodeArtifact 仓库实现环境隔离；开发仓库策略只允许开发者角色访问；EventBridge 规则触发 CodePipeline 和测试，包通过测试后再复制到生产仓库。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q468｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　AssociateExternalConnection 只能连接支持的公共外部仓库（如 Maven Central），不能连接本地仓库，也没有来源控制阻止公共上游。
> - **应选 A**　VPC 端点提供私有访问。来源控制阻止外部公共上游入库，同时允许本地和域内上游发布。

**题干**
A company is moving Java workloads to Amazon EC2 instances in a VPC that has public and private subnets. The EC2 instances run in private subnets. The company uses an AWS Site-to-Site VPN connection to configure private connectivity between an on-premises network and the VPC.
The company experienced performance issues when frequently retrieving packages from the on-premises repositories. The company wants to create local repositories that are hosted on AWS. Any package retrieval must be over a private network. The AWS hosted repositories must be populated from only the on-premises repositories.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a VPC endpoint for AWS CodeArtifact in the VPC. Create a CodeArtifact repository. Set up a package group configuration in CodeArtifact that has EXTERNAL_UPSTREAM = BLOCK, INTERNAL_UPSTREAM = ALLOW, and PUBLISH = ALLOW origin controls.
- **B.** Create a NAT gateway in each public subnet. Modify each private subnet route table to allow traffic to 0.0.0.0/0 through the NAT gateway in the public subnets. Set up a package group configuration in AWS CodeArtifact that has EXTERNAL_UPSTREAM = BLOCK, INTERNAL_UPSTREAM = ALLOW, and PUBLISH = BLOCK origin controls.
- **C.** Create a VPC endpoint for Amazon Elastic Container Registry (Amazon ECR) in the VPC. Set up an ECR private repository. Create a pull through cache rule that has an associated connection to the on- premises repository.
- **D.** Create a VPC endpoint for AWS CodeArtifact in the VPC. Create a CodeArtifact repository. Use the AssociateExternalConnection API to create a connection between the CodeArtifact repository and the on-premises repository.

**逐项解析**
- **A ✅ 正确**：正确。VPC 端点提供私有访问；来源控制阻止外部公共上游入库，同时允许本地和域内上游发布。
- **B ❌ 错误**：错误。NAT 网关让私网走公网，违反仅私有网络要求；PUBLISH=BLOCK 会阻止本地包发布到 CodeArtifact。
- **C ❌ 错误**：错误。ECR 是容器镜像仓库而非 Java 包仓库；拉取缓存连接只支持公共注册表，不能连接本地 Maven 仓库。
- **D ❌ 错误（你的选择）**：错误。用户选的 D：AssociateExternalConnection 只能连接支持的公共外部仓库（如 Maven Central），不能连接本地仓库，也没有来源控制阻止公共上游。

**你为什么错**
- 你选了 **D**：错误。用户选的 D：AssociateExternalConnection 只能连接支持的公共外部仓库（如 Maven Central），不能连接本地仓库，也没有来源控制阻止公共上游。

**正确思路**：CodeArtifact VPC 端点让私有子网 EC2 经私有网络访问仓库；包组来源控制设 EXTERNAL_UPSTREAM=BLOCK 阻止公共外部源入库，PUBLISH=ALLOW 允许本地仓库发布，INTERNAL_UPSTREAM=ALLOW 允许域内检索。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 06_安全与合规 · 跨账户访问与信任策略（错 4 题）

#### Q29｜正确答案 B、D、E｜你的答案 B、E、F｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **已选对 B、E**　这些选项可以保留。
> - **错选 F**　Cognito user pool 是应用用户的注册登录目录，不能替代 IAM 用户，也无法承载对 workload 账户角色的 AssumeRole 授权。
> - **漏选 D**　在 operations 账户为每位团队成员创建 IAM 用户，满足集中管理用户且不在 workload 账户建用户的要求。

**题干**
A company has an organization in AWS Organizations. The organization includes workload accounts that contain enterprise applications. The company centrally manages users from an operations account. No users can be created in the workload accounts. The company recently added an operations team and must provide the operations team members with administrator access to each workload account.
Which combination of actions will provide this access? (Choose three.)

**选项文本**
- **A.** Create a SysAdmin role in the operations account. Attach the AdministratorAccess policy to the role. Modify the trust relationship to allow the sts:AssumeRole action from the workload accounts.
- **B.** Create a SysAdmin role in each workload account. Attach the AdministratorAccess policy to the role. Modify the trust relationship to allow the sts:AssumeRole action from the operations account.
- **C.** Create an Amazon Cognito identity pool in the operations account. Attach the SysAdmin role as an authenticated role.
- **D.** In the operations account, create an IAM user for each operations team member.
- **E.** In the operations account, create an IAM user group that is named SysAdmins. Add an IAM policy that allows the sts:AssumeRole action for the SysAdmin role in each workload account. Add all operations team members to the group.
- **F.** Create an Amazon Cognito user pool in the operations account. Create an Amazon Cognito user for each operations team member.

**逐项解析**
- **A ❌ 错误**：角色建在 operations 账户却信任 workload 账户，信任方向反了；应由 workload 账户角色信任 operations 账户。
- **B ✅ 正确（你的选择）**：在每个 workload 账户创建挂 AdministratorAccess 的 SysAdmin 角色，并允许 operations 账户 AssumeRole，是跨账户管理员访问的正确落点。
- **C ❌ 错误**：Cognito identity pool 面向应用程序终端用户身份，不是管理 IAM 用户并跨账户 AssumeRole 的管理员方案。
- **D ✅ 正确**：在 operations 账户为每位团队成员创建 IAM 用户，满足集中管理用户且不在 workload 账户建用户的要求。
- **E ✅ 正确（你的选择）**：在 operations 账户建 SysAdmins 组并附加允许承担各 workload SysAdmin 角色的策略，成员加入即统一获得权限，运维高效。
- **F ❌ 错误（你的选择）**：错选。Cognito user pool 是应用用户的注册登录目录，不能替代 IAM 用户，也无法承载对 workload 账户角色的 AssumeRole 授权。

**你为什么错**
- 你选了 **F**：错选。Cognito user pool 是应用用户的注册登录目录，不能替代 IAM 用户，也无法承载对 workload 账户角色的 AssumeRole 授权。

**正确思路**：用户统一在 operations 账户创建；每个 workload 账户建 SysAdmin 角色并信任 operations 账户；在 operations 账户用 SysAdmins 组附加允许对 workload 角色 sts:AssumeRole 的策略，成员加入组即可获得各账户管理员权限。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q122｜正确答案 A、D、E｜你的答案 A、D、F｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **已选对 A、D**　这些选项可以保留。
> - **错选 F**　让函数代入另一账户的角色不会建立到 EFS 挂载目标的网络路径。即使拿到临时凭证，NFS 流量仍到不了文件系统。
> - **漏选 E**　跨账户、跨 VPC 挂载 EFS 要求网络可达，VPC 对等连接连接 Account A 与 Account B 的 VPC 是必需条件。

**题干**
A company is using an organization in AWS Organizations to manage multiple AWS accounts. The company’s development team wants to use AWS Lambda functions to meet resiliency requirements and is rewriting all applications to work with Lambda functions that are deployed in a VPC. The development team is using Amazon Elastic File System (Amazon EFS) as shared storage in Account A in the organization.
The company wants to continue to use Amazon EFS with Lambda. Company policy requires all serverless projects to be deployed in Account B.
A DevOps engineer needs to reconfigure an existing EFS file system to allow Lambda functions to access the data through an existing EFS access point.
Which combination of steps should the DevOps engineer take to meet these requirements? (Choose three.)

**选项文本**
- **A.** Update the EFS file system policy to provide Account B with access to mount and write to the EFS file system in Account A.
- **B.** Create SCPs to set permission guardrails with fine-grained control for Amazon EFS.
- **C.** Create a new EFS file system in Account B. Use AWS Database Migration Service (AWS DMS) to keep data from Account A and Account B synchronized.
- **D.** Update the Lambda execution roles with permission to access the VPC and the EFS file system.
- **E.** Create a VPC peering connection to connect Account A to Account B.
- **F.** Configure the Lambda functions in Account B to assume an existing IAM role in Account A.

**逐项解析**
- **A ✅ 正确（你的选择）**：EFS 文件系统策略是跨账户访问授权入口，需允许 Account B 的主体挂载与写入。
- **B ❌ 错误**：SCP 是权限上限护栏，用于限制而非授予跨账户 EFS 资源访问，也不能提供细粒度文件系统权限。
- **C ❌ 错误**：新建 EFS 并用 DMS 同步偏离“复用现有文件系统和访问点”的要求，增加成本与数据一致性风险。
- **D ✅ 正确（你的选择）**：Lambda 函数在 VPC 内运行需执行角色权限创建 ENI，并需授权访问 EFS 文件系统/访问点。
- **E ✅ 正确**：跨账户、跨 VPC 挂载 EFS 要求网络可达，VPC 对等连接连接 Account A 与 Account B 的 VPC 是必需条件。
- **F ❌ 错误（你的选择）**：错选。让 Account B 的 Lambda 承担 Account A 的 IAM 角色并不能解决 EFS 跨账户挂载问题，挂载授权依靠文件系统策略，网络依靠 VPC 互通，角色承担不是授权机制。

**你为什么错**
- 你选了 **F**：错选。让 Account B 的 Lambda 承担 Account A 的 IAM 角色并不能解决 EFS 跨账户挂载问题，挂载授权依靠文件系统策略，网络依靠 VPC 互通，角色承担不是授权机制。

**正确思路**：跨账户挂载 EFS 需更新 Account A 的文件系统策略允许 Account B 挂载和写入；Account B 的 Lambda 执行角色要具备访问 VPC 与 EFS 的权限；还需 VPC 对等连接打通两账户 VPC 网络，使挂载点可达。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q125｜正确答案 A｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　把信任方向写反，且 sts:AssumeRoleWithSAML 只适用于 SAML 联合身份，CodeBuild 使用 IAM 服务角色，不是 SAML，链路无法建立。
> - **应选 A**　应用账户的部署角色信任 DevOps 账户中的 CodeBuild 角色，随后由 EKS 将部署身份映射为集群权限。调用方向和授权对象都对应上了。

**题干**
A global company manages multiple AWS accounts by using AWS Control Tower. The company hosts internal applications and public applications.
Each application team in the company has its own AWS account for application hosting. The accounts are consolidated in an organization in AWS Organizations. One of the AWS Control Tower member accounts serves as a centralized DevOps account with CI/CD pipelines that application teams use to deploy applications to their respective target AWS accounts. An IAM role for deployment exists in the centralized DevOps account.
An application team is attempting to deploy its application to an Amazon Elastic Kubernetes Service (Amazon EKS) cluster in an application AWS account. An IAM role for deployment exists in the application AWS account. The deployment is through an AWS CodeBuild project that is set up in the centralized DevOps account. The CodeBuild project uses an IAM service role for CodeBuild. The deployment is failing with an Unauthorized error during attempts to connect to the cross-account EKS cluster from CodeBuild.
Which solution will resolve this error?

**选项文本**
- **A.** Configure the application account’s deployment IAM role to have a trust relationship with the centralized DevOps account. Configure the trust relationship to allow the sts:AssumeRole action. Configure the application account’s deployment IAM role to have the required access to the EKS cluster. Configure the EKS cluster aws-auth ConfigMap to map the role to the appropriate system permissions.
- **B.** Configure the centralized DevOps account’s deployment IAM role to have a trust relationship with the application account. Configure the trust relationship to allow the sts:AssumeRole action. Configure the centralized DevOps account’s deployment IAM role to allow the required access to CodeBuild.
- **C.** Configure the centralized DevOps account’s deployment IAM role to have a trust relationship with the application account. Configure the trust relationship to allow the sts:AssumeRoleWithSAML action. Configure the centralized DevOps account’s deployment IAM role to allow the required access to CodeBuild.
- **D.** Configure the application account’s deployment IAM role to have a trust relationship with the AWS Control Tower management account. Configure the trust relationship to allow the sts:AssumeRole action. Configure the application account’s deployment IAM role to have the required access to the EKS cluster. Configure the EKS cluster aws-auth ConfigMap to map the role to the appropriate system permissions.

**逐项解析**
- **A ✅ 正确**：信任方向与应用账户部署角色的 EKS 权限、aws-auth 映射都正确，形成 DevOps 账户 CodeBuild → 应用账户部署角色 → EKS 的授权链路。
- **B ❌ 错误**：信任关系方向错误，应让应用账户角色信任发起方 DevOps 账户；且未配置 EKS 访问权限与 aws-auth 映射，仍会 Unauthorized。
- **C ❌ 错误（你的选择）**：错选。同样把信任方向写反，且 sts:AssumeRoleWithSAML 只适用于 SAML 联合身份，CodeBuild 使用 IAM 服务角色，不是 SAML，链路无法建立。
- **D ❌ 错误**：调用主体是集中 DevOps 账户中的 CodeBuild，不是 Control Tower 管理账户，信任管理账户无法让 CodeBuild 承担该角色。

**你为什么错**
- 你选了 **C**：错选。同样把信任方向写反，且 sts:AssumeRoleWithSAML 只适用于 SAML 联合身份，CodeBuild 使用 IAM 服务角色，不是 SAML，链路无法建立。

**正确思路**：CodeBuild 的 IAM 服务角色位于集中 DevOps 账户，需由应用账户的部署角色信任该账户并允许 sts:AssumeRole，且该部署角色要有访问 EKS 的权限并在 aws-auth ConfigMap 中映射，CodeBuild 才能跨账户承担它操作集群。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q247｜正确答案 A｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　Organizations 有委派策略，但 CreateAccount 只能从管理账户调用。只给成员账户中的 Lambda 角色加上同名权限，调用仍发生在错误的账户中。
> - **应选 A**　管理账户角色承载组织创建权限并信任新账户 Lambda 执行角色，代码承担角色后调用，既能在新账户运行又满足仅创建账户所需权限。
>
> AWS 文档　[CreateAccount](https://docs.aws.amazon.com/organizations/latest/APIReference/API_CreateAccount.html)

**题干**
A company uses an organization in AWS Organizations to manage its AWS accounts. The company's DevOps team has developed an AWS Lambda function that calls the Organizations API to create new AWS accounts.
The Lambda function runs in the organization's management account. The DevOps team needs to move the Lambda function from the management account to a dedicated AWS account. The DevOps team must ensure that the Lambda function has the ability to create new AWS accounts only in Organizations before the team deploys the Lambda function to the new account.
Which solution will meet these requirements?

**选项文本**
- **A.** In the management account, create a new IAM role that has the necessary permission to create new accounts in Organizations. Allow the role to be assumed by the Lambda execution role in the new AWS account. Update the Lambda function code to assume the role when the Lambda function creates new AWS accounts. Update the Lambda execution role to ensure that it has permission to assume the new role.
- **B.** In the management account, turn on delegated administration for Organizations. Create a new delegation policy that grants the new AWS account permission to create new AWS accounts in Organizations. Ensure that the Lambda execution role has the organizations:CreateAccount permission.
- **C.** In the management account, create a new IAM role that has the necessary permission to create new accounts in Organizations. Allow the role to be assumed by the Lambda service principal. Update the Lambda function code to assume the role when the Lambda function creates new AWS accounts. Update the Lambda execution role to ensure that it has permission to assume the new role.
- **D.** In the management account, enable AWS Control Tower. Turn on delegated administration for AWS Control Tower. Create a resource policy that allows the new AWS account to create new AWS accounts in AWS Control Tower. Update the Lambda function code to use the AWS Control Tower API in the new AWS account. Ensure that the Lambda execution role has the controltower:CreateManagedAccount permission.

**逐项解析**
- **A ✅ 正确**：管理账户角色承载组织创建权限并信任新账户 Lambda 执行角色，代码承担角色后调用，既能在新账户运行又满足仅创建账户所需权限。
- **B ❌ 错误（你的选择）**：错选。Organizations 的 delegated administration 只适用于部分成员账户服务（如 GuardDuty、Security Hub），不支持把创建 AWS 账户委托给成员账户，也没有 delegation policy 机制。
- **C ❌ 错误**：信任的是 Lambda 服务主体而非新账户具体执行角色，任何账户的 Lambda 只要被授予权限就能承担，授权范围过大且不符合最小权限。
- **D ❌ 错误**：Control Tower 管理账户操作不等于将创建组织账户权限委托给成员账户，controltower:CreateManagedAccount 不能在成员账户调用；且任务只是迁移 Lambda 代码，不应引入 Control Tower。

**你为什么错**
- 你选了 **B**：错选。Organizations 的 delegated administration 只适用于部分成员账户服务（如 GuardDuty、Security Hub），不支持把创建 AWS 账户委托给成员账户，也没有 delegation policy 机制。

**正确思路**：Organizations 创建账户必须在管理账户中执行。在管理账户创建具备创建账户权限的角色，信任新账户中的 Lambda 执行角色允许 AssumeRole，Lambda 代码承担该角色调用 Organizations API，执行角色再补 sts:AssumeRole 权限即可。

**错因分类（主因）**：A 概念/服务分工混淆

#### 01_SDLC自动化 · Amazon ECR 容器镜像仓库（错 3 题）

#### Q131｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　构建环境本身已使用该服务角色，无需再 assume role。仓库策略控制访问，不能完成 docker login，缺少的是 get-login-password 换取令牌。
> - **应选 A**　get-login-password 用服务角色临时凭证换取 ECR 登录令牌，docker login 完成认证后即可推送镜像。

**题干**
A company builds a container image in an AWS CodeBuild project by running Docker commands. After the container image is built, the CodeBuild project uploads the container image to an Amazon S3 bucket. The CodeBuild project has an IAM service role that has permissions to access the S3 bucket.
A DevOps engineer needs to replace the S3 bucket with an Amazon Elastic Container Registry (Amazon ECR) repository to store the container images. The DevOps engineer creates an ECR private image repository in the same AWS Region of the CodeBuild project. The DevOps engineer adjusts the IAM service role with the permissions that are necessary to work with the new ECR repository. The DevOps engineer also places new repository information into the docker build command and the docker push command that are used in the buildspec.yml file.
When the CodeBuild project runs a build job, the job fails when the job tries to access the ECR repository.
Which solution will resolve the issue of failed access to the ECR repository?

**选项文本**
- **A.** Update the buildspec.yml file to log in to the ECR repository by using the aws ecr get-login-password AWS CLI command to obtain an authentication token. Update the docker login command to use the authentication token to access the ECR repository.
- **B.** Add an environment variable of type SECRETS_MANAGER to the CodeBuild project. In the environment variable, include the ARN of the CodeBuild project's IAM service role. Update the buildspec.yml file to use the new environment variable to log in with the docker login command to access the ECR repository.
- **C.** Update the ECR repository to be a public image repository. Add an ECR repository policy that allows the IAM service role to have access.
- **D.** Update the buildspec.yml file to use the AWS CLI to assume the IAM service role for ECR operations. Add an ECR repository policy that allows the IAM service role to have access.

**逐项解析**
- **A ✅ 正确**：正确。get-login-password 用服务角色临时凭证换取 ECR 登录令牌，docker login 完成认证后即可推送镜像。
- **B ❌ 错误**：错误。SECRETS_MANAGER 环境变量里放的是服务角色 ARN，不是登录令牌，docker login 无法用它认证。
- **C ❌ 错误**：错误。ECR 公开仓库面向公开拉取，不适合存公司内部镜像，也不能解决私有仓库的 docker 认证问题。
- **D ❌ 错误（你的选择）**：错误。用户选的 D：构建环境本身已使用该服务角色，无需再 assume role；仓库策略控制访问，不能完成 docker login，缺少的是 get-login-password 换取令牌。

**你为什么错**
- 你选了 **D**：错误。用户选的 D：构建环境本身已使用该服务角色，无需再 assume role；仓库策略控制访问，不能完成 docker login，缺少的是 get-login-password 换取令牌。

**正确思路**：向私有 ECR 推送镜像前必须先认证：用 aws ecr get-login-password 取得临时令牌，再 docker login 登录 ECR 注册表，docker push 才能成功；CodeBuild 服务角色权限只负责签发令牌。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q322｜正确答案 C、E、F｜你的答案 A、C、E｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、E**　这些选项可以保留。
> - **错选 A**　用 CodeBuild 定时复制需自行维护项目、规则和失败处理，运维开销大。拉取缓存是托管能力，无需自建同步。
> - **漏选 F**　ECR 镜像层存储在 S3，缺少 S3 gateway endpoint 时无公网将无法下载镜像层。

**题干**
A company is running an internal application in an Amazon Elastic Container Service (Amazon ECS)
cluster on Amazon EC2. The ECS cluster instances can connect to the public internet. The ECS tasks that run on the cluster instances are configured to use images from both private Amazon Elastic Container Registry (Amazon ECR) repositories and a public ECR registry repository.
A new security policy requires the company to remove the ECS cluster's direct access to the internet. The company must remove any NAT gateways and internet gateways from the VPC that hosts the cluster. A DevOps engineer needs to ensure the ECS cluster can still download images from both the public ECR registry and the private ECR repositories. Images from the public ECR registry must remain up-to-date.
New versions of the images must be available to the ECS cluster within 24 hours of publication.
Which combination of steps will meet these requirements with the LEAST operational overhead? (Choose three.)

**选项文本**
- **A.** Create an AWS CodeBuild project and a new private ECR repository for each image that is downloaded from the public ECR registry. Configure each project to pull the image from the public ECR repository and push the image to the new private ECR repository. Create an Amazon EventBridge rule that invokes the CodeBuild project once every 24 hours. Update each task definition in the ECS cluster to refer to the new private ECR repository.
- **B.** Create a new Amazon ECR pull through cache rule for each image that is downloaded from the public ECR registry. Create an AWS Lambda function that invokes each pull through cache rule. Create an Amazon EventBridge rule that invokes the Lambda function once every 24 hours. Update each task definition in the ECS cluster to refer to the image from the pull through cache.
- **C.** Create a new Amazon ECR pull through cache rule for the public ECR registry. Update each task definition in the ECS cluster to refer to the image from the pull through cache. Ensure each public image has been downloaded through the pull through cache at least once before removing internet access from the VPC.
- **D.** Create an Amazon ECR interface VPC endpoint for the public ECR repositories that are in the VPC.
- **E.** Create an Amazon ECR interface VPC endpoint for the private ECR repositories that are in the VPC.
- **F.** Create an Amazon S3 gateway endpoint in the VPC.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误。用户选的 A：用 CodeBuild 定时复制需自行维护项目、规则和失败处理，运维开销大；拉取缓存是托管能力，无需自建同步。
- **B ❌ 错误**：错误。拉取缓存规则不能由 Lambda 调用触发，镜像拉取时自动缓存并刷新，额外 Lambda 与 EventBridge 属多余开销。
- **C ✅ 正确（你的选择）**：正确。拉取缓存规则把 public.ecr.aws 镜像缓存到私有仓库，任务改为引用缓存 URI，并预先下载一次，断网后仍可用且 24 小时内自动刷新。
- **D ❌ 错误**：错误。公共 ECR 没有可放入 VPC 的 interface 端点，只能经公网访问，不能满足断网要求。
- **E ✅ 正确（你的选择）**：正确。无互联网时拉取私有 ECR 需 ecr.api、ecr.dkr 等 interface 端点，是访问私有仓库的基础。
- **F ✅ 正确**：正确。ECR 镜像层存储在 S3，缺少 S3 gateway endpoint 时无公网将无法下载镜像层。

**你为什么错**
- 你选了 **A**：错误。用户选的 A：用 CodeBuild 定时复制需自行维护项目、规则和失败处理，运维开销大；拉取缓存是托管能力，无需自建同步。

**正确思路**：C 用拉取缓存规则把公共 ECR 镜像缓存到私有仓库（约每 24 小时自动检查上游更新）；E 为私有 ECR 建 interface 端点保证无公网可调用 ECR API；F 建 S3 网关端点，因为镜像层实际存放在 S3。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q376｜正确答案 D｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　ECR 复制规则只在私有注册表之间（跨区域/跨账号）复制，不能从上游公共仓库拉取镜像，无法抵御上游故障。
> - **应选 D**　私有仓库存自有镜像并开启基本扫描，拉取缓存规则缓存上游镜像，单个私有注册表即兼顾扫描和上游故障韧性。

**题干**
A DevOps engineer is creating a CI/CD pipeline to build container images. The engineer needs to store container images in Amazon Elastic Container Registry (Amazon ECR) and scan the images for common vulnerabilities. The CI/CD pipeline must be resilient to outages in upstream source container image repositories.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an ECR private repository in the private registry to store the container images and scan images when images are pushed to the repository. Configure a replication rule in the private registry to replicate images from upstream repositories.
- **B.** Create an ECR public repository in the public registry to cache images from upstream source repositories. Create an ECR private repository to store images. Configure the private repository to scan images when images are pushed to the repository.
- **C.** Create an ECR public repository in the public registry. Configure a pull through cache rule for the repository. Create an ECR private repository to store images. Configure the ECR private registry to perform basic scanning.
- **D.** Create an ECR private repository in the private registry to store the container images. Enable basic scanning for the private registry, and create a pull through cache rule.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误。用户选的 A：ECR 复制规则只在私有注册表之间（跨区域/跨账号）复制，不能从上游公共仓库拉取镜像，无法抵御上游故障。
- **B ❌ 错误**：错误。ECR 公共仓库不能作为上游缓存，也不支持所需漏洞扫描，流程多余且不满足需求。
- **C ❌ 错误**：错误。拉取缓存规则依附私有注册表，创建公共仓库无助于缓存；扫描应配置在私有注册表上。
- **D ✅ 正确**：正确。私有仓库存自有镜像并开启基本扫描，拉取缓存规则缓存上游镜像，单个私有注册表即兼顾扫描和上游故障韧性。

**你为什么错**
- 你选了 **A**：错误。用户选的 A：ECR 复制规则只在私有注册表之间（跨区域/跨账号）复制，不能从上游公共仓库拉取镜像，无法抵御上游故障。

**正确思路**：在私有注册表启用基本扫描可自动扫描推送（含拉取缓存）的镜像；拉取缓存规则可从上游公共仓库拉取并缓存镜像，上游故障时仍能从本地私有仓库取得。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · 源码仓库与 CodeConnections 集成（错 3 题）

#### Q16｜正确答案 A｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　如果服务角色读不到代码，通常能看到流水线已启动、源操作失败。题干是提交十分钟后仍没有执行记录，先检查触发规则。
> - **应选 A**　检查是否存在针对 main 分支的 EventBridge 规则，可直接定位流水线未被触发的原因。

**题干**
A development team is using AWS CodeCommit to version control application code and AWS CodePipeline to orchestrate software deployments. The team has decided to use a remote main branch as the trigger for the pipeline to integrate code changes. A developer has pushed code changes to the CodeCommit repository, but noticed that the pipeline had no reaction, even after 10 minutes.
Which of the following actions should be taken to troubleshoot this issue?

**选项文本**
- **A.** Check that an Amazon EventBridge rule has been created for the main branch to trigger the pipeline.
- **B.** Check that the CodePipeline service role has permission to access the CodeCommit repository.
- **C.** Check that the developer’s IAM role has permission to push to the CodeCommit repository.
- **D.** Check to see if the pipeline failed to start because of CodeCommit errors in Amazon CloudWatch Logs.

**逐项解析**
- **A ✅ 正确**：检查是否存在针对 main 分支的 EventBridge 规则，可直接定位流水线未被触发的原因。
- **B ❌ 错误（你的选择）**：若仅是 CodePipeline 服务角色无 CodeCommit 读取权限，流水线会被触发但执行失败并报权限错误，而不是毫无反应（你选此项）。
- **C ❌ 错误**：开发者能成功推送代码说明其已有 CodeCommit 写权限，与流水线是否被触发无关。
- **D ❌ 错误**：流水线根本没有启动，不会产生执行日志，查看日志无法定位未触发的问题。

**你为什么错**
- 你选了 **B**：若仅是 CodePipeline 服务角色无 CodeCommit 读取权限，流水线会被触发但执行失败并报权限错误，而不是毫无反应（你选此项）。

**正确思路**：CodePipeline 检测 CodeCommit 变更依赖事件源：若使用 EventBridge 触发，需存在匹配 main 分支推送的 EventBridge 规则；规则缺失时流水线完全不会启动，正符合“推送后无任何反应”。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q69｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　CodeCommit 通知规则不能把 CodeBuild 项目当作直接通知目标。PR 创建时，即使产生通知也不会自动启动测试。
> - **应选 B**　EventBridge 规则匹配 CodeCommit 的 pullRequestCreated 事件并带仓库、分支信息触发 CodeBuild，满足合并前对 PR 跑测试的要求。

**题干**
A development team uses AWS CodeCommit, AWS CodePipeline, and AWS CodeBuild to develop and deploy an application. Changes to the code are submitted by pull requests. The development team reviews and merges the pull requests, and then the pipeline builds and tests the application.
Over time, the number of pull requests has increased. The pipeline is frequently blocked because of failing tests. To prevent this blockage, the development team wants to run the unit and integration tests on each pull request before it is merged.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a CodeBuild project to run the unit and integration tests. Create a CodeCommit approval rule template. Configure the template to require the successful invocation of the CodeBuild project. Attach the approval rule to the project's CodeCommit repository.
- **B.** Create an Amazon EventBridge rule to match pullRequestCreated events from CodeCommit Create a CodeBuild project to run the unit and integration tests. Configure the CodeBuild project as a target of the EventBridge rule that includes a custom event payload with the CodeCommit repository and branch information from the event.
- **C.** Create an Amazon EventBridge rule to match pullRequestCreated events from CodeCommit. Modify the existing CodePipeline pipeline to not run the deploy steps if the build is started from a pull request. Configure the EventBridge rule to run the pipeline with a custom payload that contains the CodeCommit repository and branch information from the event.
- **D.** Create a CodeBuild project to run the unit and integration tests. Create a CodeCommit notification rule that matches when a pull request is created or updated. Configure the notification rule to invoke the CodeBuild project.

**逐项解析**
- **A ❌ 错误**：CodeCommit 审批规则用于要求他人批准合并，不能把 CodeBuild 执行成功作为审批条件，无法自动触发测试。
- **B ✅ 正确**：EventBridge 规则匹配 CodeCommit 的 pullRequestCreated 事件并带仓库、分支信息触发 CodeBuild，满足合并前对 PR 跑测试的要求。
- **C ❌ 错误**：触发的是完整流水线，即使跳过部署阶段仍会运行生产构建流程，且未限定只对 PR 分支执行测试，不如直接触发 CodeBuild。
- **D ❌ 错误（你的选择）**：CodeCommit 通知规则的目标只能是 SNS 或 Chatbot，不能直接调用 CodeBuild，无法自动触发测试（你选此项）。

**你为什么错**
- 你选了 **D**：CodeCommit 通知规则的目标只能是 SNS 或 Chatbot，不能直接调用 CodeBuild，无法自动触发测试（你选此项）。

**正确思路**：CodeCommit 的 PR 事件可由 EventBridge 捕获（pullRequestCreated），把 CodeBuild 设为规则目标并传入含仓库和分支信息的自定义负载，即可在合并前对 PR 运行单元与集成测试，避免测试失败阻塞主干流水线。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q106｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　新的 Allow 只描述了可以推送的功能分支。开发者的原策略仍允许直推 main，新增一条范围更小的许可不会收回原来的权限。
> - **应选 A**　补充策略中的显式 Deny 覆盖托管策略的 Allow，Resource 限定具体仓库、条件限定 main 分支，既禁止直推 main，又保留功能分支与其他仓库的权限。

**题干**
A company uses AWS CodeCommit for source code control. Developers apply their changes to various feature branches and create pull requests to move those changes to the main branch when the changes are ready for production.
The developers should not be able to push changes directly to the main branch. The company applied the AWSCodeCommitPowerUser managed policy to the developers’ IAM role, and now these developers can push changes to the main branch directly on every repository in the AWS account.
What should the company do to restrict the developers’ ability to push changes to the main branch directly?

**选项文本**
- **A.** Create an additional policy to include a Deny rule for the GitPush and PutFile actions. Include a restriction for the specific repositories in the policy statement with a condition that references the main branch.
- **B.** Remove the IAM policy, and add an AWSCodeCommitReadOnly managed policy. Add an Allow rule for the GitPush and PutFile actions for the specific repositories in the policy statement with a condition that references the main branch.
- **C.** Modify the IAM policy. Include a Deny rule for the GitPush and PutFile actions for the specific repositories in the policy statement with a condition that references the main branch.
- **D.** Create an additional policy to include an Allow rule for the GitPush and PutFile actions. Include a restriction for the specific repositories in the policy statement with a condition that references the feature branches.

**逐项解析**
- **A ✅ 正确**：补充策略中的显式 Deny 覆盖托管策略的 Allow，Resource 限定具体仓库、条件限定 main 分支，既禁止直推 main，又保留功能分支与其他仓库的权限。
- **B ❌ 错误**：ReadOnly 加 Allow 的组合方向相反；把条件写成引用 main 分支的 Allow 会允许而不是禁止向 main 推送。
- **C ❌ 错误**：AWSCodeCommitPowerUser 是 AWS 托管策略，无法修改其内容，只能附加客户自定义策略。
- **D ❌ 错误（你的选择）**：你选错的选项。新增的是 Allow 而非 Deny，PowerUser 原有的允许权限仍然生效，无法限制直推 main；条件限定功能分支也不产生限制作用，Allow 更不能覆盖已有 Allow。

**你为什么错**
- 你选了 **D**：你选错的选项。新增的是 Allow 而非 Deny，PowerUser 原有的允许权限仍然生效，无法限制直推 main；条件限定功能分支也不产生限制作用，Allow 更不能覆盖已有 Allow。

**正确思路**：需阻止开发者直接向 main 分支推送，而 AWSCodeCommitPowerUser 是 AWS 托管策略，不能直接修改。显式 Deny 优先级高于 Allow，因此可新建补充策略，对目标仓库的 GitPush/PutFile 设置 Deny，并用条件限定 main 分支（如 codecommit:References 指向 refs/heads/main），即可在不影响功能分支推送的前提下限制 main 分支。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · 跨账户流水线与审批门禁（错 3 题）

#### Q121｜正确答案 B、E｜你的答案 A、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 A**　无需在各账户建制品桶并复制制品。跨账户动作可直接读取流水线账户的制品桶，复制增加复杂度且不解决 KMS 授权问题。
> - **漏选 B**　创建客户托管 KMS 密钥并在密钥策略中允许 CloudFormation 动作角色解密，再让流水线使用该密钥加密制品，解决 AWS 托管密钥无法跨账户使用的问题。

**题干**
A company is building a new pipeline by using AWS CodePipeline and AWS CodeBuild in a build account.
The pipeline consists of two stages. The first stage is a CodeBuild job to build and package an AWS Lambda function. The second stage consists of deployment actions that operate on two different AWS accounts: a development environment account and a production environment account. The deployment stages use the AWS CloudFormation action that CodePipeline invokes to deploy the infrastructure that the Lambda function requires.
A DevOps engineer creates the CodePipeline pipeline and configures the pipeline to encrypt build artifacts by using the AWS Key Management Service (AWS KMS) AWS managed key for Amazon S3 (the aws/s3 key). The artifacts are stored in an S3 bucket. When the pipeline runs, the CloudFormation actions fail with an access denied error.
Which combination of actions must the DevOps engineer perform to resolve this error? (Choose two.)

**选项文本**
- **A.** Create an S3 bucket in each AWS account for the artifacts. Allow the pipeline to write to the S3 buckets. Create a CodePipeline S3 action to copy the artifacts to the S3 bucket in each AWS account. Update the CloudFormation actions to reference the artifacts S3 bucket in the production account.
- **B.** Create a customer managed KMS key. Configure the KMS key policy to allow the IAM roles used by the CloudFormation action to perform decrypt operations. Modify the pipeline to use the customer managed KMS key to encrypt artifacts.
- **C.** Create an AWS managed KMS key. Configure the KMS key policy to allow the development account and the production account to perform decrypt operations. Modify the pipeline to use the KMS key to encrypt artifacts.
- **D.** In the development account and in the production account, create an IAM role for CodePipeline. Configure the roles with permissions to perform CloudFormation operations and with permissions to retrieve and decrypt objects from the artifacts S3 bucket. In the CodePipeline account, configure the CodePipeline CloudFormation action to use the roles.
- **E.** In the development account and in the production account, create an IAM role for CodePipeline. Configure the roles with permissions to perform CloudFormation operations and with permissions to retrieve and decrypt objects from the artifacts S3 bucket. In the CodePipeline account, modify the artifacts S3 bucket policy to allow the roles access. Configure the CodePipeline CloudFormation action to use the roles.

**逐项解析**
- **A ❌ 错误（你的选择）**：无需在各账户建制品桶并复制制品；跨账户动作可直接读取流水线账户的制品桶，复制增加复杂度且不解决 KMS 授权问题。
- **B ✅ 正确**：创建客户托管 KMS 密钥并在密钥策略中允许 CloudFormation 动作角色解密，再让流水线使用该密钥加密制品，解决 AWS 托管密钥无法跨账户使用的问题。
- **C ❌ 错误**：AWS 托管密钥的密钥策略不能修改，也不支持跨账户共享，必须创建客户托管密钥。
- **D ❌ 错误**：只在目标账户创建并授权了角色，缺少流水线账户 S3 桶策略授权；跨账户访问 S3 需 IAM 权限与桶策略（及 KMS 授权）同时允许，仍会 Access Denied。
- **E ✅ 正确（你的选择）**：在开发/生产账户创建动作角色并授权其执行 CloudFormation 与读取、解密制品，在流水线账户修改制品桶策略允许这些角色访问，动作使用该角色，满足跨账户访问全部条件。

**你为什么错**
- 你选了 **A**：无需在各账户建制品桶并复制制品；跨账户动作可直接读取流水线账户的制品桶，复制增加复杂度且不解决 KMS 授权问题。

**正确思路**：跨账户 CloudFormation 动作读取流水线账户 S3 中的制品并解密：需用客户托管 KMS 密钥，在密钥策略中允许开发/生产账户的动作角色解密；并在目标账户创建 CodePipeline 角色授权其执行 CloudFormation 及读取、解密制品，同时修改流水线账户制品桶策略允许这些角色访问，动作使用该角色。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q463｜正确答案 A、D、F｜你的答案 B、E、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 F**　这些选项可以保留。
> - **错选 B**　CodeArtifact 存 npm、pip、Maven 等软件包，不是流水线构建/测试制品存储。制品应放 S3，容器镜像放 ECR。
> - **错选 E**　把跨账户角色也建在共享账户后，测试和生产账户内都没有供流水线代入的部署角色，无法在目标账户内取得相应权限。
> - **漏选 A**　共享账户提供流水线执行角色和 CodeBuild 服务角色，测试、生产账户各提供一个受信任的部署角色。这样流水线能分别进入两个目标账户执行部署。
> - **漏选 D**　S3 用于保存流水线构建/测试制品，ECR 存储 Lambda 容器镜像，符合制品存储要求。

**题干**
A company is building a dataset catalog that runs on AWS Lambda functions. The company uses AWS CodeBuild to deliver product updates to the Lambda functions as container images by using AWS Serverless Application Model (AWS SAM).
The company uses a multi-account environment. The company has a test AWS account, a production account, and a central shared services account. A company policy requires all software build processes to occur within the shared services account. The company requires a solution that provides artifact storage and CI/CD tooling. The company creates a pipeline in AWS CodePipeline in the shared services account.
Which combination of solutions will meet these requirements? (Choose three.)

**选项文本**
- **A.** Create four IAM roles: an execution role for CodePipeline in the shared services account, cross- account roles for CodePipeline in the test and production accounts, and an AWS CodeBuild service role. Configure AWS SAM to use the CodeBuild service role to deploy code updates into the test and production accounts.
- **B.** Deploy AWS CodeArtifact to store build and test artifacts from the deployment pipeline. Use an Amazon Elastic Container Registry (Amazon ECR) repository to store container images.
- **C.** Add four stages to the pipeline: a source stage to retrieve code from a version control system, a build stage to build and package code updates, a deploy stage for the test environment, and a deploy stage for the production environment.
- **D.** Deploy an Amazon S3 bucket to store build artifacts and test artifacts from the deployment pipeline. Use an Amazon Elastic Container Registry (Amazon ECR) repository to store container images.
- **E.** Create three IAM roles: an execution role for CodePipeline in the shared services account, a cross- account role for CodePipeline in the shared services account that grants access to the testing and production accounts, and an AWS CodeBuild service role. Configure AWS SAM to use the CodeBuild service role to deploy code updates into the test and production accounts.
- **F.** Add four stages to the pipeline: a source stage to retrieve code from a version control system, a build stage to build the container images from source code, a deploy stage for the test environment, and a deploy stage for the production environment.

**逐项解析**
- **A ✅ 正确**：四个角色配置正确：执行角色在共享账户，测试/生产账户各有跨账户角色供部署时扮演，CodeBuild 服务角色负责构建，由 SAM 用该角色部署到目标账户。
- **B ❌ 错误（你的选择）**：你选错的选项。CodeArtifact 存 npm、pip、Maven 等软件包，不是流水线构建/测试制品存储；制品应放 S3，容器镜像放 ECR。
- **C ❌ 错误**：构建阶段写的是构建并打包代码更新，未明确构建容器镜像；本场景用 SAM 以容器镜像交付 Lambda，构建阶段必须构建镜像并推送 ECR，故应选 F。
- **D ✅ 正确**：S3 用于保存流水线构建/测试制品，ECR 存储 Lambda 容器镜像，符合制品存储要求。
- **E ❌ 错误（你的选择）**：你选错的选项。只需三个角色，且跨账户角色不能建在共享服务账户；应建在测试和生产账户，由流水线扮演后在该账户部署。
- **F ✅ 正确（你的选择）**：源码→构建容器镜像→测试部署→生产部署四阶段正确，覆盖拉取源码到两个环境部署的完整流程。

**你为什么错**
- 你选了 **B**：你选错的选项。CodeArtifact 存 npm、pip、Maven 等软件包，不是流水线构建/测试制品存储；制品应放 S3，容器镜像放 ECR。
- 你选了 **E**：你选错的选项。只需三个角色，且跨账户角色不能建在共享服务账户；应建在测试和生产账户，由流水线扮演后在该账户部署。

**正确思路**：策略要求构建都在共享服务账户完成，并需制品存储与 CI/CD 工具。应建四个 IAM 角色：共享账户 CodePipeline 执行角色、测试与生产账户各一个跨账户角色、CodeBuild 服务角色；CodeBuild 构建镜像推送 ECR，S3 存制品，流水线按源码→构建镜像→测试部署→生产部署运行。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q464｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　制品无法从非流水线账户 B 直接传给非流水线账户 C 是架构限制，不是 C 的 CodeBuild 缺少读取权限。即使补齐权限，制品也须经 Account A 的制品存储中转，根因是缺少回到流水线账户的中间步骤。
> - **应选 B**　缺少在流水线账户 Account A 中取回并重新发布制品的中间步骤，导致 B 生成的制品无法被 C 引用，这是根因。

**题干**
A DevOps engineer is supporting an application deployment that uses a pipeline in AWS CodePipeline.
The pipeline has multiple steps and uses resources in three AWS accounts.
The pipeline is defined in an account named Account A. The DevOps engineer recently added a step to the pipeline that uses AWS CodeBuild to produce an artifact in an account named Account B. The next step in the pipeline uses a CodeBuild job in an account named Account C that references the artifact.
The pipeline shows an error at the step that uses the CodeBuild job in Account C. CodeBuild logs indicate that the artifact from Account B was created successfully.
The pipeline is encrypted by a customer managed AWS Key Management Service (AWS KMS) key.
What is the likely root cause of this error?

**选项文本**
- **A.** The KMS key that encrypts the artifact is a customer managed KMS key, but it needs to be an AWS managed KMS key.
- **B.** The pipeline does not have a step to retrieve the artifact from Account B and bring it back to Account A.
- **C.** The CodePipeline service role in Account A does not have permissions to invoke the CodeBuild job in Account B.
- **D.** The CodeBuild job in Account C does not have permissions to retrieve the artifact from Account B.

**逐项解析**
- **A ❌ 错误**：跨账户场景本就应使用客户托管 KMS 密钥，题干已说明是客户托管密钥，问题不在密钥类型。
- **B ✅ 正确**：缺少在流水线账户 Account A 中取回并重新发布制品的中间步骤，导致 B 生成的制品无法被 C 引用，这是根因。
- **C ❌ 错误**：Account B 的 CodeBuild 已成功生成制品，说明流水线调用 Account B 步骤正常，根因不在调用权限。
- **D ❌ 错误（你的选择）**：你选错的选项。制品无法从非流水线账户 B 直接传给非流水线账户 C 是架构限制，不是 C 的 CodeBuild 缺少读取权限；即使补齐权限，制品也须经 Account A 的制品存储中转，根因是缺少回到流水线账户的中间步骤。

**你为什么错**
- 你选了 **D**：你选错的选项。制品无法从非流水线账户 B 直接传给非流水线账户 C 是架构限制，不是 C 的 CodeBuild 缺少读取权限；即使补齐权限，制品也须经 Account A 的制品存储中转，根因是缺少回到流水线账户的中间步骤。

**正确思路**：CodePipeline 的制品存放在流水线所在账户（Account A）的制品存储中，动作通过该存储传递制品；当生产动作和消费动作分别位于非流水线账户的 Account B 和 Account C 时，不能由 B 直接传给 C，必须先在 Account A 中增加一步消费并重新发布该制品，之后 Account C 才能引用。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · 负载均衡跨区与后端故障恢复（错 3 题）

#### Q157｜正确答案 A、E｜你的答案 B、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 B**　缩短 HealthCheckIntervalSeconds 只让检测更快，不能替换已故障实例，也无法应对内存泄漏。
> - **漏选 A**　将 ASG 健康检查类型设为 ELB，实例未通过负载均衡健康检查即判为不健康并自动替换，恢复服务。

**题干**
A DevOps engineer notices that all Amazon EC2 instances running behind an Application Load Balancer in an Auto Scaling group are failing to respond to user requests. The EC2 instances are also failing target group HTTP health checks.
Upon inspection, the engineer notices the application process was not running in any EC2 instances.
There are a significant number of out of memory messages in the system logs. The engineer needs to improve the resilience of the application to cope with a potential application memory leak. Monitoring and notifications should be enabled to alert when there is an issue.
Which combination of actions will meet these requirements? (Choose two.)

**选项文本**
- **A.** Change the Auto Scaling configuration to replace the instances when they fail the load balancer's health checks.
- **B.** Change the target group health check HealthCheckIntervalSeconds parameter to reduce the interval between health checks.
- **C.** Change the target group health checks from HTTP to TCP to check if the port where the application is listening is reachable.
- **D.** Enable the available memory consumption metric within the Amazon CloudWatch dashboard for the entire Auto Scaling group. Create an alarm when the memory utilization is high. Associate an Amazon SNS topic to the alarm to receive notifications when the alarm goes off.
- **E.** Use the Amazon CloudWatch agent to collect the memory utilization of the EC2 instances in the Auto Scaling group. Create an alarm when the memory utilization is high and associate an Amazon SNS topic to receive a notification.

**逐项解析**
- **A ✅ 正确**：将 ASG 健康检查类型设为 ELB，实例未通过负载均衡健康检查即判为不健康并自动替换，恢复服务。
- **B ❌ 错误（你的选择）**：缩短 HealthCheckIntervalSeconds 只让检测更快，不能替换已故障实例，也无法应对内存泄漏；用户误选。
- **C ❌ 错误**：改为 TCP 只检查端口连通性，不校验应用层响应，且不会触发实例替换。
- **D ❌ 错误**：EC2 默认云监控不提供内存利用率指标，必须安装 CloudWatch agent 才有内存指标。
- **E ✅ 正确（你的选择）**：用 CloudWatch agent 采集实例内存利用率，创建高内存告警并关联 SNS 通知，满足监控与通知要求。

**你为什么错**
- 你选了 **B**：缩短 HealthCheckIntervalSeconds 只让检测更快，不能替换已故障实例，也无法应对内存泄漏；用户误选。

**正确思路**：应用内存泄漏导致进程退出、HTTP 健康检查失败，需要让 ASG 依据 ELB 健康检查自动替换不健康实例，并用 CloudWatch agent 采集内存指标设置告警和 SNS 通知。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q274｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　目标组 ARN 加 ElbV2TargetGroupsCanServeTraffic 的 readiness check 只做就绪检查与告警，不会把 ALB 流量移出故障可用区，无法实现分区转移。
> - **应选 B**　关闭目标组跨区负载均衡后各可用区仅服务本区实例，再用 ARC zonal shift 将 ALB 流量移出故障可用区，满足要求。

**题干**
A company has an application that runs on Amazon EC2 instances behind an Application Load Balancer (ALB). The EC2 instances are in multiple Availability Zones. The application was misconfigured in a single Availability Zone, which caused a partial outage of the application.
A DevOps engineer made changes to ensure that the unhealthy EC2 instances in one Availability Zone do not affect the healthy EC2 instances in the other Availability Zones. The DevOps engineer needs to test the application's failover and shift where the ALB sends traffic. During failover, the ALB must avoid sending traffic to the Availability Zone where the failure has occurred.
Which solution will meet these requirements?

**选项文本**
- **A.** Turn off cross-zone load balancing on the ALB. Use Amazon Route 53 Application Recovery Controller to start a zonal shift away from the Availability Zone.
- **B.** Turn off cross-zone load balancing on the ALB’s target group. Use Amazon Route 53 Application Recovery Controller to start a zonal shift away from the Availability Zone.
- **C.** Create an Amazon Route 53 Application Recovery Controller resource set that uses the DNS hostname of the ALB. Start a zonal shift for the resource set away from the Availability Zone.
- **D.** Create an Amazon Route 53 Application Recovery Controller resource set that uses the ARN of the ALB’s target group. Create a readiness check that uses the ElbV2TargetGroupsCanServeTraffic rule.

**逐项解析**
- **A ❌ 错误**：ALB 本身没有跨可用区负载均衡开关，该设置位于目标组属性上，选项描述不成立。
- **B ✅ 正确**：关闭目标组跨区负载均衡后各可用区仅服务本区实例，再用 ARC zonal shift 将 ALB 流量移出故障可用区，满足要求。
- **C ❌ 错误**：zonal shift 针对 ALB 资源本身（ALB ARN），不能以 DNS 主机名建立资源集来执行分区转移。
- **D ❌ 错误（你的选择）**：目标组 ARN 加 ElbV2TargetGroupsCanServeTraffic 的 readiness check 只做就绪检查与告警，不会把 ALB 流量移出故障可用区，无法实现分区转移；用户误选。

**你为什么错**
- 你选了 **D**：目标组 ARN 加 ElbV2TargetGroupsCanServeTraffic 的 readiness check 只做就绪检查与告警，不会把 ALB 流量移出故障可用区，无法实现分区转移；用户误选。

**正确思路**：ARC 分区转移对 ALB 生效前需关闭目标组的跨可用区负载均衡，否则流量仍会被转到故障可用区；随后用 ARC 对 ALB 启动 zonal shift 把流量移出该可用区。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q359｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　合成探测只有在访问失败时才告警。路由配置发生了改变，应用仍可能正常响应，这时探测会通过，支持团队却收不到变更通知。
> - **应选 A**　ELB 健康检查依据应用响应判断健康，异常实例停止接收流量。AWS Config 规则持续合规检查并在流量路由配置变更时经 SNS 通知支持团队。

**题干**
A company runs applications on Amazon EC2 instances that are in an Amazon EC2 Auto Scaling group.
The EC2 instances are behind an Application Load Balancer (ALB). Users recently began to experience errors when traffic was directed to some of the EC2 instances.
A DevOps engineer discovers that the Auto Scaling group reports the problematic instances are healthy despite the application errors. User experience returns to normal after the DevOps engineer resolves the application errors on the problematic instances.
The company wants to ensure that traffic is routed only to healthy instances that are not experiencing application errors. The company also wants a support team to receive a notification if the traffic routing configuration changes.
Which solution will meet these requirements?

**选项文本**
- **A.** Configure the Auto Scaling group to use ELB health checks. Enable AWS Config. Create an AWS Config rule to ensure that any new Auto Scaling group will use ELB health checks. Create an Amazon Simple Notification Service (Amazon SNS) topic to notify the support team if the traffic routing configuration changes. Configure the AWS Config rule to send a notification to the topic.
- **B.** Configure the Auto Scaling group to use EC2 health checks. Enable AWS Config. Create an AWS Config rule to ensure that any new Auto Scaling group will use EC2 health checks. Create an Amazon Simple Notification Service (Amazon SNS) topic to notify the support team if the traffic routing configuration changes. Configure the AWS Config rule to send a notification to the topic.
- **C.** Configure the Auto Scaling group to use EC2 health checks. Create an Amazon CloudWatch synthetic canary to monitor the application. Create a CloudWatch alarm that is triggered when the CloudWatch canary fails. Configure the alarm to notify the support team when the alarm state is in alarm.
- **D.** Configure the Auto Scaling group to use ELB health checks. Create an Amazon CloudWatch synthetic canary to monitor the application. Create a CloudWatch alarm that is triggered when the CloudWatch canary fails. Configure the alarm to notify the support team when the alarm state is in alarm.

**逐项解析**
- **A ✅ 正确**：ELB 健康检查依据应用响应判断健康，异常实例停止接收流量；AWS Config 规则持续合规检查并在流量路由配置变更时经 SNS 通知支持团队。
- **B ❌ 错误**：EC2 健康检查只反映实例状态，无法感知应用层错误，不能阻止流量发往问题实例。
- **C ❌ 错误**：仍使用 EC2 健康检查不解决错误流量路由；合成 canary 仅监控外部可用性，不能把问题实例从负载均衡摘除。
- **D ❌ 错误（你的选择）**：虽改为 ELB 健康检查，但合成 canary 与告警只能发现故障并通知，不能在流量路由配置更改时通知，也未用 AWS Config 持续确保配置合规；用户误选。

**你为什么错**
- 你选了 **D**：虽改为 ELB 健康检查，但合成 canary 与告警只能发现故障并通知，不能在流量路由配置更改时通知，也未用 AWS Config 持续确保配置合规；用户误选。

**正确思路**：ASG 原用 EC2 状态检查只看实例是否运行，应用报错仍显示健康。应改为 ELB 健康检查，让 ALB 停止向应用异常实例发流量并由 ASG 替换；用 AWS Config 规则强制新 ASG 使用 ELB 检查，并将配置变更通知 SNS。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 05_事件响应 · Config 规则自动修复（错 3 题）

#### Q4｜正确答案 B｜你的答案 A｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　你要检查的是 EBS 卷。把自定义规则指向全部 EC2 资源，既扩大了评估范围，又要自己维护判断卷是否缺少 Backup_Frequency 标签的逻辑。
> - **应选 B**　托管规则按 EC2::Volume 资源类型检测标签缺失，不合规时自动运行自定义 SSM Automation 打上 weekly 标签，满足持续保障。

**题干**
A company requires its developers to tag all Amazon Elastic Block Store (Amazon EBS) volumes in an account to indicate a desired backup frequency. This requirement Includes EBS volumes that do not require backups. The company uses custom tags named Backup_Frequency that have values of none, daily, or weekly that correspond to the desired backup frequency. An audit finds that developers are occasionally not tagging the EBS volumes.
A DevOps engineer needs to ensure that all EBS volumes always have the Backup_Frequency tag so that the company can perform backups at least weekly unless a different value is specified.
Which solution will meet these requirements?

**选项文本**
- **A.** Set up AWS Config in the account. Create a custom rule that returns a compliance failure for all Amazon EC2 resources that do not have a Backup_Frequency tag applied. Configure a remediation action that uses a custom AWS Systems Manager Automation runbook to apply the Backup_Frequency tag with a value of weekly.
- **B.** Set up AWS Config in the account. Use a managed rule that returns a compliance failure for EC2::Volume resources that do not have a Backup_Frequency tag applied. Configure a remediation action that uses a custom AWS Systems Manager Automation runbook to apply the Backup_Frequency tag with a value of weekly.
- **C.** Turn on AWS CloudTrail in the account. Create an Amazon EventBridge rule that reacts to EBS CreateVolume events. Configure a custom AWS Systems Manager Automation runbook to apply the Backup_Frequency tag with a value of weekly. Specify the runbook as the target of the rule.
- **D.** Turn on AWS CloudTrail in the account. Create an Amazon EventBridge rule that reacts to EBS CreateVolume events or EBS ModifyVolume events. Configure a custom AWS Systems Manager Automation runbook to apply the Backup_Frequency tag with a value of weekly. Specify the runbook as the target of the rule.

**逐项解析**
- **A ❌ 错误（你的选择）**：自定义规则针对所有 Amazon EC2 资源而非明确的 EBS 卷资源类型，范围不精确，且自定义规则需自行编写逻辑，不如托管规则；用户误选。
- **B ✅ 正确**：托管规则按 EC2::Volume 资源类型检测标签缺失，不合规时自动运行自定义 SSM Automation 打上 weekly 标签，满足持续保障。
- **C ❌ 错误**：仅靠 EventBridge 监听 CreateVolume 只能覆盖新建卷，不处理已有卷，也无法保证标签始终存在。
- **D ❌ 错误**：监听 CreateVolume 或 ModifyVolume 同样只覆盖部分事件，遗漏存量卷及标签被移除的情况。

**你为什么错**
- 你选了 **A**：自定义规则针对所有 Amazon EC2 资源而非明确的 EBS 卷资源类型，范围不精确，且自定义规则需自行编写逻辑，不如托管规则；用户误选。

**正确思路**：要求所有 EBS 卷始终带 Backup_Frequency 标签，缺失时默认 weekly：用 AWS Config 托管规则检测缺少该标签的 EC2::Volume，并在不合规时通过 SSM Automation runbook 自动打上 weekly 标签。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q228｜正确答案 A｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　Lambda 执行角色决定函数自身访问 AWS 服务的权限，不决定 AWS Config 能否调用该函数，调用仍会被拒绝。
> - **应选 A**　Lambda 的资源策略控制谁能调用该函数，AWS Config 需要针对 config.amazonaws.com 的调用权限，补充授权即可修复调用失败。

**题干**
A DevOps team has created a Custom Lambda rule in AWS Config. The rule monitors Amazon Elastic Container Repository (Amazon ECR) policy statements for ecr:* actions. When a noncompliant repository is detected, Amazon EventBridge uses Amazon Simple Notification Service (Amazon SNS) to route the notification to a security team.
When the custom AWS Config rule is evaluated, the AWS Lambda function fails to run.
Which solution will resolve the issue?

**选项文本**
- **A.** Modify the Lambda function's resource policy to grant AWS Config permission to invoke the function.
- **B.** Modify the SNS topic policy to include configuration changes for EventBridge to publish to the SNS topic.
- **C.** Modify the Lambda function's execution role to include configuration changes for custom AWS Config rules.
- **D.** Modify all the ECR repository policies to grant AWS Config access to the necessary ECR API actions.

**逐项解析**
- **A ✅ 正确**：Lambda 的资源策略控制谁能调用该函数，AWS Config 需要针对 config.amazonaws.com 的调用权限，补充授权即可修复调用失败。
- **B ❌ 错误**：SNS 主题策略只影响 EventBridge 向 SNS 发布通知，与 Config 调用 Lambda 失败无关。
- **C ❌ 错误（你的选择）**：Lambda 执行角色决定函数自身访问 AWS 服务的权限，不决定 AWS Config 能否调用该函数，调用仍会被拒绝；用户误选。
- **D ❌ 错误**：修改 ECR 仓库策略是函数读取 ECR 所需的资源权限，但当前问题是函数根本未被成功调用，属于调用权限问题。

**你为什么错**
- 你选了 **C**：Lambda 执行角色决定函数自身访问 AWS 服务的权限，不决定 AWS Config 能否调用该函数，调用仍会被拒绝；用户误选。

**正确思路**：AWS Config 自定义规则评估时由 AWS Config 服务调用规则 Lambda，若 Lambda 资源策略未授权 Config 调用，函数会无法运行；应修改 Lambda 的资源策略授予 AWS Config 调用权限。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q308｜正确答案 A｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　自定义规则需自写评估逻辑、运维成本更高。托管规则即可检测，且把规则评估与调用 Lambda 修复混为一谈，不满足尽快落地。
> - **应选 A**　Config 托管规则原生检查安全组是否对 0.0.0.0/0 开放 SSH，周期触发可及时评估并调用 Lambda 修复，覆盖全账户检测与修复。

**题干**
During a security audit, a company discovered that some security groups allow SSH traffic from 0.0.0.0/0.
A security team must implement a solution to detect and remediate this issue as soon as possible. The company uses one organization in AWS Organizations to manage all the company's AWS accounts.
Which solution will meet these requirements?

**选项文本**
- **A.** Enable AWS Config for all AWS accounts. Use a periodic trigger to activate the vpe-sg-port-restriction- check AWS Config rule. Create an AWS Lambda function to remediate any noncompliant rules.
- **B.** Create an AWS Lambda function in each AWS account to delete all the security group rules. Create an Amazon EventBridge rule to match security group update events or creation events. Set the Lambda function in each account as a target for the rule.
- **C.** Enable AWS Config for all AWS accounts. Create a custom AWS Config rule to run on the restricted- ssh configuration change trigger. Configure the rule to invoke an AWS Lambda function to remediate any noncompliant resources.
- **D.** Create an AWS Systems Manager Automation document in each account to inspect all security groups and to delete noncompliant rules. Use an Amazon EventBridge rule to run the Automation document every hour.

**逐项解析**
- **A ✅ 正确**：Config 托管规则原生检查安全组是否对 0.0.0.0/0 开放 SSH，周期触发可及时评估并调用 Lambda 修复，覆盖全账户检测与修复。
- **B ❌ 错误**：删除所有安全组规则会中断业务；仅匹配创建/更新事件且每账户重复部署，无法持续评估不合规配置。
- **C ❌ 错误（你的选择）**：自定义规则需自写评估逻辑、运维成本更高；托管规则即可检测，且把规则评估与调用 Lambda 修复混为一谈，不满足尽快落地。
- **D ❌ 错误**：每小时轮询的 SSM Automation 延迟大，且需每账户维护，不满足尽快检测修复与持续合规评估。

**你为什么错**
- 你选了 **C**：自定义规则需自写评估逻辑、运维成本更高；托管规则即可检测，且把规则评估与调用 Lambda 修复混为一谈，不满足尽快落地。

**正确思路**：题干要求组织内所有账户尽快检测并修复对 0.0.0.0/0 开放 SSH 的安全组。Config 跨账户启用后用托管规则 vpc-sg-port-restriction-check 周期评估，直接识别此类规则，再配 Lambda 自动修复，无需自写规则逻辑。

**错因分类（主因）**：A 概念/服务分工混淆

#### 05_事件响应 · EventBridge 事件驱动响应（错 3 题）

#### Q237｜正确答案 B、C、E｜你的答案 C、E、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、E**　这些选项可以保留。
> - **错选 F**　X-Ray SDK 埋点要改代码并重新部署，违反‘无需重新部署’，且不解决规则目标未收到事件。
> - **漏选 B**　启用 CloudTrail 并以 S3 为存储，可记录 EventBridge 相关事件供查看追踪，无需改应用。

**题干**
A company has an event-driven JavaScript application. The application uses decoupled AWS managed services that publish, consume, and route events. During application testing, events are not delivered to the target that is specified by an Amazon EventBridge rule.
A DevOps team must provide application testers with additional functionality to view, troubleshoot, and prevent the loss of events without redeployment of the application.
Which combination of steps should the DevOps team take to meet these requirements? (Choose three.)

**选项文本**
- **A.** Launch AWS Device Farm with a standard test environment and project to run a specific build of the application.
- **B.** Create an Amazon S3 bucket. Enable AWS CloudTrail. Create a CloudTrail trail that specifies the S3 bucket as the storage location.
- **C.** Configure the EventBridge rule to use an Amazon Simple Queue Service (Amazon SQS) standard queue as a dead-letter queue.
- **D.** Configure the EventBridge rule to use an Amazon Simple Queue Service (Amazon SQS) FIFO queue as a dead-letter queue.
- **E.** Create a log group in Amazon CloudWatch Logs. Specify the log group as an additional target of the EventBridge rule.
- **F.** Update the application code base to use the AWS X-Ray SDK tracing feature to instrument the code with support for the X-Amzn-Trace-Id header.

**逐项解析**
- **A ❌ 错误**：Device Farm 面向移动设备测试，与 EventBridge 事件排查无关。
- **B ✅ 正确**：启用 CloudTrail 并以 S3 为存储，可记录 EventBridge 相关事件供查看追踪，无需改应用。
- **C ✅ 正确（你的选择）**：EventBridge 支持以 SQS 标准队列作 DLQ，捕获投递失败事件防止丢失。
- **D ❌ 错误**：EventBridge 死信队列仅支持 SQS 标准队列，不支持 FIFO 队列。
- **E ✅ 正确（你的选择）**：把日志组设为规则额外目标可把匹配事件写入 CloudWatch Logs，供测试人员查看排查。
- **F ❌ 错误（你的选择）**：X-Ray SDK 埋点要改代码并重新部署，违反‘无需重新部署’，且不解决规则目标未收到事件；用户选 F 有误。

**你为什么错**
- 你选了 **F**：X-Ray SDK 埋点要改代码并重新部署，违反‘无需重新部署’，且不解决规则目标未收到事件；用户选 F 有误。

**正确思路**：需在不改应用、不重新部署前提下查看、排查并防止事件丢失：CloudTrail 将事件记录到 S3 便于回溯；为 EventBridge 规则配 SQS 标准队列死信队列保存投递失败事件；把 CloudWatch Logs 日志组设为规则额外目标记录事件流。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q305｜正确答案 C｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　规则建在 DevOps 账户、目标为其他账户总线是把事件从 DevOps 发出去，而非汇聚进来。且资源策略应配置在接收方（DevOps）总线上。
> - **应选 C**　更新 DevOps 账户默认事件总线的资源策略允许来自各账户的事件，并在每个账户建规则匹配 Amazon Connect 事件、目标为 DevOps 总线，实现集中接收。

**题干**
A company has several AWS accounts. An Amazon Connect instance runs in each account. The company uses an Amazon EventBridge default event bus in each account for event handling.
A DevOps team needs to receive all the Amazon Connect events in a single DevOps account.
Which solution meets these requirements?

**选项文本**
- **A.** Update the resource-based policy of the default event bus in each account to allow the DevOps account to replay events. Configure an EventBridge rule in the DevOps account that matches Amazon Connect events and has a target of the default event bus in the other accounts.
- **B.** Update the resource-based policy of the default event bus in each account to allow the DevOps account to receive events. Configure an EventBridge rule in the DevOps account that matches Amazon Connect events and has a target of the default event bus in the other accounts.
- **C.** Update the resource-based policy of the default event bus in the DevOps account. Update the policy to allow events to be received from the accounts. Configure an EventBridge rule in each account that matches Amazon Connect events and has a target of the DevOps account's default event bus.
- **D.** Update the resource-based policy of the default event bus in the DevOps account. Update the policy to allow events to be replayed by the accounts. Configure an EventBridge rule in each account that matches Amazon Connect events and has a target of the DevOps account's default event bus.

**逐项解析**
- **A ❌ 错误**：错误。资源策略授权的是 DevOps 账户“重放”事件，与接收跨账户事件无关；且规则建在 DevOps 账户指向其他账户，方向相反。
- **B ❌ 错误（你的选择）**：错误（你选的）。规则建在 DevOps 账户、目标为其他账户总线是把事件从 DevOps 发出去，而非汇聚进来；且资源策略应配置在接收方（DevOps）总线上。
- **C ✅ 正确**：正确。更新 DevOps 账户默认事件总线的资源策略允许来自各账户的事件，并在每个账户建规则匹配 Amazon Connect 事件、目标为 DevOps 总线，实现集中接收。
- **D ❌ 错误**：错误。资源策略写成允许各账户“重放”事件（重放是归档回放功能），并非允许跨账户发送事件；方向正确但授权语义错误。

**你为什么错**
- 你选了 **B**：错误（你选的）。规则建在 DevOps 账户、目标为其他账户总线是把事件从 DevOps 发出去，而非汇聚进来；且资源策略应配置在接收方（DevOps）总线上。

**正确思路**：EventBridge 规则是向目标推送事件：必须在事件产生的各账户建规则指向 DevOps 账户默认事件总线，并在目标（DevOps）总线配置资源策略允许来自这些账户的事件，即 C。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q471｜正确答案 A｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　Lambda 单次执行最长 15 分钟，无法可靠跑完 10–30 分钟脚本。Step Functions 重试不能突破限制，组件更多。
> - **应选 A**　托管 Glue 直接复用 Python 脚本、支持 10–30 分钟运行，事件驱动加 SNS 通知，运维最省。

**题干**
A company runs a data processing pipeline on AWS every day. The pipeline downloads data from an Amazon S3 bucket to Amazon EC2 instances. The company runs a batch analysis process on the downloaded data by manually running a custom Python script. The batch process usually takes 10 to 30 minutes to complete the analysis.
A DevOps engineer wants to modernize the data processing pipeline. The DevOps engineer needs to set up a new event-driven pipeline that sends notifications to the company management when the batch process is finished.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Invoke a Python shell job in AWS Glue to run the custom Python script in response to an Amazon EventBridge rule when a new file is uploaded to the S3 bucket. Use EventBridge and Amazon Simple Notification Service (Amazon SNS) to build an automated workflow that sends notifications to company management when the AWS Glue job finishes running.
- **B.** Run the custom Python script on an EC2 instance when a new file is uploaded to the S3 bucket. Use Amazon EventBridge and Amazon Simple Notification Service (Amazon SNS) to build an automated workflow that sends notifications to company management when the Python script finishes running.
- **C.** Invoke an AWS Lambda function by using AWS Step Functions with a retry mechanism that is based on an S3 event notification when a new file is uploaded to the S3 bucket. Use Amazon EventBridge and Amazon Simple Notification Service (Amazon SNS) to build an automated workflow that sends notifications to company management when the Lambda function finishes running.
- **D.** Run the custom Python script on an EC2 instance by creating a new custom API that points to the Python script. Use Amazon EventBridge and Amazon Simple Notification Service (Amazon SNS) to build an automated workflow that sends notifications to company management when the Python script finishes running.

**逐项解析**
- **A ✅ 正确**：托管 Glue 直接复用 Python 脚本、支持 10–30 分钟运行，事件驱动加 SNS 通知，运维最省。
- **B ❌ 错误**：在 EC2 上运行需自管实例与触发监控，运维开销高于托管 Glue。
- **C ❌ 错误（你的选择）**：Lambda 单次执行最长 15 分钟，无法可靠跑完 10–30 分钟脚本；Step Functions 重试不能突破限制，组件更多。用户选 C 忽略了 Lambda 超时。
- **D ❌ 错误**：自建 API 加 EC2 仍需运维服务器与脚本，运维开销大。

**你为什么错**
- 你选了 **C**：Lambda 单次执行最长 15 分钟，无法可靠跑完 10–30 分钟脚本；Step Functions 重试不能突破限制，组件更多。用户选 C 忽略了 Lambda 超时。

**正确思路**：批处理耗时 10–30 分钟，超过 Lambda 15 分钟上限。AWS Glue Python shell 可直接运行现有脚本且免管理服务器，由 EventBridge 在 S3 新文件上传时触发；Glue 作业状态事件发到 EventBridge，再经 SNS 通知管理层，运维开销最低。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · S3 数据保护与公开访问控制（错 3 题）

#### Q74｜正确答案 D｜你的答案 C｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　对所有主体无条件拒绝读取，会连需要下载制品的账户一起拒绝。显式拒绝优先于允许，给这些账户另写 Allow 也无法恢复访问。
> - **应选 D**　先从上传命令移除 --acl authenticated-read，防止新制品继续向所有 AWS 账户开放，再用桶策略授权指定账户。存量对象也要清理宽泛的 ACL。
>
> AWS 文档　[显式拒绝](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html)

**题干**
A company is using an AWS CodeBuild project to build and package an application. The packages are copied to a shared Amazon S3 bucket before being deployed across multiple AWS accounts.
The buildspec.yml file contains the following:
The DevOps engineer has noticed that anybody with an AWS account is able to download the artifacts.
What steps should the DevOps engineer take to stop this?

**选项文本**
- **A.** Modify the post_build command to use --acl public-read and configure a bucket policy that grants read access to the relevant AWS accounts only.
- **B.** Configure a default ACL for the S3 bucket that defines the set of authenticated users as the relevant AWS accounts only and grants read-only access.
- **C.** Create an S3 bucket policy that grants read access to the relevant AWS accounts and denies read access to the principal “*”.
- **D.** Modify the post_build command to remove --acl authenticated-read and configure a bucket policy that allows read access to the relevant AWS accounts only.

**逐项解析**
- **A ❌ 错误**：改用 public-read 会让所有匿名互联网用户可读，比现状更严重；且 ACL 与桶策略并存的显式授权不受限制，不能收敛访问。
- **B ❌ 错误**：S3 ACL 的 authenticated-users 组是固定预定义组，无法自定义成“仅相关 AWS 账户集合”，不能精确限定读取者。
- **C ❌ 错误（你的选择）**：错选。仅加桶策略拒绝 principal * 并不会撤销对象上已有的 ACL 授权，ACL 授予的读权限独立于桶策略，必须同时去掉 authenticated-read。
- **D ✅ 正确**：移除 --acl authenticated-read 消除对象对全体 AWS 账户的 ACL 授权，再由桶策略明确只允许相关账户读取，正好堵住任意账户下载。

**你为什么错**
- 你选了 **C**：错选。仅加桶策略拒绝 principal * 并不会撤销对象上已有的 ACL 授权，ACL 授予的读权限独立于桶策略，必须同时去掉 authenticated-read。

**正确思路**：问题是构建产物被附上 authenticated-read ACL，使任意 AWS 账户用户可读。需在 buildspec 中移除 --acl authenticated-read 停止公开 ACL，再用桶策略只放行相关账户读取。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q76｜正确答案 D｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘　·　注意题库前提**
> - **错选 B**　Config 要先发现桶、评估配置，再运行补救。它能帮助处理存量桶，但评估到补救之间存在时间差，无法保证在创建瞬间强制配置。
> - **题库选项 D**　题库把 D 当成创建前拦截，但它把上传对象的加密条件用在 CreateBucket 上，无法设置桶默认加密或修复旧桶。新上传对象已默认至少使用 SSE-S3，D 不宜照搬。
>
> AWS 文档　[CreateBucket 请求](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) · [S3 默认加密](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html)

**题干**
A company is using Amazon S3 buckets to store important documents. The company discovers that some S3 buckets are not encrypted. Currently, the company’s IAM users can create new S3 buckets without encryption. The company is implementing a new requirement that all S3 buckets must be encrypted.
A DevOps engineer must implement a solution to ensure that server-side encryption is enabled on all existing S3 buckets and all new S3 buckets. The encryption must be enabled on new S3 buckets as soon as the S3 buckets are created. The default encryption type must be 256-bit Advanced Encryption Standard (AES-256).
Which solution will meet these requirements?

**选项文本**
- **A.** Create an AWS Lambda function that is invoked periodically by an Amazon EventBridge scheduled rule. Program the Lambda function to scan all current S3 buckets for encryption status and to set AES- 256 as the default encryption for any S3 bucket that does not have an encryption configuration.
- **B.** Set up and activate the s3-bucket-server-side-encryption-enabled AWS Config managed rule. Configure the rule to use the AWS-EnableS3BucketEncryption AWS Systems Manager Automation runbook as the remediation action. Manually run the re-evaluation process to ensure that existing S3 buckets are compliant.
- **C.** Create an AWS Lambda function that is invoked by an Amazon EventBridge event rule. Define the rule with an event pattern that matches the creation of new S3 buckets. Program the Lambda function to parse the EventBridge event, check the configuration of the S3 buckets from the event, and set AES- 256 as the default encryption.
- **D.** Configure an IAM policy that denies the s3:CreateBucket action if the s3:x-amz-server-side-encryption condition key has a value that is not AES-256. Create an IAM group for all the company’s IAM users. Associate the IAM policy with the IAM group.

**逐项解析**
- **A ❌ 错误**：周期触发的 Lambda 扫描存在时间窗口，新桶创建后不能立即加密，只是补配置，不满足“创建时即加密”。
- **B ❌ 错误（你的选择）**：错选。Config 托管规则属于检测与修复，自动或手动修复都有触发和评估延迟，还需手动重新评估，无法保证新桶创建瞬间就带 AES-256 加密。
- **C ❌ 错误**：EventBridge 触发 Lambda 同样有事件投递和执行延迟，在函数执行前桶已处于未加密状态，且不能阻止创建。
- **D ✅ 正确**：策略在 CreateBucket 请求阶段拒绝未声明 AES-256 加密的调用，所有 IAM 用户受同一组策略约束，新桶创建即满足加密要求。

**你为什么错**
- 你选了 **B**：错选。Config 托管规则属于检测与修复，自动或手动修复都有触发和评估延迟，还需手动重新评估，无法保证新桶创建瞬间就带 AES-256 加密。

**正确思路**：IAM 策略拒绝不满足 s3:x-amz-server-side-encryption=AES-256 条件的 s3:CreateBucket，在创建请求时即生效，覆盖全部 IAM 用户并强制新桶默认加密，且不依赖事后补救。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q205｜正确答案 D｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　同区域复制只是原样复制对象，不做也不支持按应用差异脱敏，复制出的仍是原始敏感数据。
> - **应选 D**　为每个应用建 Object Lambda 访问点，读取时由各自 Lambda 按需脱敏，共享原始数据桶且满足每应用不同脱敏要求。

**题干**
A company is launching an application that stores raw data in an Amazon S3 bucket. Three applications need to access the data to generate reports. The data must be redacted differently for each application before the applications can access the data.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an S3 bucket for each application. Configure S3 Same-Region Replication (SRR) from the raw data's S3 bucket to each application's S3 bucket. Configure each application to consume data from its own S3 bucket.
- **B.** Create an Amazon Kinesis data stream. Create an AWS Lambda function that is invoked by object creation events in the raw data’s S3 bucket. Program the Lambda function to redact data for each application. Publish the data on the Kinesis data stream. Configure each application to consume data from the Kinesis data stream.
- **C.** For each application, create an S3 access point that uses the raw data's S3 bucket as the destination. Create an AWS Lambda function that is invoked by object creation events in the raw data's S3 bucket. Program the Lambda function to redact data for each application. Store the data in each application's S3 access point. Configure each application to consume data from its own S3 access point.
- **D.** Create an S3 access point that uses the raw data’s S3 bucket as the destination. For each application, create an S3 Object Lambda access point that uses the S3 access point. Configure the AWS Lambda function for each S3 Object Lambda access point to redact data when objects are retrieved. Configure each application to consume data from its own S3 Object Lambda access point

**逐项解析**
- **A ❌ 错误（你的选择）**：错选。同区域复制只是原样复制对象，不做也不支持按应用差异脱敏，复制出的仍是原始敏感数据。
- **B ❌ 错误**：需要引入 Kinesis 流并让应用改为流式消费，属于额外数据管道，且并非应用直接从 S3 取数，改造与管理成本高。
- **C ❌ 错误**：S3 访问点是对桶的虚拟映射，不能直接把脱敏结果“写入访问点”；多应用共用同一目标桶还会相互影响。
- **D ✅ 正确**：为每个应用建 Object Lambda 访问点，读取时由各自 Lambda 按需脱敏，共享原始数据桶且满足每应用不同脱敏要求。

**你为什么错**
- 你选了 **A**：错选。同区域复制只是原样复制对象，不做也不支持按应用差异脱敏，复制出的仍是原始敏感数据。

**正确思路**：S3 Object Lambda 访问点基于同一个 S3 访问点，每次 GET 时调用对应 Lambda 实时脱敏，各应用使用各自访问点即可拿到专属脱敏结果，无需复制或迁移原始数据。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · 补丁基线与 Patch Manager（错 3 题）

#### Q47｜正确答案 A、B、F｜你的答案 A、C、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A、F**　这些选项可以保留。
> - **错选 C**　本地机器应通过 Hybrid Activation 注册并由 IAM 服务角色授权，不推荐也不需要在每台机器创建长期 IAM access key，安全性和管理性都更差。
> - **漏选 B**　给 EC2 实例附加允许 SSM 管理的 IAM 实例角色（instance profile），实例才能被 Systems Manager 纳管打补丁。

**题干**
A company runs an application with an Amazon EC2 and on-premises configuration. A DevOps engineer needs to standardize patching across both environments. Company policy dictates that patching only happens during non-business hours.
Which combination of actions will meet these requirements? (Choose three.)

**选项文本**
- **A.** Add the physical machines into AWS Systems Manager using Systems Manager Hybrid Activations.
- **B.** Attach an IAM role to the EC2 instances, allowing them to be managed by AWS Systems Manager.
- **C.** Create IAM access keys for the on-premises machines to interact with AWS Systems Manager.
- **D.** Run an AWS Systems Manager Automation document to patch the systems every hour
- **E.** Use Amazon EventBridge scheduled events to schedule a patch window.
- **F.** Use AWS Systems Manager Maintenance Windows to schedule a patch window.

**逐项解析**
- **A ✅ 正确（你的选择）**：Hybrid Activations 生成激活码与 ID，把本地物理机注册为 SSM 托管实例，才能与 EC2 统一管理。
- **B ✅ 正确**：给 EC2 实例附加允许 SSM 管理的 IAM 实例角色（instance profile），实例才能被 Systems Manager 纳管打补丁。
- **C ❌ 错误（你的选择）**：错选。本地机器应通过 Hybrid Activation 注册并由 IAM 服务角色授权，不推荐也不需要在每台机器创建长期 IAM access key，安全性和管理性都更差。
- **D ❌ 错误**：每小时运行 Automation 打补丁违背“仅在非业务时段打补丁”的政策，频率也不合理。
- **E ❌ 错误**：EventBridge 定时事件只能触发动作，不能定义补丁窗口、目标与并发控制，应用来创建 Maintenance Window。
- **F ✅ 正确（你的选择）**：Maintenance Windows 可把执行时间限定在非业务时段，并在窗口内运行补丁基线任务，正好符合政策。

**你为什么错**
- 你选了 **C**：错选。本地机器应通过 Hybrid Activation 注册并由 IAM 服务角色授权，不推荐也不需要在每台机器创建长期 IAM access key，安全性和管理性都更差。

**正确思路**：on-prem 机器通过 Systems Manager Hybrid Activations 注册为托管实例，EC2 实例附加 IAM 实例角色以便 SSM 管理，再用 Maintenance Windows 定义非业务时段的补丁窗口执行 Patch Manager 任务。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q118｜正确答案 C、E、F｜你的答案 C、D、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、E**　这些选项可以保留。
> - **错选 D**　监听基线更新事件触发 Run Command 打补丁不符合按计划窗口打补丁的流程，基线更新不代表应立即在所有设备执行，还需额外事件匹配开发，非计划化自动化方案。
> - **漏选 F**　on-prem 用激活码/ID 安装 SSM Agent 并注册，Greengrass 更新 IAM token exchange 角色以部署 SSM Agent，使两类设备都被纳管。

**题干**
A company deploys its corporate infrastructure on AWS across multiple AWS Regions and Availability Zones. The infrastructure is deployed on Amazon EC2 instances and connects with AWS IoT Greengrass devices. The company deploys additional resources on on-premises servers that are located in the corporate headquarters.
The company wants to reduce the overhead involved in maintaining and updating its resources. The company’s DevOps team plans to use AWS Systems Manager to implement automated management and application of patches. The DevOps team confirms that Systems Manager is available in the Regions that the resources are deployed in. Systems Manager also is available in a Region near the corporate headquarters.
Which combination of steps must the DevOps team take to implement automated patch and configuration management across the company’s EC2 instances, IoT devices, and on-premises infrastructure? (Choose three.)

**选项文本**
- **A.** Apply tags to all the EC2 instances, AWS IoT Greengrass devices, and on-premises servers. Use Systems Manager Session Manager to push patches to all the tagged devices.
- **B.** Use Systems Manager Run Command to schedule patching for the EC2 instances, AWS IoT Greengrass devices, and on-premises servers.
- **C.** Use Systems Manager Patch Manager to schedule patching for the EC2 instances, AWS IoT Greengrass devices, and on-premises servers as a Systems Manager maintenance window task.
- **D.** Configure Amazon EventBridge to monitor Systems Manager Patch Manager for updates to patch baselines. Associate Systems Manager Run Command with the event to initiate a patch action for all EC2 instances, AWS IoT Greengrass devices, and on-premises servers.
- **E.** Create an IAM instance profile for Systems Manager. Attach the instance profile to all the EC2 instances in the AWS account. For the AWS IoT Greengrass devices and on-premises servers, create an IAM service role for Systems Manager.
- **F.** Generate a managed-instance activation. Use the Activation Code and Activation ID to install Systems Manager Agent (SSM Agent) on each server in the on-premises environment. Update the AWS IoT Greengrass IAM token exchange role. Use the role to deploy SSM Agent on all the IoT devices.

**逐项解析**
- **A ❌ 错误**：Session Manager 用于建立交互式会话/远程登录，不能用来批量推送补丁，也不覆盖 IoT 设备补丁下发。
- **B ❌ 错误**：Run Command 是执行命令的工具，本身不做周期性调度，自动补丁应配合 Maintenance Window 与 Patch Manager。
- **C ✅ 正确（你的选择）**：Patch Manager 作为维护窗口任务可按基线为 EC2、Greengrass 设备、on-prem 服务器统一执行补丁扫描与安装。
- **D ❌ 错误（你的选择）**：错选。监听基线更新事件触发 Run Command 打补丁不符合按计划窗口打补丁的流程，基线更新不代表应立即在所有设备执行，还需额外事件匹配开发，非计划化自动化方案。
- **E ✅ 正确（你的选择）**：EC2 附加 IAM 实例配置文件，on-prem 与 IoT 设备使用 IAM 服务角色，是各类托管实例访问 SSM 所需的认证方式。
- **F ✅ 正确**：on-prem 用激活码/ID 安装 SSM Agent 并注册，Greengrass 更新 IAM token exchange 角色以部署 SSM Agent，使两类设备都被纳管。

**你为什么错**
- 你选了 **D**：错选。监听基线更新事件触发 Run Command 打补丁不符合按计划窗口打补丁的流程，基线更新不代表应立即在所有设备执行，还需额外事件匹配开发，非计划化自动化方案。

**正确思路**：Patch Manager 以 Maintenance Window 任务的方式统一调度 EC2、Greengrass 设备和 on-prem 托管实例打补丁；EC2 用 IAM 实例配置文件，IoT 与本地设备用对应 IAM 服务角色；on-prem 通过激活码安装 SSM Agent，Greengrass 通过 token exchange 角色部署 SSM Agent。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q333｜正确答案 A｜你的答案 D｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　拆成两个基线后，一次 BaselineOverride 只能指定一个基线，两个来源无法同时生效，需要额外切换和多次运行，复杂度和工作量都高于合为一个基线。
> - **应选 A**　单个自定义基线整合默认 OS 仓库和自定义仓库，运行 AWS-RunPatchBaseline 并通过 BaselineOverride 选用即可，配置与调用都最简洁。

**题干**
A company that uses electronic patient health records runs a fleet of Amazon EC2 instances with an Amazon Linux operating system. The company must continuously ensure that the EC2 instances are running operating system patches and application patches that are in compliance with current privacy regulations. The company uses a custom repository to store application patches.
A DevOps engineer needs to automate the deployment of operating system patches and application patches. The DevOps engineer wants to use both the default operating system patch repository and the custom patch repository.
Which solution will meet these requirements with the LEAST effort?

**选项文本**
- **A.** Use AWS Systems Manager to create a new custom patch baseline that includes the default operating system repository and the custom repository. Run the AWS-RunPatchBaseline document by using the Run command to verify and install patches. Use the BaselineOverride API to configure the new custom patch baseline.
- **B.** Use AWS Direct Connect to integrate the custom repository with the EC2 instances. Use Amazon EventBridge events to deploy the patches.
- **C.** Use the yum-config-manager command to add the custom repository to the /etc/yum.repos.d configuration. Run the yum-config-manager-enable command to activate the new repository.
- **D.** Use AWS Systems Manager to create a patch baseline for the default operating system repository and a second patch baseline for the custom repository. Run the AWS-RunPatchBaseline document by using the Run command to verify and install patches. Use the BaselineOverride API to configure the default patch baseline and the custom patch baseline.

**逐项解析**
- **A ✅ 正确**：单个自定义基线整合默认 OS 仓库和自定义仓库，运行 AWS-RunPatchBaseline 并通过 BaselineOverride 选用即可，配置与调用都最简洁。
- **B ❌ 错误**：Direct Connect 只提供网络连通，EventBridge 只负责事件触发，都不是补丁基线与合规安装的机制，需自建整套流程。
- **C ❌ 错误**：手工用 yum-config-manager 逐台配置仓库，非自动化、无补丁审批基线，也不符合持续合规要求。
- **D ❌ 错误（你的选择）**：错选。拆成两个基线后，一次 BaselineOverride 只能指定一个基线，两个来源无法同时生效，需要额外切换和多次运行，复杂度和工作量都高于合为一个基线。

**你为什么错**
- 你选了 **D**：错选。拆成两个基线后，一次 BaselineOverride 只能指定一个基线，两个来源无法同时生效，需要额外切换和多次运行，复杂度和工作量都高于合为一个基线。

**正确思路**：新建一个自定义补丁基线，同时把默认操作系统仓库与自定义应用仓库加入其中，用 AWS-RunPatchBaseline 配合 BaselineOverride 指定该基线，一次基线覆盖两类补丁源，工作量最小。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · CodeBuild 构建与测试自动化（错 2 题）

#### Q10｜正确答案 C｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　AllowedBuckets 只是项目层的桶限制配置，不会让请求变为已认证，也未授予下载凭证，仍是不认证访问。
> - **应选 C**　桶策略禁止未认证访问，服务角色提供临时凭证，AWS CLI 自动签名请求，安全且符合项目需求。

**题干**
A security review has identified that an AWS CodeBuild project is downloading a database population script from an Amazon S3 bucket using an unauthenticated request. The security team does not allow unauthenticated requests to S3 buckets for this project.
How can this issue be corrected in the MOST secure manner?

**选项文本**
- **A.** Add the bucket name to the AllowedBuckets section of the CodeBuild project settings. Update the build spec to use the AWS CLI to download the database population script.
- **B.** Modify the S3 bucket settings to enable HTTPS basic authentication and specify a token. Update the build spec to use cURL to pass the token and download the database population script.
- **C.** Remove unauthenticated access from the S3 bucket with a bucket policy. Modify the service role for the CodeBuild project to include Amazon S3 access. Use the AWS CLI to download the database population script.
- **D.** Remove unauthenticated access from the S3 bucket with a bucket policy. Use the AWS CLI to download the database population script using an IAM access key and a secret access key.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误。用户选的 A：AllowedBuckets 只是项目层的桶限制配置，不会让请求变为已认证，也未授予下载凭证，仍是不认证访问。
- **B ❌ 错误**：错误。S3 不支持 HTTPS basic authentication 加 token 这种认证方式，方案不可行。
- **C ✅ 正确**：正确。桶策略禁止未认证访问，服务角色提供临时凭证，AWS CLI 自动签名请求，安全且符合项目需求。
- **D ❌ 错误**：错误。在 buildspec 中使用 IAM 访问密钥属于长期凭证，泄露风险高，不如服务角色安全。

**你为什么错**
- 你选了 **A**：错误。用户选的 A：AllowedBuckets 只是项目层的桶限制配置，不会让请求变为已认证，也未授予下载凭证，仍是不认证访问。

**正确思路**：最安全做法是移除 S3 桶的公共/未认证访问，通过 CodeBuild 服务角色授予最小 S3 权限，构建中用 AWS CLI 以临时凭证签名下载脚本，避免长期密钥。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q434｜正确答案 C｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘　·　注意题库前提**
> - **错选 D**　选择 Secrets Manager 可以处理凭证轮换，但仅授权流水线角色使用密钥，没有给执行构建并写出制品的 CodeBuild 角色相应权限。
> - **应选 C**　题库抓住了两点，给 CodeBuild 角色密钥使用权限，并为凭证设置每月轮换。注意 CODEBUILD_KMS_KEY_ID 反映构建使用的密钥，实际应在项目中配置加密密钥。
>
> AWS 文档　[构建环境变量](https://docs.aws.amazon.com/codebuild/latest/userguide/build-env-ref-env-vars.html) · [构建项目配置](https://docs.aws.amazon.com/codebuild/latest/userguide/create-project.html)

**题干**
A company in a highly regulated industry is building an artifact by using AWS CodeBuild and AWS CodePipeline. The company must connect to an external authenticated API during the building process.
The company's DevOps engineer needs to encrypt the build outputs by using an AWS Key Management Service (AWS KMS) key. The external API credentials must be reset each month. The DevOps engineer has created a new key in AWS KMS.
Which solution will meet these requirements?

**选项文本**
- **A.** Store the API credentials in AWS Systems Manager Parameter Store. Update the key policy for the CodeBuild IAM service role to have access to the KMS key. Set CODEBUILD_KMS_KEY_ID as the new key ID.
- **B.** Store the API credentials in AWS Systems Manager Parameter Store. Update the key policy for the CodePipeline IAM service role to have access to the KMS key. Add the key to the pipeline.
- **C.** Store the API credentials in AWS Secrets Manager. Update the key policy for the CodeBuild IAM service role to have access to the KMS key. Set CODEBUILD_KMS_KEY_ID as the new key ID.
- **D.** Store the API credentials in AWS Secrets Manager. Update the key policy for the CodePipeline IAM service role to have access to the KMS key. Add the key to the pipeline.

**逐项解析**
- **A ❌ 错误**：错误。Parameter Store 无原生托管轮换，需自建轮换流程，不满足最小开销；虽 KEY_ID 设置正确，但存凭据服务选错。
- **B ❌ 错误**：错误。Parameter Store 不适合定期轮换；加密构建产物由 CodeBuild 执行，授权 CodePipeline 角色无法让 CodeBuild 使用密钥。
- **C ✅ 正确**：正确。Secrets Manager 可配置每月自动轮换；CODEBUILD_KMS_KEY_ID 指定构建产物加密密钥，密钥策略授权 CodeBuild 服务角色。
- **D ❌ 错误（你的选择）**：错误。用户选的 D：Secrets Manager 正确，但构建产物加密由 CodeBuild 而非 CodePipeline 执行，给 CodePipeline 角色授权并在流水线加密钥不会生效。

**你为什么错**
- 你选了 **D**：错误。用户选的 D：Secrets Manager 正确，但构建产物加密由 CodeBuild 而非 CodePipeline 执行，给 CodePipeline 角色授权并在流水线加密钥不会生效。

**正确思路**：外部 API 凭据需每月重置，Secrets Manager 原生支持定时轮换；构建产物加密由 CodeBuild 通过 CODEBUILD_KMS_KEY_ID 指定密钥，并授权 CodeBuild 服务角色使用该密钥。

**错因分类（主因）**：A 概念/服务分工混淆

#### 02_配置管理与IaC · CloudFormation StackSets（错 2 题）

#### Q63｜正确答案 B｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　SCP 只是权限边界，规定可执行哪些 API，不会主动开启 Config。允许 Config API 调用不等于已启用 Config，还需创建记录器与投递渠道。
> - **应选 B**　服务管理权限的 StackSet 配置为对新账户自动部署，可在新账户创建时自动启用 AWS Config，是官方原生方案。

**题干**
A company has enabled all features for its organization in AWS Organizations. The organization contains 10 AWS accounts. The company has turned on AWS CloudTrail in all the accounts. The company expects the number of AWS accounts in the organization to increase to 500 during the next year. The company plans to use multiple OUs for these accounts.
The company has enabled AWS Config in each existing AWS account in the organization. A DevOps engineer must implement a solution that enables AWS Config automatically for all future AWS accounts that are created in the organization.
Which solution will meet this requirement?

**选项文本**
- **A.** In the organization's management account, create an Amazon EventBridge rule that reacts to a CreateAccount API call. Configure the rule to invoke an AWS Lambda function that enables trusted access to AWS Config for the organization.
- **B.** In the organization's management account, create an AWS CloudFormation stack set to enable AWS Config. Configure the stack set to deploy automatically when an account is created through Organizations.
- **C.** In the organization's management account, create an SCP that allows the appropriate AWS Config API calls to enable AWS Config. Apply the SCP to the root-level OU.
- **D.** In the organization's management account, create an Amazon EventBridge rule that reacts to a CreateAccount API call. Configure the rule to invoke an AWS Systems Manager Automation runbook to enable AWS Config for the account.

**逐项解析**
- **A ❌ 错误**：EventBridge 加 Lambda 只是启用 Config 的组织可信访问，不会在具体账户中启用 Config 记录器和投递渠道，且需自行维护自动化。
- **B ✅ 正确**：服务管理权限的 StackSet 配置为对新账户自动部署，可在新账户创建时自动启用 AWS Config，是官方原生方案。
- **C ❌ 错误（你的选择）**：你选错的选项。SCP 只是权限边界，规定可执行哪些 API，不会主动开启 Config；允许 Config API 调用不等于已启用 Config，还需创建记录器与投递渠道。
- **D ❌ 错误**：EventBridge 加 SSM Automation 需自行编写跨账户自动化并管理执行角色，运维开销高于 StackSet 服务管理权限的自动部署，且要处理扩展到 500 个账户的问题。

**你为什么错**
- 你选了 **C**：你选错的选项。SCP 只是权限边界，规定可执行哪些 API，不会主动开启 Config；允许 Config API 调用不等于已启用 Config，还需创建记录器与投递渠道。

**正确思路**：CloudFormation StackSet 使用服务管理权限（需 Organizations 全部功能并启用 StackSets 可信访问）可自动部署到组织中的所有账户，并支持在通过 Organizations 创建新账户时自动部署，无需自定义触发逻辑，可应对账户增至 500 个和多个 OU。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q382｜正确答案 B｜你的答案 A｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　Account Factory 自定义需先启用 Control Tower 并使用其账户工厂，题干未说明已使用 Control Tower，且其定制主要面向账户创建流程，比服务管理型 StackSet 更重。服务管理型 StackSet 可直接覆盖所有现有和未来账户。
> - **应选 B**　启用 StackSets 可信访问并使用服务管理权限加自动部署，可集中定义一次并传播到现有及未来所有账户，运维效率最高。

**题干**
A company is implementing a standardized security baseline across its AWS accounts. The accounts are in an organization in AWS Organizations.
The company must deploy consistent IAM roles and policies across all existing and future accounts in the organization.
Which solution will meet these requirements with the MOST operational efficiency?

**选项文本**
- **A.** Enable AWS Control Tower in the management account. Configure AWS Control Tower Account Factory customization to deploy the required IAM roles and policies to all accounts.
- **B.** Activate trusted access for AWS CloudFormation StackSets in Organizations. In the management account, create a stack set that has service-managed permissions to deploy the required IAM roles and policies to all accounts. Enable automatic deployment for the stack set.
- **C.** In each member account, create IAM roles that have permissions to create and manage resources. In the management account, create an AWS CloudFormation stack set that has self-managed permissions to deploy the required IAM roles and policies to all accounts. Enable automatic deployment for the stack set.
- **D.** In the management account, create an AWS CodePipeline pipeline. Configure the pipeline to use AWS CloudFormation to automate the deployment of the required IAM roles and policies. Set up cross- account IAM roles to allow CodePipeline to deploy resources in the member accounts.

**逐项解析**
- **A ❌ 错误（你的选择）**：你选错的选项。Account Factory 自定义需先启用 Control Tower 并使用其账户工厂，题干未说明已使用 Control Tower，且其定制主要面向账户创建流程，比服务管理型 StackSet 更重；服务管理型 StackSet 可直接覆盖所有现有和未来账户。
- **B ✅ 正确**：启用 StackSets 可信访问并使用服务管理权限加自动部署，可集中定义一次并传播到现有及未来所有账户，运维效率最高。
- **C ❌ 错误**：自管理权限要求在每个成员账户预先创建 IAM 角色，且无法自动部署到未来新建账户，运维开销更大。
- **D ❌ 错误**：自建 CodePipeline 加跨账户角色部署，需要维护流水线和各账户角色，运维复杂度远高于 StackSet 服务管理权限。

**你为什么错**
- 你选了 **A**：你选错的选项。Account Factory 自定义需先启用 Control Tower 并使用其账户工厂，题干未说明已使用 Control Tower，且其定制主要面向账户创建流程，比服务管理型 StackSet 更重；服务管理型 StackSet 可直接覆盖所有现有和未来账户。

**正确思路**：启用 Organizations 的 StackSets 可信访问后，在管理账户创建服务管理权限的 StackSet 并开启自动部署，可一次性把 IAM 角色和策略部署到所有现有账户，并自动覆盖后续新建账户，无需在各成员账户建角色或维护流水线，运维效率最高。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 02_配置管理与IaC · CloudFormation 自定义资源、宏与模块（错 2 题）

#### Q159｜正确答案 A｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　Fn::GetAtt 只能获取同一模板内已声明资源的属性，不能查询账户中是否已启用 GuardDuty，也无法在创建资源前动态决定是否创建。
> - **应选 A**　自定义资源可调用 Lambda 动态检查并仅在未启用时启用 GuardDuty，避免重复启用导致 StackSet 部署失败。

**题干**
A company manages AWS accounts for application teams in AWS Control Tower. Individual application teams are responsible for securing their respective AWS accounts.
A DevOps engineer needs to enable Amazon GuardDuty for all AWS accounts in which the application teams have not already enabled GuardDuty. The DevOps engineer is using AWS CloudFormation StackSets from the AWS Control Tower management account.
How should the DevOps engineer configure the CloudFormation template to prevent failure during the StackSets deployment?

**选项文本**
- **A.** Create a CloudFormation custom resource that invokes an AWS Lambda function. Configure the Lambda function to conditionally enable GuardDuty if GuardDuty is not already enabled in the accounts.
- **B.** Use the Conditions section of the CloudFormation template to enable GuardDuty in accounts where GuardDuty is not already enabled.
- **C.** Use the CloudFormation Fn::GetAtt intrinsic function to check whether GuardDuty is already enabled. If GuardDuty is not already enabled, use the Resources section of the CloudFormation template to enable GuardDuty.
- **D.** Manually discover the list of AWS account IDs where GuardDuty is not enabled. Use the CloudFormation Fn::ImportValue intrinsic function to import the list of account IDs into the CloudFormation template to skip deployment for the listed AWS accounts.

**逐项解析**
- **A ✅ 正确**：自定义资源可调用 Lambda 动态检查并仅在未启用时启用 GuardDuty，避免重复启用导致 StackSet 部署失败。
- **B ❌ 错误**：Conditions 只能根据模板参数、伪参数等静态值判断，无法查询账户中 GuardDuty 的实际启用状态。
- **C ❌ 错误（你的选择）**：你选错的选项。Fn::GetAtt 只能获取同一模板内已声明资源的属性，不能查询账户中是否已启用 GuardDuty，也无法在创建资源前动态决定是否创建。
- **D ❌ 错误**：Fn::ImportValue 只用于导入其他堆栈导出的值，不能跳过 StackSet 中指定账户的部署；手工发现并维护账户列表也不符合自动化要求。

**你为什么错**
- 你选了 **C**：你选错的选项。Fn::GetAtt 只能获取同一模板内已声明资源的属性，不能查询账户中是否已启用 GuardDuty，也无法在创建资源前动态决定是否创建。

**正确思路**：CloudFormation 模板本身无法探测账户中 GuardDuty 是否已启用。用自定义资源在 StackSet 部署时调用 Lambda，Lambda 通过 GuardDuty API 检查当前账户状态，未启用才执行启用操作；已启用则直接返回成功，从而避免因已启用而报错导致 StackSet 部署失败。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q235｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　S3 资源的 DeletionPolicy 不支持 Empty 取值，合法取值只有 Retain、Delete、Snapshot 等。CloudFormation 不会因该属性自动清空桶，仍需在删除流程中清空对象。
> - **应选 B**　删除失败因桶非空。修改自定义资源 Lambda 在 Delete 请求时递归清空桶，之后再删除桶即可成功。

**题干**
A company has developed a static website hosted on an Amazon S3 bucket. The website is deployed using AWS CloudFormation. The CloudFormation template defines an S3 bucket and a custom resource that copies content into the bucket from a source location.
The company has decided that it needs to move the website to a new location, so the existing CloudFormation stack must be deleted and re-created. However, CloudFormation reports that the stack could not be deleted cleanly.
What is the MOST likely cause and how can the DevOps engineer mitigate this problem for this and future versions of the website?

**选项文本**
- **A.** Deletion has failed because the S3 bucket has an active website configuration. Modify the CloudFormation template to remove the WebsiteConfiguration property from the S3 bucket resource.
- **B.** Deletion has failed because the S3 bucket is not empty. Modify the custom resource's AWS Lambda function code to recursively empty the bucket when RequestType is Delete.
- **C.** Deletion has failed because the custom resource does not define a deletion policy. Add a DeletionPolicy property to the custom resource definition with a value of RemoveOnDeletion.
- **D.** Deletion has failed because the S3 bucket is not empty. Modify the S3 bucket resource in the CloudFormation template to add a DeletionPolicy property with a value of Empty.

**逐项解析**
- **A ❌ 错误**：S3 桶的 WebsiteConfiguration 属性不会阻止桶删除，不是失败原因。
- **B ✅ 正确**：删除失败因桶非空；修改自定义资源 Lambda 在 Delete 请求时递归清空桶，之后再删除桶即可成功。
- **C ❌ 错误**：DeletionPolicy 没有 RemoveOnDeletion 这个取值（合法值为 Retain、Snapshot、Delete 等）；且问题不在自定义资源删除策略，而在桶内对象未清空。
- **D ❌ 错误（你的选择）**：你选错的选项。S3 资源的 DeletionPolicy 不支持 Empty 取值，合法取值只有 Retain、Delete、Snapshot 等；CloudFormation 不会因该属性自动清空桶，仍需在删除流程中清空对象。

**你为什么错**
- 你选了 **D**：你选错的选项。S3 资源的 DeletionPolicy 不支持 Empty 取值，合法取值只有 Retain、Delete、Snapshot 等；CloudFormation 不会因该属性自动清空桶，仍需在删除流程中清空对象。

**正确思路**：自定义资源把内容复制进 S3 桶，删除堆栈时 CloudFormation 先调用自定义资源的 Delete 请求，再删除 S3 桶。S3 要求桶为空才能删除，若自定义资源的 Delete 逻辑没有清空桶中对象，桶删除就会失败，因此应在 Lambda 中判断 RequestType 为 Delete 时递归清空桶。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 02_配置管理与IaC · Organizations 与 Control Tower 账户工厂（错 2 题）

#### Q19｜正确答案 D｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　AWS Config conformance pack 与 account-part-of-organizations 规则用于检测账户是否属于组织，不会设置或更改账户的支持计划，无法解决 Basic→Enterprise 的问题。
> - **应选 D**　在 AFT 部署输入配置中把 aft_feature_enterprise_support 设为 True 并重新部署，AFT 创建新账户时即使用 Enterprise Support。

**题干**
A company uses AWS Organizations and AWS Control Tower to manage all the company's AWS accounts. The company uses the Enterprise Support plan.
A DevOps engineer is using Account Factory for Terraform (AFT) to provision new accounts. When new accounts are provisioned, the DevOps engineer notices that the support plan for the new accounts is set to the Basic Support plan. The DevOps engineer needs to implement a solution to provision the new accounts with the Enterprise Support plan.
Which solution will meet these requirements?

**选项文本**
- **A.** Use an AWS Config conformance pack to deploy the account-part-of-organizations AWS Config rule and to automatically remediate any noncompliant accounts.
- **B.** Create an AWS Lambda function to create a ticket for AWS Support to add the account to the Enterprise Support plan. Grant the Lambda function the support:ResolveCase permission.
- **C.** Add an additional value to the control_tower_parameters input to set the AWSEnterpriseSupport parameter as the organization's management account number.
- **D.** Set the aft_feature_enterprise_support feature flag to True in the AFT deployment input configuration. Redeploy AFT and apply the changes.

**逐项解析**
- **A ❌ 错误（你的选择）**：你选错的选项。AWS Config conformance pack 与 account-part-of-organizations 规则用于检测账户是否属于组织，不会设置或更改账户的支持计划，无法解决 Basic→Enterprise 的问题。
- **B ❌ 错误**：支持计划不是通过创建/解决支持工单变更的，且 Lambda 只有 support:ResolveCase 也无法开通企业支持。
- **C ❌ 错误**：Enterprise Support 不是通过把管理账户号填进 control_tower_parameters 来设置，该参数不支持这种方式。
- **D ✅ 正确**：在 AFT 部署输入配置中把 aft_feature_enterprise_support 设为 True 并重新部署，AFT 创建新账户时即使用 Enterprise Support。

**你为什么错**
- 你选了 **A**：你选错的选项。AWS Config conformance pack 与 account-part-of-organizations 规则用于检测账户是否属于组织，不会设置或更改账户的支持计划，无法解决 Basic→Enterprise 的问题。

**正确思路**：AFT 在部署配置中提供特性开关 aft_feature_enterprise_support；将其设为 True 并重新部署 AFT 后，AFT 在通过 Account Factory 创建新账户时会使用 Enterprise Support 计划。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q163｜正确答案 B、C、F｜你的答案 A、C、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C**　这些选项可以保留。
> - **错选 A**　为 CloudFormation 启用 Organizations 可信访问、使用服务管理权限是 StackSets 的配置，用于批量部署到 OU/账户，不是让账户自助请求定制的机制。
> - **错选 E**　CfCT 用于把模板自动部署到指定 OU 的账户，属于集中推送方案，不是通过 Control Tower 提供给账户请求的服务目录产品。
> - **漏选 B**　创建信任 AWSControlTowerAdmin 的 AWSControlTowerBlueprintAccess 角色并授予 Service Catalog 管理权限，可让 Control Tower 代表账户部署定制产品。
> - **漏选 F**　先创建包含各定制资源的 CloudFormation 模板，作为 Service Catalog 产品的基础。

**题干**
A company has an AWS Control Tower landing zone that manages its organization in AWS Organizations.
The company created an OU structure that is based on the company's requirements. The company's DevOps team has established the core accounts for the solution and an account for all centralized AWS CloudFormation and AWS Service Catalog solutions.
The company wants to offer a series of customizations that an account can request through AWS Control Tower.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Enable trusted access for CloudFormation with Organizations by using service-managed permissions.
- **B.** Create an IAM role that is named AWSControlTowerBlueprintAccess. Configure the role with a trust policy that allows the AWSControlTowerAdmin role in the management account to assume the role. Attach the AWSServiceCatalogAdminFullAccess IAM policy to the AWSControlTowerBlueprintAccess role.
- **C.** Create a Service Catalog product for each CloudFormation template.
- **D.** Create a CloudFormation stack set for each CloudFormation template. Enable automatic deployment for each stack set. Create a CloudFormation stack instance that targets specific OUs.
- **E.** Deploy the Customizations for AWS Control Tower (CfCT) CloudFormation stack.
- **F.** Create a CloudFormation template that contains the resources for each customization.

**逐项解析**
- **A ❌ 错误（你的选择）**：为 CloudFormation 启用 Organizations 可信访问、使用服务管理权限是 StackSets 的配置，用于批量部署到 OU/账户，不是让账户自助请求定制的机制。
- **B ✅ 正确**：创建信任 AWSControlTowerAdmin 的 AWSControlTowerBlueprintAccess 角色并授予 Service Catalog 管理权限，可让 Control Tower 代表账户部署定制产品。
- **C ✅ 正确（你的选择）**：为每个 CloudFormation 模板创建 Service Catalog 产品，账户才能在 Control Tower 中请求这些定制。
- **D ❌ 错误**：StackSet 加自动部署会自动向目标 OU 推送资源，不是由账户按需请求，本题也不需要 StackSets。
- **E ❌ 错误（你的选择）**：你选错的选项。CfCT 用于把模板自动部署到指定 OU 的账户，属于集中推送方案，不是通过 Control Tower 提供给账户请求的服务目录产品。
- **F ✅ 正确**：先创建包含各定制资源的 CloudFormation 模板，作为 Service Catalog 产品的基础。

**你为什么错**
- 你选了 **A**：为 CloudFormation 启用 Organizations 可信访问、使用服务管理权限是 StackSets 的配置，用于批量部署到 OU/账户，不是让账户自助请求定制的机制。
- 你选了 **E**：你选错的选项。CfCT 用于把模板自动部署到指定 OU 的账户，属于集中推送方案，不是通过 Control Tower 提供给账户请求的服务目录产品。

**正确思路**：这是让账户通过 Control Tower 自助请求定制（Service Catalog 产品）的场景：为每个定制创建包含所需资源的 CloudFormation 模板（F），据此创建 Service Catalog 产品（C），并在产品所在账户创建 AWSControlTowerBlueprintAccess 角色，信任管理账户的 AWSControlTowerAdmin 并附加 AWSServiceCatalogAdminFullAccess（B），使 Control Tower 能代表账户部署所选产品。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · AWS Backup 跨区域跨账户备份（错 2 题）

#### Q266｜正确答案 D｜你的答案 C｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　Volume Gateway 提供 iSCSI 块卷，不提供 SMB/NFS 文件共享。且 Volume Gateway 不支持跨区域复制（CRR 是 S3 功能），无法把存储复制到 DR 区域供实例访问。
> - **应选 D**　FSx for NetApp ONTAP 同时支持 SMB 与 NFS，并可通过 SnapMirror 跨区域复制到 DR 区域，满足 Windows/Linux 共享与复制要求。

**题干**
A company is migrating its on-premises Windows applications and Linux applications to AWS. The company will use automation to launch Amazon EC2 instances to mirror the on-premises configurations.
The migrated applications require access to shared storage that uses SMB for Windows and NFS for Linux.
The company is also creating a pilot light disaster recovery (DR) environment in another AWS Region. The company will use automation to launch and configure the EC2 instances in the DR Region. The company needs to replicate the storage to the DR Region.
Which storage solution will meet these requirements?

**选项文本**
- **A.** Use Amazon S3 for the application storage. Create an S3 bucket in the primary Region and an S3 bucket in the DR Region. Configure S3 Cross-Region Replication (CRR) from the primary Region to the DR Region.
- **B.** Use Amazon Elastic Block Store (Amazon EBS) for the application storage. Create a backup plan in AWS Backup that creates snapshots of the EBS volumes that are in the primary Region and replicates the snapshots to the DR Region.
- **C.** Use a Volume Gateway in AWS Storage Gateway for the application storage. Configure Cross-Region Replication (CRR) of the Volume Gateway from the primary Region to the DR Region.
- **D.** Use Amazon FSx for NetApp ONTAP for the application storage. Create an FSx for ONTAP instance in the DR Region. Configure NetApp SnapMirror replication from the primary Region to the DR Region.

**逐项解析**
- **A ❌ 错误**：Amazon S3 是对象存储，不提供 SMB/NFS 文件共享协议，EC2 应用无法按文件共享方式挂载访问。
- **B ❌ 错误**：EBS 是块存储，不能作为多实例共享的 SMB/NFS 文件系统；快照复制仅用于备份恢复，不提供 DR 区域可直接挂载的共享存储。
- **C ❌ 错误（你的选择）**：你选错的选项。Volume Gateway 提供 iSCSI 块卷，不提供 SMB/NFS 文件共享；且 Volume Gateway 不支持跨区域复制（CRR 是 S3 功能），无法把存储复制到 DR 区域供实例访问。
- **D ✅ 正确**：FSx for NetApp ONTAP 同时支持 SMB 与 NFS，并可通过 SnapMirror 跨区域复制到 DR 区域，满足 Windows/Linux 共享与复制要求。

**你为什么错**
- 你选了 **C**：你选错的选项。Volume Gateway 提供 iSCSI 块卷，不提供 SMB/NFS 文件共享；且 Volume Gateway 不支持跨区域复制（CRR 是 S3 功能），无法把存储复制到 DR 区域供实例访问。

**正确思路**：FSx for NetApp ONTAP 同时支持 SMB（Windows）和 NFS（Linux）协议，可作为共享文件存储；并支持 NetApp SnapMirror 跨区域复制到 DR 区域的 FSx for ONTAP，满足 pilot light 环境复制存储的要求。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q271｜正确答案 A、D｜你的答案 B、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　需要修改的是目标（新账户）保管库的访问策略以允许主账户写入，而不是主账户的保管库。主账户保管库策略不影响复制目标。
> - **错选 E**　新账户的 KMS 密钥由新账户自身使用，不需要共享回主账户。真正缺失的是主账户密钥未共享给新账户，以及目标保管库策略未允许主账户。
> - **漏选 A**　修改新账户目标保管库的访问策略允许主账户写入，是跨账户复制的必要条件。
> - **漏选 D**　修改主账户 KMS 密钥的密钥策略，与目标新账户共享密钥，使新账户能解密源端备份进行复制。

**题干**
A company uses an organization in AWS Organizations that has all features enabled. The company uses AWS Backup in a primary account and uses an AWS Key Management Service (AWS KMS) key to encrypt the backups.
The company needs to automate a cross-account backup of the resources that AWS Backup backs up in the primary account. The company configures cross-account backup in the Organizations management account. The company creates a new AWS account in the organization and configures an AWS Backup backup vault in the new account. The company creates a KMS key in the new account to encrypt the backups. Finally, the company configures a new backup plan in the primary account. The destination for the new backup plan is the backup vault in the new account.
When the AWS Backup job in the primary account is invoked, the job creates backups in the primary account. However, the backups are not copied to the new account's backup vault.
Which combination of steps must the company take so that backups can be copied to the new account's backup vault? (Choose two.)

**选项文本**
- **A.** Edit the backup vault access policy in the new account to allow access to the primary account.
- **B.** Edit the backup vault access policy in the primary account to allow access to the new account.
- **C.** Edit the backup vault access policy in the primary account to allow access to the KMS key in the new account.
- **D.** Edit the key policy of the KMS key in the primary account to share the key with the new account.
- **E.** Edit the key policy of the KMS key in the new account to share the key with the primary account.

**逐项解析**
- **A ✅ 正确**：修改新账户目标保管库的访问策略允许主账户写入，是跨账户复制的必要条件。
- **B ❌ 错误（你的选择）**：你选错的选项。需要修改的是目标（新账户）保管库的访问策略以允许主账户写入，而不是主账户的保管库；主账户保管库策略不影响复制目标。
- **C ❌ 错误**：保管库访问策略不用于授予对 KMS 密钥的权限，KMS 权限需通过密钥策略授予。
- **D ✅ 正确**：修改主账户 KMS 密钥的密钥策略，与目标新账户共享密钥，使新账户能解密源端备份进行复制。
- **E ❌ 错误（你的选择）**：你选错的选项。新账户的 KMS 密钥由新账户自身使用，不需要共享回主账户；真正缺失的是主账户密钥未共享给新账户，以及目标保管库策略未允许主账户。

**你为什么错**
- 你选了 **B**：你选错的选项。需要修改的是目标（新账户）保管库的访问策略以允许主账户写入，而不是主账户的保管库；主账户保管库策略不影响复制目标。
- 你选了 **E**：你选错的选项。新账户的 KMS 密钥由新账户自身使用，不需要共享回主账户；真正缺失的是主账户密钥未共享给新账户，以及目标保管库策略未允许主账户。

**正确思路**：跨账户备份复制需要两个授权：源端（主账户）用于加密备份的 KMS 密钥策略必须允许新账户使用（D）；目标端（新账户）的备份保管库访问策略必须允许主账户向其复制备份（A）。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · ECS 与 EKS 容器弹性（错 2 题）

#### Q162｜正确答案 B｜你的答案 A｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　HPA 已配置了最大 Pod 数，立刻扩到最大是症状。HPA 只依据 requests 计算的利用率扩缩，不能修正不合理的资源 requests，无法解决根本原因。
> - **应选 B**　VPA 根据实际使用量调整 Pod 的 CPU/内存 requests，纠正导致 HPA 误判的资源配置，从而解决部署即扩满的问题。

**题干**
A company runs applications in an Amazon Elastic Kubernetes Service (Amazon EKS) cluster. The EKS cluster uses an Application Load Balancer to route traffic to the applications that run in the cluster.
A new application that was migrated to the EKS cluster is performing poorly. All the other applications in the EKS cluster maintain appropriate operation. The new application scales out horizontally to the preconfigured maximum number of pods immediately upon deployment, before any user traffic routes to the web application.
Which solution will resolve the scaling behavior of the web application in the EKS cluster?

**选项文本**
- **A.** Implement the Horizontal Pod Autoscaler in the EKS cluster.
- **B.** Implement the Vertical Pod Autoscaler in the EKS cluster.
- **C.** Implement the Cluster Autoscaler.
- **D.** Implement the AWS Load Balancer Controller in the EKS cluster.

**逐项解析**
- **A ❌ 错误（你的选择）**：你选错的选项。HPA 已配置了最大 Pod 数，立刻扩到最大是症状；HPA 只依据 requests 计算的利用率扩缩，不能修正不合理的资源 requests，无法解决根本原因。
- **B ✅ 正确**：VPA 根据实际使用量调整 Pod 的 CPU/内存 requests，纠正导致 HPA 误判的资源配置，从而解决部署即扩满的问题。
- **C ❌ 错误**：Cluster Autoscaler 负责根据 Pending Pod 扩缩节点，不控制 Pod 数量或资源 requests，不能修复该行为。
- **D ❌ 错误**：AWS Load Balancer Controller 负责为 Ingress/Service 创建管理 ALB/NLB，与 Pod 扩缩容无关。

**你为什么错**
- 你选了 **A**：你选错的选项。HPA 已配置了最大 Pod 数，立刻扩到最大是症状；HPA 只依据 requests 计算的利用率扩缩，不能修正不合理的资源 requests，无法解决根本原因。

**正确思路**：应用在无流量时就立刻扩容到最大 Pod 数，说明 Pod 的 CPU/内存 requests 设置不合理，导致 HPA 按利用率计算时被误触发。Vertical Pod Autoscaler 根据实际资源使用量为 Pod 设置合适的 requests/limits，使横向扩缩容基于真实需求，并改善资源不足导致的性能问题。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q282｜正确答案 A、D｜你的答案 A、B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 B**　metric filter 只能从 CloudWatch Logs 日志事件中提取指标，而 JVM 指标是通过 9404 端口抓取的指标端点，不是日志，采集方式不成立。
> - **漏选 D**　ADOT sidecar 从 9404 端口采集 JVM 指标发布到 Managed Prometheus，再用 target tracking 策略以该指标为目标扩缩 Fargate。

**题干**
A DevOps engineer manages a Java-based application that runs in an Amazon Elastic Container Service (Amazon ECS) cluster on AWS Fargate. Auto scaling has not been configured for the application.
The DevOps engineer has determined that the Java Virtual Machine (JVM) thread count is a good indicator of when to scale the application. The application serves customer traffic on port 8080 and makes JVM metrics available on port 9404.
Application use has recently increased. The DevOps engineer needs to configure auto scaling for the application.
Which solution will meet these requirements with the LEAST operational overhead? (Choose two.)

**选项文本**
- **A.** Deploy the Amazon CloudWatch agent as a container sidecar. Configure the CloudWatch agent to retrieve JVM metrics from port 9404. Create CloudWatch alarms on the JVM thread count metric to scale the application. Add a step scaling policy in Fargate to scale up and scale down based on the CloudWatch alarms.
- **B.** Deploy the Amazon CloudWatch agent as a container sidecar. Configure a metric filter for the JVM thread count metric on the CloudWatch log group for the CloudWatch agent. Add a target tracking policy in Fargate. Select the metric from the metric filter as a scale target.
- **C.** Create an Amazon Managed Service for Prometheus workspace. Deploy AWS Distro for OpenTelemetry as a container sidecar to publish the JVM metrics from port 9404 to the Prometheus workspace. Configure rules for the workspace to use the JVM thread count metric to scale the application. Add a step scaling policy in Fargate. Select the Prometheus rules to scale up and scaling down.
- **D.** Create an Amazon Managed Service for Prometheus workspace. Deploy AWS Distro for OpenTelemetry as a container sidecar to retrieve JVM metrics from port 9404 to publish the JVM metrics from port 9404 to the Prometheus workspace. Add a target tracking policy in Fargate. Select the Prometheus metric as a scale target.

**逐项解析**
- **A ✅ 正确（你的选择）**：CloudWatch agent sidecar 抓取 9404 端口的 JVM 指标，创建 CloudWatch 告警并以 step scaling 策略按告警扩缩 Fargate 任务，符合要求且运维简单。
- **B ❌ 错误（你的选择）**：你选错的选项。metric filter 只能从 CloudWatch Logs 日志事件中提取指标，而 JVM 指标是通过 9404 端口抓取的指标端点，不是日志，采集方式不成立。
- **C ❌ 错误**：采集路径正确，但把 Prometheus 告警规则直接作为 step scaling 的扩缩目标不对；step scaling 需基于 CloudWatch 告警，Prometheus 指标应使用 target tracking 策略。
- **D ✅ 正确**：ADOT sidecar 从 9404 端口采集 JVM 指标发布到 Managed Prometheus，再用 target tracking 策略以该指标为目标扩缩 Fargate。

**你为什么错**
- 你选了 **B**：你选错的选项。metric filter 只能从 CloudWatch Logs 日志事件中提取指标，而 JVM 指标是通过 9404 端口抓取的指标端点，不是日志，采集方式不成立。

**正确思路**：JVM 指标在 9404 端口以 Prometheus 格式暴露，需先用 sidecar 采集：可用 CloudWatch agent 抓取指标并创建 CloudWatch 告警配合 Application Auto Scaling 的 step scaling（A）；也可用 ADOT sidecar 发布到 Amazon Managed Service for Prometheus，再用 target tracking 策略以 Prometheus 指标为目标（D）。两者都以较小运维开销按 JVM 线程数扩缩容。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · 无服务器弹性与异步调用（错 2 题）

#### Q168｜正确答案 C｜你的答案 D｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　可见性超时控制消息何时重新可见，不能指出同一批中哪几条已成功。只改超时仍会在整批失败时重新处理成功的记录。
> - **应选 C**　ReportBatchItemFailures 支持部分批处理响应，函数可只上报失败消息，成功消息无需重试，避免重复处理，同时保留批量并行扩展能力。

**题干**
A DevOps engineer is building a solution that uses Amazon Simple Queue Service (Amazon SQS)
standard queues. The solution also includes an AWS Lambda function and an Amazon DynamoDB table.
The Lambda function pulls content from an SQS queue event source and writes the content to the DynamoDB table.
The solution must maximize the scalability of Lambda and must prevent successfully processed SQS messages from being processed multiple times.
Which solution will meet these requirements?

**选项文本**
- **A.** Decrease the batch window to 1 second when configuring the Lambda function's event source mapping.
- **B.** Decrease the batch size to 1 when configuring the Lambda function's event source mapping.
- **C.** Include the ReportBatchItemFailures value in the FunctionResponseTypes list in the Lambda function's event source mapping.
- **D.** Set the queue visibility timeout on the Lambda function's event source mapping to account for invocation throttling of the Lambda function.

**逐项解析**
- **A ❌ 错误**：缩短 batch window 只降低批处理等待延迟，不解决成功消息重复处理，也不提升扩展性。
- **B ❌ 错误**：把 batch size 设为 1 降低单批重复范围，但牺牲吞吐与扩展效率，不是题目要求的最优方案。
- **C ✅ 正确**：ReportBatchItemFailures 支持部分批处理响应，函数可只上报失败消息，成功消息无需重试，避免重复处理，同时保留批量并行扩展能力。
- **D ❌ 错误（你的选择）**：可见性超时用于避免执行中消息被重复可见，调整它以适配限流只能减少重复投递，无法阻止整批失败重试时成功消息被再次处理；且 SQS 事件源的可见性超时由 Lambda 自动管理；用户误选。

**你为什么错**
- 你选了 **D**：可见性超时用于避免执行中消息被重复可见，调整它以适配限流只能减少重复投递，无法阻止整批失败重试时成功消息被再次处理；且 SQS 事件源的可见性超时由 Lambda 自动管理；用户误选。

**正确思路**：要兼顾 Lambda 最大扩展并避免已成功处理的 SQS 消息重复处理，应在事件源映射开启 ReportBatchItemFailures（FunctionResponseTypes），让函数只返回失败项，Lambda 仅重试失败消息，成功消息不再重复投递。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q465｜正确答案 C、D、F｜你的答案 C、E、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、F**　这些选项可以保留。
> - **错选 E**　读副本用于分担读流量，本 API 主要是写 Aurora，且不能解决连接数配额问题。
> - **漏选 D**　Lambda 的 CPU 与内存成正比，提高内存可加快 CPU 密集任务，降低响应时间。

**题干**
A company deploys an API by using an Application Load Balancer (ALB) that targets an AWS Lambda function. The API takes a list of tasks as an input and typically processes the tasks in 40 seconds. The API is CPU intensive and performs writes to an Amazon Aurora PostgreSQL DB cluster. The API also performs frequent large-scale Amazon S3 object PUT requests to the same prefix of a S3 bucket.
The API usage and the number of input tasks is increasing significantly. The increased demand is causing the API response time to increase, and some API requests fail because the database connection quota is being exceeded. A DevOps engineer must improve the performance of the API.
Which combination of solutions will meet this requirement? (Choose three.)

**选项文本**
- **A.** Deploy a Network Load Balancer (NLB) and set the ALB as the target group for the NLB.
- **B.** Refactor the API to use Amazon API Gateway instead of the ALB.
- **C.** Create an Amazon RDS Proxy and configure the Lambda function to use it to perform database operations.
- **D.** Increase the amount of memory for the Lambda function.
- **E.** Add a read replica for the Aurora DB cluster.
- **F.** Update the Lambda function to distribute S3 object PUT requests to multiple prefixes.

**逐项解析**
- **A ❌ 错误**：在 ALB 前再套 NLB 只改变入口，不增加计算能力，也不解决连接数或 S3 前缀瓶颈。
- **B ❌ 错误**：改用 API Gateway 不解决 CPU、数据库连接或 S3 前缀限制，还需重构。
- **C ✅ 正确（你的选择）**：RDS Proxy 池化并复用数据库连接，避免大量并发 Lambda 耗尽 Aurora 连接配额。
- **D ✅ 正确**：Lambda 的 CPU 与内存成正比，提高内存可加快 CPU 密集任务，降低响应时间。
- **E ❌ 错误（你的选择）**：读副本用于分担读流量，本 API 主要是写 Aurora，且不能解决连接数配额问题；用户误选。
- **F ✅ 正确（你的选择）**：S3 每前缀有请求速率上限，把大流量 PUT 分散到多个前缀可提高聚合写入吞吐。

**你为什么错**
- 你选了 **E**：读副本用于分担读流量，本 API 主要是写 Aurora，且不能解决连接数配额问题；用户误选。

**正确思路**：问题有三：数据库连接配额耗尽、CPU 密集导致响应变慢、同一前缀大量 PUT 受限。故用 RDS Proxy 复用连接；调大 Lambda 内存按比例增加 CPU；把 S3 PUT 分散到多前缀提升写入吞吐。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudTrail 与组织跟踪（错 2 题）

#### Q230｜正确答案 C、E、F｜你的答案 A、C、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 C、F**　这些选项可以保留。
> - **错选 A**　AWS Config 与多账户聚合器不捕获 CloudTrail 管理事件中的 root 登录调用，也不能把日志转发到 CloudWatch Logs。
> - **漏选 E**　CloudTrail 组织跟踪覆盖组织内所有账户，并把事件投递到 CloudWatch Logs，是后续筛选与查询的基础。

**题干**
A company uses AWS Organizations to manage its AWS accounts. The company wants its monitoring system to receive an alert when a root user logs in. The company also needs a dashboard to display any log activity that the root user generates.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Enable AWS Config with a multi-account aggregator. Configure log forwarding to Amazon CloudWatch Logs.
- **B.** Create an Amazon QuickSight dashboard that uses an Amazon CloudWatch Logs query.
- **C.** Create an Amazon CloudWatch Logs metric filter to match root user login events. Configure a CloudWatch alarm and an Amazon Simple Notification Service (Amazon SNS) topic to send alerts to the company's monitoring system.
- **D.** Create an Amazon CloudWatch Logs subscription filter to match root user login events. Configure the filter to forward events to an Amazon Simple Notification Service (Amazon SNS) topic. Configure the SNS topic to send alerts to the company's monitoring system.
- **E.** Create an AWS CloudTrail organization trail. Configure the organization trail to send events to Amazon CloudWatch Logs.
- **F.** Create an Amazon CloudWatch dashboard that uses a CloudWatch Logs Insights query.

**逐项解析**
- **A ❌ 错误（你的选择）**：AWS Config 与多账户聚合器不捕获 CloudTrail 管理事件中的 root 登录调用，也不能把日志转发到 CloudWatch Logs；用户误选。
- **B ❌ 错误**：QuickSight 不是日志活动展示的合适仪表板方案，且未说明日志已进入 CloudWatch Logs 供查询。
- **C ✅ 正确（你的选择）**：在 CloudWatch Logs 上建 metric filter 匹配 root 登录事件，触发告警并通过 SNS 通知监控系统，满足告警要求。
- **D ❌ 错误**：订阅筛选器不能直接以 SNS 为投递目标，需经 Lambda、Firehose 或 OpenSearch；且没有告警状态，告警应由 metric filter 加 alarm 实现。
- **E ✅ 正确**：CloudTrail 组织跟踪覆盖组织内所有账户，并把事件投递到 CloudWatch Logs，是后续筛选与查询的基础。
- **F ✅ 正确（你的选择）**：CloudWatch 仪表板使用 Logs Insights 查询可直接展示 root 用户产生的日志活动，满足仪表板要求。

**你为什么错**
- 你选了 **A**：AWS Config 与多账户聚合器不捕获 CloudTrail 管理事件中的 root 登录调用，也不能把日志转发到 CloudWatch Logs；用户误选。

**正确思路**：组织内检测 root 用户登录并告警、展示活动：创建 CloudTrail 组织跟踪并把事件发送到 CloudWatch Logs；用度量筛选器匹配 root 登录生成指标，配合告警和 SNS 通知；用 CloudWatch 仪表板加 Logs Insights 查询展示日志活动。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q289｜正确答案 B｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　CloudWatch Metrics Insights 只能查询 CloudWatch 指标，不能对 CloudTrail 日志做 SQL 查询，无法满足活动洞察要求。
> - **应选 B**　组织跟踪统一覆盖所有账户并集中投递到管理账户。数据事件覆盖 S3 访问，CloudWatch 异常检测自动发现异常，Athena 直接对日志做 SQL 查询。

**题干**
A large company runs critical workloads in multiple AWS accounts. The AWS accounts are managed under AWS Organizations with all features enabled. The company stores confidential customer data in an Amazon S3 bucket. Access to the S3 bucket requires multiple levels of approval.
The company wants to monitor when the S3 bucket is accessed by using the AWS CLI. The company also wants insights into the various activities performed by other users on all other S3 buckets in the AWS accounts to detect any issues.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an AWS CloudTrail trail that is delivered to Amazon CloudWatch in each AWS account. Enable data events logs for all S3 buckets. Use Amazon GuardDuty for anomaly detection in all the AWS accounts. Use Amazon Athena to perform SQL queries on the custom metrics created from the CloudTrail logs.
- **B.** Create an AWS CloudTrail organization trail that is delivered to Amazon CloudWatch in the Organizations management account. Enable data events logs for all S3 buckets. Use Amazon CloudWatch anomaly detection in all the AWS accounts. Use Amazon Athena to perform SQL queries on the custom metrics created from the CloudTrail logs.
- **C.** Create an AWS CloudTrail organization trail that is delivered to Amazon CloudWatch in the Organizations management account. Enable data events logs for all S3 buckets. Use Amazon CloudWatch anomaly detection in all the AWS accounts. Use Amazon CloudWatch Metrics Insights to perform SQL queries on the custom metrics created from the CloudTrail logs.
- **D.** Create an AWS CloudTrail trail that is delivered to Amazon CloudWatch in each AWS account. Enable data events logs for all S3 buckets. Use a custom solution for anomaly detection in all the AWS accounts. Use Amazon CloudWatch Metrics Insights to perform SQL queries on the custom metrics created from the CloudTrail logs.

**逐项解析**
- **A ❌ 错误**：每账户单独建跟踪不集中，GuardDuty 不是基于 CloudTrail 日志的可定制异常检测，且未说明日志落到 S3 供 Athena 查询。
- **B ✅ 正确**：组织跟踪统一覆盖所有账户并集中投递到管理账户；数据事件覆盖 S3 访问，CloudWatch 异常检测自动发现异常，Athena 直接对日志做 SQL 查询。
- **C ❌ 错误（你的选择）**：CloudWatch Metrics Insights 只能查询 CloudWatch 指标，不能对 CloudTrail 日志做 SQL 查询，无法满足活动洞察要求；用户误选。
- **D ❌ 错误**：逐账户跟踪不够集中，自定义异常检测增加运维负担，且 Metrics Insights 同样不是日志 SQL 查询工具。

**你为什么错**
- 你选了 **C**：CloudWatch Metrics Insights 只能查询 CloudWatch 指标，不能对 CloudTrail 日志做 SQL 查询，无法满足活动洞察要求；用户误选。

**正确思路**：需跨账户集中监控 S3 数据访问并用 SQL 分析：CloudTrail 组织跟踪把日志集中到管理账户 CloudWatch Logs；启用所有 S3 桶的数据事件捕获 CLI 级对象访问；用 CloudWatch 异常检测发现异常活动；用 Athena 对 CloudTrail 日志执行 SQL 查询获取洞察。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch 告警与复合告警（错 2 题）

#### Q141｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　每个数据点代表 1 小时。9/12 要求 12 小时内有 9 小时越界，只有 3 小时越界时不会停机。这里还应选 EC2 停止操作。
> - **应选 B**　3 out of 12 对应 3 小时，not breaching 保证缺失数据不停止实例，EC2 操作可直接停止实例。

**题干**
A company plans to use Amazon CloudWatch to monitor its Amazon EC2 instances. The company needs to stop EC2 instances when the average of the NetworkPacketsIn metric is less than 5 for at least 3 hours in a 12-hour time window. The company must evaluate the metric every hour. The EC2 instances must continue to run if there is missing data for the NetworkPacketsIn metric during the evaluation period.
A DevOps engineer creates a CloudWatch alarm for the NetworkPacketsIn metric. The DevOps engineer configures a threshold value of 5 and an evaluation period of 1 hour.
Which set of additional actions should the DevOps engineer take to meet these requirements?

**选项文本**
- **A.** Configure the Datapoints to Alarm value to be 3 out of 12. Configure the alarm to treat missing data as breaching the threshold. Add an AWS Systems Manager action to stop the instance when the alarm enters the ALARM state.
- **B.** Configure the Datapoints to Alarm value to be 3 out of 12. Configure the alarm to treat missing data as not breaching the threshold. Add an EC2 action to stop the instance when the alarm enters the ALARM state.
- **C.** Configure the Datapoints to Alarm value to be 9 out of 12. Configure the alarm to treat missing data as breaching the threshold. Add an EC2 action to stop the instance when the alarm enters the ALARM state.
- **D.** Configure the Datapoints to Alarm value to be 9 out of 12. Configure the alarm to treat missing data as not breaching the threshold. Add an AWS Systems Manager action to stop the instance when the alarm enters the ALARM state.

**逐项解析**
- **A ❌ 错误**：3 out of 12 正确，但把缺失数据视为 breaching 会在无数据时误触发停止，且停止实例应用 EC2 操作而非 SSM 操作。
- **B ✅ 正确**：3 out of 12 对应 3 小时，not breaching 保证缺失数据不停止实例，EC2 操作可直接停止实例。
- **C ❌ 错误**：9 out of 12 意味着需持续 9 小时低于阈值，不符合至少 3 小时；缺失数据处理和 SSM 操作也不对。
- **D ❌ 错误（你的选择）**：9 out of 12 的门槛理解错误（要求仅为 3 小时），且停止实例应使用 EC2 操作而非 Systems Manager 操作（你选此项）。

**你为什么错**
- 你选了 **D**：9 out of 12 的门槛理解错误（要求仅为 3 小时），且停止实例应使用 EC2 操作而非 Systems Manager 操作（你选此项）。

**正确思路**：1 小时周期、12 小时窗口共 12 个数据点，至少 3 小时低于阈值即 Datapoints to Alarm 为 3 out of 12；缺失数据时实例继续运行，应设为 not breaching；停止 EC2 应使用告警的 EC2 操作。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q288｜正确答案 B｜你的答案 A｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　ApproximateNumberOfMessagesDelayed 只统计设置了延迟投递、尚不可见的消息，不反映积压队列大小，且用 average 不合适。
> - **应选 B**　ApproximateNumberOfMessagesVisible 反映可被消费的积压消息数，sum 加静态阈值配合 1 小时周期可直接告警，并复用现有 SNS，运维效率最高。

**题干**
A DevOps team manages infrastructure for an application. The application uses long-running processes to process items from an Amazon Simple Queue Service (Amazon SQS) queue. The application is deployed to an Auto Scaling group.
The application recently experienced an issue where items were taking significantly longer to process. The queue exceeded the expected size, which prevented various business processes from functioning properly. The application records all logs to a third-party tool.
The team is currently subscribed to an Amazon Simple Notification Service (Amazon SNS) topic that the team uses for alerts. The team needs to be alerted if the queue exceeds the expected size.
Which solution will meet these requirements with the MOST operational efficiency?

**选项文本**
- **A.** Create an Amazon CloudWatch metric alarm with a period of 1 hour and a static threshold to alarm if the average of the ApproximateNumberOfMessagesDelayed metric is greater than the expected value. Configure the alarm to notify the SNS topic.
- **B.** Create an Amazon CloudWatch metric alarm with a period of 1 hour and a static threshold to alarm if the sum of the ApproximateNumberOfMessagesVisible metric is greater than the expected value. Configure the alarm to notify the SNS topic.
- **C.** Create an AWS Lambda function that retrieves the ApproximateNumberOfMessages SQS queue attribute value and publishes the value as a new CloudWatch custom metric. Create an Amazon EventBridge rule that is scheduled to run every 5 minutes and that invokes the Lambda function. Configure a CloudWatch metrics alarm with a period of 1 hour and a static threshold to alarm if the sum of the new custom metric is greater than the expected value.
- **D.** Create an AWS Lambda function that checks the ApproximateNumberOfMessagesDelayed SQS queue attribute and compares the value to a defined expected size in the function. Create an Amazon EventBridge rule that is scheduled to run every 5 minutes and that invokes the Lambda function. When the ApproximateNumberOfMessagesDelayed SQS queue attribute exceeds the expected size, send a notification the SNS topic.

**逐项解析**
- **A ❌ 错误（你的选择）**：ApproximateNumberOfMessagesDelayed 只统计设置了延迟投递、尚不可见的消息，不反映积压队列大小，且用 average 不合适；用户误选。
- **B ✅ 正确**：ApproximateNumberOfMessagesVisible 反映可被消费的积压消息数，sum 加静态阈值配合 1 小时周期可直接告警，并复用现有 SNS，运维效率最高。
- **C ❌ 错误**：用 Lambda 加 EventBridge 定时拉取属性再发布自定义指标，增加了额外组件和维护成本，不如原生 CloudWatch 指标告警高效。
- **D ❌ 错误**：同样依赖自定义 Lambda，且监控的是 Delayed 属性，不能反映实际待处理积压，指标与逻辑均不对。

**你为什么错**
- 你选了 **A**：ApproximateNumberOfMessagesDelayed 只统计设置了延迟投递、尚不可见的消息，不反映积压队列大小，且用 average 不合适；用户误选。

**正确思路**：队列积压导致处理变慢，需要低运维告警：SQS 自带 ApproximateNumberOfMessagesVisible 表示可见待处理消息数，用 CloudWatch 指标告警的 sum 静态阈值即可，超阈值时通过已有 SNS 主题通知。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch 异常检测（错 2 题）

#### Q146｜正确答案 B｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘　·　注意题库前提**
> - **错选 A**　把日志送入数据流、把 Lambda 接到输出端，只搭好了传输路径。A 没有说明如何把日志转换为检测所需的指标、产生异常判断并只对异常启动响应。
> - **应选 B**　旧题用 Firehose 把数据送到 S3，由 Lookout for Metrics 检测指标异常，再经 Lambda 发送事件。该服务已于 2025 年 10 月 10 日停用，此处仅解释历史评分。
>
> AWS 文档　[服务停用说明](https://aws.amazon.com/blogs/machine-learning/transitioning-off-amazon-lookout-for-metrics/)

**题干**
A company uses AWS and has a VPC that contains critical compute infrastructure with predictable traffic patterns. The company has configured VPC flow logs that are published to a log group in Amazon CloudWatch Logs.
The company's DevOps team needs to configure a monitoring solution for the VPC flow logs to identify anomalies in network traffic to the VPC over time. If the monitoring solution detects an anomaly, the company needs the ability to initiate a response to the anomaly.
How should the DevOps team configure the monitoring solution to meet these requirements?

**选项文本**
- **A.** Create an Amazon Kinesis data stream. Subscribe the log group to the data stream. Configure Amazon Kinesis Data Analytics to detect log anomalies in the data stream. Create an AWS Lambda function to use as the output of the data stream. Configure the Lambda function to write to the default Amazon EventBridge event bus in the event of an anomaly finding.
- **B.** Create an Amazon Kinesis Data Firehose delivery stream that delivers events to an Amazon S3 bucket. Subscribe the log group to the delivery stream. Configure Amazon Lookout for Metrics to monitor the data in the S3 bucket for anomalies. Create an AWS Lambda function to run in response to Lookout for Metrics anomaly findings. Configure the Lambda function to publish to the default Amazon EventBridge event bus.
- **C.** Create an AWS Lambda function to detect anomalies. Configure the Lambda function to publish an event to the default Amazon EventBridge event bus if the Lambda function detects an anomaly. Subscribe the Lambda function to the log group.
- **D.** Create an Amazon Kinesis data stream. Subscribe the log group to the data stream. Create an AWS Lambda function to detect log anomalies. Configure the Lambda function to write to the default Amazon EventBridge event bus if the Lambda function detects an anomaly. Set the Lambda function as the processor for the data stream.

**逐项解析**
- **A ❌ 错误（你的选择）**：Kinesis Data Analytics 是流式 SQL 分析，不提供面向日志的机器学习异常检测；Lambda 当输出端也无法自动响应异常；用户误选。
- **B ✅ 正确**：Firehose 把日志可靠送到 S3，Lookout for Metrics 适合对指标做持续异常检测，异常发现可触发 Lambda 并发布到 EventBridge 供响应。
- **C ❌ 错误**：Lambda 订阅日志组自行检测异常缺乏建模能力，且每条日志事件都触发成本高，难以识别随时间变化的异常。
- **D ❌ 错误**：Kinesis 流加 Lambda 自定义检测需自行实现异常算法，运维与准确性都不如托管 Lookout for Metrics。

**你为什么错**
- 你选了 **A**：Kinesis Data Analytics 是流式 SQL 分析，不提供面向日志的机器学习异常检测；Lambda 当输出端也无法自动响应异常；用户误选。

**正确思路**：需要持续基于历史识别 VPC 流日志异常并可触发响应：CloudWatch Logs 经 Firehose 投递到 S3，由 Amazon Lookout for Metrics 对 S3 数据做异常检测，Lambda 响应异常发现并向默认 EventBridge 总线发布事件。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q349｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　LogAnomalyPriority 用 medium，且按每小时异常总和与期望值比较，检测的是全量日志异常而非仅被阻止流量突变，配置逻辑也不符合异常检测告警用法。
> - **应选 A**　针对被阻止请求建立自定义指标，再用异常检测学习基线，仅在被阻止流量异常突变时告警，避免其它日志行为与规则调优造成误报。

**题干**
A company runs a web application on Amazon Elastic Kubernetes Service (Amazon EKS). The company uses Amazon CloudFront to distribute the application. The company recently enabled AWS WAF. The company set up Amazon CloudWatch Logs to send logs to an aws-waf-logs log group.
The company wants a DevOps engineer to receive alerts if there are sudden changes in blocked traffic.
The company does not want to receive alerts for other changes in AWS WAF log behavior. The company will tune AWS WAF rules over time.
The DevOps engineer is currently subscribed to an Amazon Simple Notification Service (Amazon SNS)
topic in the environment.
Which solution will meet these requirements?

**选项文本**
- **A.** Create a CloudWatch Logs metrics filter for blocked requests on the AWS WAF log group to create a custom metric. Create a CloudWatch alarm by using CloudWatch anomaly detection and the published custom metric. Configure the alarm to notify the SNS topic to alert the DevOps engineer.
- **B.** Create a CloudWatch anomaly detector for the log group. Create a CloudWatch alarm by using metrics that the CloudWatch anomaly detector publishes. Use the high setting for the LogAnomalyPriority metric. Configure the alarm to go into alarm state if a static threshold of one anomaly is detected. Configure the alarm to notify the SNS topic to alert the DevOps engineer.
- **C.** Create a CloudWatch metrics filter for counted requests on the AWS WAF log group to create a custom metric. Create a CloudWatch alarm that activates when the sum of blocked requests in the custom metric during a period of 1 hour is greater than a static estimate for the acceptable number of blocked requests in 1 hour. Configure the alarm to notify the SNS topic to alert the DevOps engineer.
- **D.** Create a CloudWatch anomaly detector for the log group. Create a CloudWatch alarm by using metrics that the CloudWatch anomaly detector publishes. Use the medium setting for the LogAnomalyPriority metric. Configure the alarm to go into alarm state if a sum of anomalies over 1 hour is greater than an expected value. Configure the alarm to notify the SNS topic to alert the DevOps engineer.

**逐项解析**
- **A ✅ 正确**：针对被阻止请求建立自定义指标，再用异常检测学习基线，仅在被阻止流量异常突变时告警，避免其它日志行为与规则调优造成误报。
- **B ❌ 错误**：日志异常检测器关注整个日志组的异常，含其它行为；high 优先级加一条异常即告警，不符合只看被阻止流量突变且可调优的要求。
- **C ❌ 错误**：固定 1 小时静态阈值无法适应流量增长和 WAF 规则调整，容易误报或漏报。
- **D ❌ 错误（你的选择）**：LogAnomalyPriority 用 medium，且按每小时异常总和与期望值比较，检测的是全量日志异常而非仅被阻止流量突变，配置逻辑也不符合异常检测告警用法；用户误选。

**你为什么错**
- 你选了 **D**：LogAnomalyPriority 用 medium，且按每小时异常总和与期望值比较，检测的是全量日志异常而非仅被阻止流量突变，配置逻辑也不符合异常检测告警用法；用户误选。

**正确思路**：只需在被阻止流量突变时告警，且 WAF 规则会持续调整：用 metric filter 从 WAF 日志组提取被阻止请求生成自定义指标，再用 CloudWatch 异常检测建告警并通过 SNS 通知，可自适应正常波动与规则调整。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · 实时日志处理管道（错 2 题）

#### Q62｜正确答案 D｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　登录记录先作为日志事件到达，不能直接当成指标告警。再引入队列和工作实例来安排清理，也增加了需要维护的组件。
> - **应选 D**　CloudWatch Logs 订阅 Lambda 实时处理登录事件并为实例打标签，EventBridge 每日定时 Lambda 清理带标签实例，自动满足 24 小时要求。

**题干**
A production account has a requirement that any Amazon EC2 instance that has been logged in to manually must be terminated within 24 hours. All applications in the production account are using Auto Scaling groups with the Amazon CloudWatch Logs agent configured.
How can this process be automated?

**选项文本**
- **A.** Create a CloudWatch Logs subscription to an AWS Step Functions application. Configure an AWS Lambda function to add a tag to the EC2 instance that produced the login event and mark the instance to be decommissioned. Create an Amazon EventBridge rule to invoke a second Lambda function once a day that will terminate all instances with this tag.
- **B.** Create an Amazon CloudWatch alarm that will be invoked by the login event. Send the notification to an Amazon Simple Notification Service (Amazon SNS) topic that the operations team is subscribed to, and have them terminate the EC2 instance within 24 hours.
- **C.** Create an Amazon CloudWatch alarm that will be invoked by the login event. Configure the alarm to send to an Amazon Simple Queue Service (Amazon SQS) queue. Use a group of worker instances to process messages from the queue, which then schedules an Amazon EventBridge rule to be invoked.
- **D.** Create a CloudWatch Logs subscription to an AWS Lambda function. Configure the function to add a tag to the EC2 instance that produced the login event and mark the instance to be decommissioned. Create an Amazon EventBridge rule to invoke a daily Lambda function that terminates all instances with this tag.

**逐项解析**
- **A ❌ 错误**：CloudWatch Logs 订阅不能以 Step Functions 为直接目标，需经 Lambda 等；引入 Step Functions 也不必要。
- **B ❌ 错误**：告警加 SNS 通知运维人工终止，依赖人工且无法保证 24 小时内完成，不满足自动化要求。
- **C ❌ 错误（你的选择）**：CloudWatch alarm 不能由登录日志事件直接触发；用 SQS 加工作实例池再调度 EventBridge 过度复杂且不可靠；用户误选。
- **D ✅ 正确**：CloudWatch Logs 订阅 Lambda 实时处理登录事件并为实例打标签，EventBridge 每日定时 Lambda 清理带标签实例，自动满足 24 小时要求。

**你为什么错**
- 你选了 **C**：CloudWatch alarm 不能由登录日志事件直接触发；用 SQS 加工作实例池再调度 EventBridge 过度复杂且不可靠；用户误选。

**正确思路**：需自动发现手动登录并保证 24 小时内终止实例：CloudWatch Logs 订阅筛选登录事件并触发 Lambda 给对应实例打标签，再由 EventBridge 每日定时调用 Lambda 终止带该标签的所有实例，全程无需人工。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q478｜正确答案 B、D、F｜你的答案 A、D、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 D**　这些选项可以保留。
> - **错选 A**　awsfirelens 需要额外配置日志路由和 Firehose 目标，container insights 与 enhanced observability 与日志投递 S3 无关。
> - **错选 E**　目标组没有访问日志开关，ECS 服务也不直接向 S3 写日志，访问日志只能由负载均衡器发出。
> - **漏选 B**　awslogs 驱动把容器应用日志发送到 CloudWatch Logs，是后续订阅 Firehose 的基础。
> - **漏选 F**　CloudWatch Logs 订阅筛选器将日志实时转发到 Firehose，Firehose 投递 S3，实现近实时分析。

**题干**
A company uses an Amazon Elastic Container Service (Amazon ECS) cluster that runs on Amazon EC2 instances to run a workload. The company wants to run multiple ECS services in the cluster. The architecture includes an Application Load Balancer (ALB) in the frontend and multiple target groups that route traffic.
A DevOps engineer must collect application and access logs. The DevOps engineer needs to send the logs to an Amazon S3 bucket to support near real-time analysis.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Ensure that the ECS cluster is running on EC2 instances that have the latest version of the Amazon ECS agent installed. Enable container insight logging and configure enhanced observability on the cluster. Change the logging driver in the ECS task definition to awsfirelens.
- **B.** Install the Amazon CloudWatch Logs agent on the EC2 instances. Change the logging driver in the ECS task definition to awslogs.
- **C.** Use Amazon EventBridge to schedule an AWS Lambda function to run every 60 seconds. Configure the function to run the Amazon CloudWatch Logs create-export-task command. Point the output to the logging S3 bucket.
- **D.** Update the bucket policy on the S3 logging bucket to allow an Application Load Balancer (ALB) to write to the bucket. Enable the access logging attribute on the ALB. Set the S3 logging bucket as the log destination. Activate access logging on the ALB. Point the ALB directly to the logging S3 bucket.
- **E.** Update the bucket policy on the S3 logging bucket to allow the ECS services that run on the cluster to write to the bucket. Activate access logging on the target groups that the ECS services use. Send the logs directly to the logging S3 bucket.
- **F.** Create an Amazon Data Firehose delivery stream. Set the logging S3 bucket as the destination. Create an Amazon CloudWatch Logs subscription filter for Firehose.

**逐项解析**
- **A ❌ 错误（你的选择）**：awsfirelens 需要额外配置日志路由和 Firehose 目标，container insights 与 enhanced observability 与日志投递 S3 无关；用户误选。
- **B ✅ 正确**：awslogs 驱动把容器应用日志发送到 CloudWatch Logs，是后续订阅 Firehose 的基础。
- **C ❌ 错误**：每 60 秒用 Lambda 执行 create-export-task 属批量导出，延迟大、成本高，不属于近实时方案。
- **D ✅ 正确（你的选择）**：更新 S3 桶策略允许 ALB 写入，开启 ALB 访问日志并把日志桶设为目的地，可直接采集前端访问日志。
- **E ❌ 错误（你的选择）**：目标组没有访问日志开关，ECS 服务也不直接向 S3 写日志，访问日志只能由负载均衡器发出；用户误选。
- **F ✅ 正确**：CloudWatch Logs 订阅筛选器将日志实时转发到 Firehose，Firehose 投递 S3，实现近实时分析。

**你为什么错**
- 你选了 **A**：awsfirelens 需要额外配置日志路由和 Firehose 目标，container insights 与 enhanced observability 与日志投递 S3 无关；用户误选。
- 你选了 **E**：目标组没有访问日志开关，ECS 服务也不直接向 S3 写日志，访问日志只能由负载均衡器发出；用户误选。

**正确思路**：需采集 ECS 应用日志和 ALB 访问日志送到 S3 支持近实时分析：任务定义用 awslogs 驱动把容器日志送到 CloudWatch Logs，再经订阅筛选器转发到 Firehose 投递 S3；ALB 开启访问日志直接写入 S3。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 05_事件响应 · ECS 与 EKS 故障排查（错 2 题）

#### Q332｜正确答案 B｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　缩短间隔后，检查会在应用还没启动完成时更快累计失败次数，任务反而更早被替换。需要延长的是启动阶段的健康检查宽限期。
> - **应选 B**　延长健康检查宽限期给新任务更多启动时间，避免未就绪就被回收。

**题干**
A company runs a website by using an Amazon Elastic Container Service (Amazon ECS) service that is connected to an Application Load Balancer (ALB). The service was in a steady state with tasks responding to requests successfully.
A DevOps engineer updated the task definition with a new container image and deployed the new task definition to the service. The DevOps engineer noticed that the service is frequently stopping and starting new tasks because the ALB health checks are failing.
What should the DevOps engineer do to troubleshoot the failed deployment?

**选项文本**
- **A.** Ensure that a security group associated with the service allows traffic from the ALB.
- **B.** Increase the ALB health check grace period for the service.
- **C.** Increase the service minimum healthy percent setting.
- **D.** Decrease the ALB health check interval.

**逐项解析**
- **A ❌ 错误**：原服务已稳定处理请求，说明安全组已放行 ALB 流量；换镜像不改变安全组，不是根因。
- **B ✅ 正确**：延长健康检查宽限期给新任务更多启动时间，避免未就绪就被回收。
- **C ❌ 错误**：minimum healthy percent 只控制部署期间保留多少旧任务，不能阻止新任务因健康检查失败被终止。
- **D ❌ 错误（你的选择）**：缩短检查间隔会让检查更频繁、更早判失败，加剧停止重启，方向相反；用户选了 D。

**你为什么错**
- 你选了 **D**：缩短检查间隔会让检查更频繁、更早判失败，加剧停止重启，方向相反；用户选了 D。

**正确思路**：新镜像任务启动/就绪比旧版慢，ALB 健康检查未通过就被判不健康，ECS 因而反复停止重建任务。提高服务的 health check grace period，可让新任务在宽限期内不被健康检查判失败，稳定完成部署。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q396｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　OIDC provider 用于 IRSA 给 Pod 授 IAM 角色，与节点加入无关。
> - **应选 A**　排除 VPC 子网与 172.17.0.0/16 重叠，消除地址冲突，节点才能注册到集群。

**题干**
A DevOps engineer successfully creates an Amazon Elastic Kubernetes Service (Amazon EKS) cluster that includes managed node groups. When the DevOps engineer tries to add node groups to the cluster, the cluster returns an error that states, "NodeCreationFailure: Instances failed to join the Kubernetes cluster." The DevOps engineer confirms that the EC2 worker nodes are running and that the EKS cluster is in an active state.
How should the DevOps engineer troubleshoot this issue?

**选项文本**
- **A.** Ensure that the EKS cluster's VPC subnets do not overlap with the 172.17.0.0/16 CIDR range.
- **B.** Use kubectl to update the kubeconfig file to use the credentials that created the cluster.
- **C.** Run the AWSSupport-TroubleshootEKSWorkerNode runbook.
- **D.** Create an AWS Identity and Access Management (IAM) OpenID Connect (OIDC) provider for the cluster.

**逐项解析**
- **A ✅ 正确**：排除 VPC 子网与 172.17.0.0/16 重叠，消除地址冲突，节点才能注册到集群。
- **B ❌ 错误**：kubeconfig 凭据只影响 kubectl 管理访问，不影响 EC2 节点自动加入。
- **C ❌ 错误**：该 runbook 是辅助排查工具，未直接定位并修复 CIDR 冲突根因，需额外支持流程。
- **D ❌ 错误（你的选择）**：OIDC provider 用于 IRSA 给 Pod 授 IAM 角色，与节点加入无关；用户选 D 混淆了集群认证与节点网络。

**你为什么错**
- 你选了 **D**：OIDC provider 用于 IRSA 给 Pod 授 IAM 角色，与节点加入无关；用户选 D 混淆了集群认证与节点网络。

**正确思路**：EKS 默认 Pod 网络 CIDR 为 172.17.0.0/16。若集群 VPC 子网与之重叠，节点加入时发生 CIDR/IP 冲突，出现 NodeCreationFailure。确保子网不与该范围重叠即可让工作节点成功加入集群。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 05_事件响应 · 安全事件响应（错 2 题）

#### Q432｜正确答案 B、E｜你的答案 A、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 A**　GuardDuty S3 Protection 关注异常访问行为。没有发现可疑访问，并不代表照片已经通过恶意软件扫描，因而不能把这类发现作为放行条件。
> - **漏选 B**　配合对象标签使用基于标签的访问控制（TBAC），只允许读取扫描结果为无威胁的对象，阻止未扫描或含威胁的照片被其他用户访问。

**题干**
A DevOps engineer is building a photo sharing website that gives users the ability to upload photos and to view photos that other users share. Users upload photos to an Amazon S3 bucket by using presigned URLs.
The DevOps engineer must ensure that photos are scanned for malware before the website returns the photos to other users.
Which combination of steps will meet these requirements? (Choose two.)

**选项文本**
- **A.** Enable Amazon GuardDuty S3 Protection. Create an AWS Lambda function to process S3 Protection findings and block access to any referenced objects.
- **B.** Create a bucket policy for the S3 bucket. Update the IAM role that the website uses to restrict access to uploaded photos by using tag-based access control (TBAC).
- **C.** Create a resource-based policy for the S3 bucket. Restrict access to uploaded photos by using the aws:SecureTransport condition key.
- **D.** Enable Amazon Macie. Create an AWS Lambda function to process Macie findings and delete any referenced objects that contain malware.
- **E.** Enable Amazon GuardDuty Malware Protection for S3 with object tagging.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误（你选的）。GuardDuty S3 Protection 检测异常访问行为，不扫描对象是否含恶意软件，其 findings 无法作为照片安全的依据，也不能保证扫描后才放行。
- **B ✅ 正确**：正确。配合对象标签使用基于标签的访问控制（TBAC），只允许读取扫描结果为无威胁的对象，阻止未扫描或含威胁的照片被其他用户访问。
- **C ❌ 错误**：错误。aws:SecureTransport 只强制 HTTPS 传输，与恶意软件扫描结果无关，无法阻止未扫描照片被返回。
- **D ❌ 错误**：错误。Macie 用于发现 PII 等敏感数据而非恶意软件，按 findings 删除对象也无法实现“先扫描再放行”。
- **E ✅ 正确（你的选择）**：正确。启用 GuardDuty Malware Protection for S3 对象标签后，新上传对象自动扫描并写入扫描状态标签，供访问控制判断。

**你为什么错**
- 你选了 **A**：错误（你选的）。GuardDuty S3 Protection 检测异常访问行为，不扫描对象是否含恶意软件，其 findings 无法作为照片安全的依据，也不能保证扫描后才放行。

**正确思路**：GuardDuty Malware Protection for S3 对新上传对象做恶意软件扫描并打上扫描结果标签（E）；再通过存储桶策略和网站 IAM 角色的标签级访问控制，仅允许访问标记为无威胁的对象（B），扫描通过前不放行。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q480｜正确答案 C｜你的答案 D｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　Security Hub 可以集中查看发现，但仍需接入能识别挖矿行为的检测服务。如果只对这一种发现做响应，先汇聚再转发多了一层配置。
> - **应选 C**　GuardDuty 直接检测挖矿 finding 并推 EventBridge，事件驱动 Lambda 终止实例，最快且开发量最少。

**题干**
A DevOps engineer must implement a solution that immediately terminates Amazon EC2 instances in Auto Scaling groups when cryptocurrency mining activity is detected.
Which solution will meet these requirements with the LEAST development effort?

**选项文本**
- **A.** Configure Amazon Route 53 to send query logs directly to Amazon CloudWatch Logs. Create an AWS Lambda function that runs every 5 minutes and checks the query logs for domains related to cryptocurrency activity. If the domains are found, terminate the identified EC2 instances.
- **B.** Configure VPC Flow Logs to send flow logs to an Amazon S3 bucket. Create an AWS Lambda function that runs every 5 minutes and invokes an Amazon Athena query to find IP addresses associated with cryptocurrency activity. If the IP addresses are found, terminate the identified EC2 instances.
- **C.** Enable Amazon GuardDuty Monitor EC2 findings. Create an Amazon EventBridge rule with GuardDuty as the event source. Create an AWS Lambda function that is triggered by the EventBridge rule. Configure the Lambda function to parse the event and terminate the identified EC2 instances.
- **D.** Enable AWS Security Hub. Monitor EC2 findings. Create an Amazon EventBridge rule with Security Hub as the event source. Create an AWS Lambda function that is triggered by the EventBridge rule. Configure the Lambda function to parse the event and terminate the identified EC2 instances.

**逐项解析**
- **A ❌ 错误**：Route53 查询日志仅覆盖 DNS，无法可靠识别全部挖矿行为；5 分钟轮询不满足立即终止且需自研检测。
- **B ❌ 错误**：Flow Logs 落 S3 再 5 分钟一次 Athena 查询延迟大、开发运维量大。
- **C ✅ 正确**：GuardDuty 直接检测挖矿 finding 并推 EventBridge，事件驱动 Lambda 终止实例，最快且开发量最少。
- **D ❌ 错误（你的选择）**：Security Hub 只聚合发现，需先接入 GuardDuty 等检测源；多一层配置与成本，开发量更大。用户选 D 多绕了一层。

**你为什么错**
- 你选了 **D**：Security Hub 只聚合发现，需先接入 GuardDuty 等检测源；多一层配置与成本，开发量更大。用户选 D 多绕了一层。

**正确思路**：GuardDuty 内置威胁检测可识别 EC2 挖矿活动（CryptoCurrency 类 finding），并自动发布到 EventBridge；用 EventBridge 规则触发 Lambda 解析实例 ID 并终止实例，立即响应且几乎无需自研检测逻辑，开发量最少。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · 漏洞扫描与 Inspector（错 2 题）

#### Q238｜正确答案 A、E｜你的答案 D、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 D**　为每个扫描前仓库各建一条 CodePipeline 加 CodeBuild，仓库越多流水线越多，配置与维护开销明显高于事件驱动的 Lambda 方案。
> - **漏选 A**　集中一套扫描前/后仓库并用资源策略按组织授权，管理点单一，扫描前后仓库分离且无需逐账户维护。

**题干**
A company is migrating its container-based workloads to an AWS Organizations multi-account environment. The environment consists of application workload accounts that the company uses to deploy and run the containerized workloads. The company has also provisioned a shared services account for shared workloads in the organization.
The company must follow strict compliance regulations. All container images must receive security scanning before they are deployed to any environment. Images can be consumed by downstream deployment mechanisms after the images pass a scan with no critical vulnerabilities. Pre-scan and post- scan images must be isolated from one another so that a deployment can never use pre-scan images.
A DevOps engineer needs to create a strategy to centralize this process.
Which combination of steps will meet these requirements with the LEAST administrative overhead?
(Choose two.)

**选项文本**
- **A.** Create Amazon Elastic Container Registry (Amazon ECR) repositories in the shared services account: one repository for each pre-scan image and one repository for each post-scan image. Configure Amazon ECR image scanning to run on new image pushes to the pre-scan repositories. Use resource- based policies to grant the organization write access to the pre-scan repositories and read access to the post-scan repositories.
- **B.** Create pre-scan Amazon Elastic Container Registry (Amazon ECR) repositories in each account that publishes container images. Create repositories for post-scan images in the shared services account. Configure Amazon ECR image scanning to run on new image pushes to the pre-scan repositories. Use resource-based policies to grant the organization read access to the post-scan repositories.
- **C.** Configure image replication for each image from the image's pre-scan repository to the image's post- scan repository.
- **D.** Create a pipeline in AWS CodePipeline for each pre-scan repository. Create a source stage that runs when new images are pushed to the pre-scan repositories. Create a stage that uses AWS CodeBuild as the action provider. Write a buildspec.yaml definition that determines the image scanning status and pushes images without critical vulnerabilities to the post-scan repositories.
- **E.** Create an AWS Lambda function. Create an Amazon EventBridge rule that reacts to image scanning completed events and invokes the Lambda function. Write function code that determines the image scanning status and pushes images without critical vulnerabilities to the post-scan repositories.

**逐项解析**
- **A ✅ 正确**：集中一套扫描前/后仓库并用资源策略按组织授权，管理点单一，扫描前后仓库分离且无需逐账户维护。
- **B ❌ 错误**：各发布账户分别建扫描前仓库，仓库与策略分散在多个账户，管理开销大，隔离与统一治理也不如集中式。
- **C ❌ 错误**：只做镜像复制不能判断扫描结果，无法保证只有通过扫描的镜像流入扫描后仓库。
- **D ❌ 错误（你的选择）**：错选。为每个扫描前仓库各建一条 CodePipeline 加 CodeBuild，仓库越多流水线越多，配置与维护开销明显高于事件驱动的 Lambda 方案。
- **E ✅ 正确（你的选择）**：EventBridge 捕获 ECR 扫描完成事件触发 Lambda 校验无严重漏洞后再推送到扫描后仓库，按事件自动执行，运维负担最小。

**你为什么错**
- 你选了 **D**：错选。为每个扫描前仓库各建一条 CodePipeline 加 CodeBuild，仓库越多流水线越多，配置与维护开销明显高于事件驱动的 Lambda 方案。

**正确思路**：在共享服务账户集中建扫描前/扫描后 ECR 仓库，推送即扫描，资源策略按组织授权写入/读取，天然隔离扫描前后镜像；由 EventBridge 监听扫描完成事件触发 Lambda，仅把无严重漏洞镜像推入扫描后仓库，无服务器、维护开销最低。

**错因分类（主因）**：B 机制细节/配置边界不清

#### Q312｜正确答案 A｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　基础扫描在推送时发现的主要是操作系统包漏洞。以后才披露的依赖漏洞不会因为这次推送自动被持续复查。
> - **应选 A**　增强扫描自动对私有仓库镜像做持续、定期漏洞扫描，检测软件包漏洞并按严重程度出报告，满足常规扫描要求。

**题干**
A company uses Amazon Elastic Container Registry (Amazon ECR) private registries to store container images.
A DevOps team needs to ensure that the container images are regularly scanned for software package vulnerabilities.
Which solution will meet this requirement?

**选项文本**
- **A.** Enable enhanced scanning for private registries in Amazon ECR.
- **B.** Enable basic continuous scanning for private registries in Amazon ECR.
- **C.** Create an AWS System Manager Automation document to scan images by using the AWS SDK. Configure the Automation document to run when a new image is pushed to an ECR registry.
- **D.** Create an AWS Lambda function that scans all images in Amazon ECR by using the AWS SDK. Create an Amazon EventBridge rule to invoke the Lambda function each day.

**逐项解析**
- **A ✅ 正确**：增强扫描自动对私有仓库镜像做持续、定期漏洞扫描，检测软件包漏洞并按严重程度出报告，满足常规扫描要求。
- **B ❌ 错误（你的选择）**：错选。基础扫描仅在推送时扫一次，且主要针对操作系统包漏洞，不支持持续或定期重扫，也不覆盖软件包漏洞的常规扫描。
- **C ❌ 错误**：自建 SSM Automation 调用 SDK 扫描需要自行实现扫描逻辑，维护成本高，且不是 ECR 原生扫描能力。
- **D ❌ 错误**：每天用 Lambda 调 SDK 扫描所有镜像同样要自建漏洞检测与调度，开发维护开销大，且非持续触发。

**你为什么错**
- 你选了 **B**：错选。基础扫描仅在推送时扫一次，且主要针对操作系统包漏洞，不支持持续或定期重扫，也不覆盖软件包漏洞的常规扫描。

**正确思路**：ECR 增强扫描由 Amazon Inspector 驱动，推送时自动扫描并在之后持续/定期重扫，覆盖操作系统与软件包漏洞，原生集成且运维成本低。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 06_安全与合规 · 策略即代码与持续合规（错 2 题）

#### Q52｜正确答案 B｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　Inspector 没有按 EBS 加密状态判定合规的规则。CloudFormation 模板只是部署定义，不能保证持续评估，也不会自动覆盖新账户合规状态。
> - **应选 B**　Config 组织规则检查 EBS 加密并给未加密卷标记不合规，SCP 阻止关闭或删除 Config，保证检查始终存在并自动部署到各账户。

**题干**
A company uses AWS Organizations to manage multiple accounts. Information security policies require that all unencrypted Amazon EBS volumes be marked as non-compliant. A DevOps engineer needs to automatically deploy the solution and ensure that this compliance check is always present.
Which solution will accomplish this?

**选项文本**
- **A.** Create an AWS CloudFormation template that defines an AWS Inspector rule to check whether EBS encryption is enabled. Save the template to an Amazon S3 bucket that has been shared with all accounts within the company. Update the account creation script pointing to the CloudFormation template in Amazon S3.
- **B.** Create an AWS Config organizational rule to check whether EBS encryption is enabled and deploy the rule using the AWS CLI. Create and apply an SCP to prohibit stopping and deleting AWS Config across the organization.
- **C.** Create an SCP in Organizations. Set the policy to prevent the launch of Amazon EC2 instances without encryption on the EBS volumes using a conditional expression. Apply the SCP to all AWS accounts. Use Amazon Athena to analyze the AWS CloudTrail output, looking for events that deny an ec2:RunInstances action.
- **D.** Deploy an IAM role to all accounts from a single trusted account. Build a pipeline with AWS CodePipeline with a stage in AWS Lambda to assume the IAM role, and list all EBS volumes in the account. Publish a report to Amazon S3.

**逐项解析**
- **A ❌ 错误（你的选择）**：错选。Inspector 没有按 EBS 加密状态判定合规的规则；CloudFormation 模板只是部署定义，不能保证持续评估，也不会自动覆盖新账户合规状态。
- **B ✅ 正确**：Config 组织规则检查 EBS 加密并给未加密卷标记不合规，SCP 阻止关闭或删除 Config，保证检查始终存在并自动部署到各账户。
- **C ❌ 错误**：SCP 可条件限制 RunInstances，但只阻止新建未加密实例，无法把已有未加密卷标记为不合规；Athena 分析 CloudTrail 只是事后查询，不是持续合规评估。
- **D ❌ 错误**：自建角色、CodePipeline 与 Lambda 定期列举卷并出报告，开发和运维开销大，非实时持续检查，也不保证对新账户自动生效。

**你为什么错**
- 你选了 **A**：错选。Inspector 没有按 EBS 加密状态判定合规的规则；CloudFormation 模板只是部署定义，不能保证持续评估，也不会自动覆盖新账户合规状态。

**正确思路**：AWS Config 组织规则可在整个组织统一评估 EBS 卷是否加密并自动标记不合规、对新账户生效；再用 SCP 禁止停止和删除 AWS Config，确保合规检查持续存在。

**错因分类（主因）**：A 概念/服务分工混淆

#### Q133｜正确答案 C｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　CloudFormation 漂移检测只对 CFN 管理的资源且需触发运行，控制台直接修改资源或非 CFN 资源无法近实时发现，也没有集中合规仪表盘，还会误用于支持团队的手工操作场景。
> - **应选 C**　Config 持续记录与规则近实时识别偏差，conformance pack 自动修复，Security Hub 集中展示不合规资源与事件及时间戳，全部为托管功能，开发量最小。

**题干**
A company is using AWS to run digital workloads. Each application team in the company has its own AWS account for application hosting. The accounts are consolidated in an organization in AWS Organizations.
The company wants to enforce security standards across the entire organization. To avoid noncompliance because of security misconfiguration, the company has enforced the use of AWS CloudFormation. A production support team can modify resources in the production environment by using the AWS Management Console to troubleshoot and resolve application-related issues.
A DevOps engineer must implement a solution to identify in near real time any AWS service misconfiguration that results in noncompliance. The solution must automatically remediate the issue within 15 minutes of identification. The solution also must track noncompliant resources and events in a centralized dashboard with accurate timestamps.
Which solution will meet these requirements with the LEAST development overhead?

**选项文本**
- **A.** Use CloudFormation drift detection to identify noncompliant resources. Use drift detection events from CloudFormation to invoke an AWS Lambda function for remediation. Configure the Lambda function to publish logs to an Amazon CloudWatch Logs log group. Configure an Amazon CloudWatch dashboard to use the log group for tracking.
- **B.** Turn on AWS CloudTrail in the AWS accounts. Analyze CloudTrail logs by using Amazon Athena to identify noncompliant resources. Use AWS Step Functions to track query results on Athena for drift detection and to invoke an AWS Lambda function for remediation. For tracking, set up an Amazon QuickSight dashboard that uses Athena as the data source.
- **C.** Turn on the configuration recorder in AWS Config in all the AWS accounts to identify noncompliant resources. Enable AWS Security Hub with the --no-enable-default-standards option in all the AWS accounts. Set up AWS Config managed rules and custom rules. Set up automatic remediation by using AWS Config conformance packs. For tracking, set up a dashboard on Security Hub in a designated Security Hub administrator account.
- **D.** Turn on AWS CloudTrail in the AWS accounts. Analyze CloudTrail logs by using Amazon CloudWatch Logs to identify noncompliant resources. Use CloudWatch Logs filters for drift detection. Use Amazon EventBridge to invoke the Lambda function for remediation. Stream filtered CloudWatch logs to Amazon OpenSearch Service. Set up a dashboard on OpenSearch Service for tracking.

**逐项解析**
- **A ❌ 错误（你的选择）**：错选。CloudFormation 漂移检测只对 CFN 管理的资源且需触发运行，控制台直接修改资源或非 CFN 资源无法近实时发现，也没有集中合规仪表盘，还会误用于支持团队的手工操作场景。
- **B ❌ 错误**：CloudTrail + Athena + Step Functions + QuickSight 需大量自建查询、编排与报表开发，运维开销大，不满足最少开发量。
- **C ✅ 正确**：Config 持续记录与规则近实时识别偏差，conformance pack 自动修复，Security Hub 集中展示不合规资源与事件及时间戳，全部为托管功能，开发量最小。
- **D ❌ 错误**：CloudTrail 转 CloudWatch Logs 过滤、EventBridge 触发 Lambda、再送 OpenSearch 与自建看板，需要大量自定义开发和集群运维。

**你为什么错**
- 你选了 **A**：错选。CloudFormation 漂移检测只对 CFN 管理的资源且需触发运行，控制台直接修改资源或非 CFN 资源无法近实时发现，也没有集中合规仪表盘，还会误用于支持团队的手工操作场景。

**正确思路**：Config 配置记录器持续评估所有资源（含控制台手工改动），托管/自定义规则识别不合规，conformance pack 自动修复在 15 分钟内完成，Security Hub 管理员账户提供带时间戳的集中合规仪表盘，托管服务开发量最小。

**错因分类（主因）**：A 概念/服务分工混淆

#### 01_SDLC自动化 · CodeDeploy 与 Auto Scaling 组集成（错 1 题）

#### Q152｜正确答案 D｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　AfterInstall 脚本失败会留下钩子失败记录，代理不会因此单独把两台机器自动还原。题中部署整体成功，更应核对两台实例加入伸缩组的时间。
> - **应选 D**　ASG 在部署过程中启动的新实例未被当前部署覆盖，启动配置/上一版本使其保持旧版本，导致两台仍是旧版本。

**题干**
A DevOps engineer is using AWS CodeDeploy across a fleet of Amazon EC2 instances in an EC2 Auto Scaling group. The associated CodeDeploy deployment group, which is integrated with EC2 Auto Scaling, is configured to perform in-place deployments with CodeDeployDefault.OneAtATime. During an ongoing new deployment, the engineer discovers that, although the overall deployment finished successfully, two out of five instances have the previous application revision deployed. The other three instances have the newest application revision.
What is likely causing this issue?

**选项文本**
- **A.** The two affected instances failed to fetch the new deployment.
- **B.** A failed AfterInstall lifecycle event hook caused the CodeDeploy agent to roll back to the previous version on the affected instances.
- **C.** The CodeDeploy agent was not installed in two affected instances.
- **D.** EC2 Auto Scaling launched two new instances while the new deployment had not yet finished, causing the previous version to be deployed on the affected instances.

**逐项解析**
- **A ❌ 错误**：错误。若实例拉取新版本失败，该实例会被标记失败并使部署失败，不会出现整体成功。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：AfterInstall 钩子失败会导致部署失败或回滚，不会显示整体部署成功；OneAtATime 下失败还会停止后续实例。
- **C ❌ 错误**：错误。未安装 CodeDeploy 代理的实例无法部署，会报错或不被纳入，不会显示部署成功。
- **D ✅ 正确**：正确。ASG 在部署过程中启动的新实例未被当前部署覆盖，启动配置/上一版本使其保持旧版本，导致两台仍是旧版本。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：AfterInstall 钩子失败会导致部署失败或回滚，不会显示整体部署成功；OneAtATime 下失败还会停止后续实例。

**正确思路**：部署采用 OneAtATime 并与 Auto Scaling 集成；部署进行中 ASG 启动的新实例不在当前部署的实例集合内，会沿用上一版本，部署结束后整体仍显示成功，导致部分实例停留在旧版本。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · ECS 部署控制器与断路器（错 1 题）

#### Q452｜正确答案 A｜你的答案 B｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　金丝雀只说明先把多少流量给新版本。B 没有交代哪个告警会触发回滚，也没有明确用蓝绿部署保留可切回的旧任务集。
> - **应选 A**　ECS 蓝绿部署配合金丝雀流量配置只让部分用户先验证，告警触发时自动回滚，满足子集验证与失败恢复。

**题干**
A company uses AWS CodePipeline to automate the release process for a container-based application.
The company hosts the application on an Amazon Elastic Container Service (Amazon ECS) cluster.
Whenever the company updates the code, the pipeline automatically builds and deploys the new version.
The company uses AWS CodeDeploy to perform some of the deployments. Some deployments cause issues for many users. A DevOps engineer needs to update the application delivery solution to include a step to validate the changes with a subset of customers. The updated solution must provide the ability to revert failed deployments.
Which solution will meet these requirements?

**选项文本**
- **A.** Update the CodeDeploy deployment group to use a blue/green deployment strategy. Create a custom canary deployment configuration. Turn on rollback configuration overrides when alarm thresholds are met.
- **B.** Update the CodeDeploy deployment group to use a canary deployment strategy. Turn on rollback configuration overrides in the deployment configuration.
- **C.** Update the CodePipeline deployment configuration to use a canary deployment strategy. Turn on rollback configuration overrides in the pipeline.
- **D.** Update the CodeDeploy deployment group to use a linear deployment strategy. Turn on rollback configuration overrides when alarm thresholds are met.

**逐项解析**
- **A ✅ 正确**：正确。ECS 蓝绿部署配合金丝雀流量配置只让部分用户先验证，告警触发时自动回滚，满足子集验证与失败恢复。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：CodeDeploy 对 ECS 不支持独立的 canary 部署策略类型，只能蓝绿加流量渐进配置，且未配置告警回滚依据。
- **C ❌ 错误**：错误。CodePipeline 没有金丝雀部署策略和回滚配置，这些属于 CodeDeploy 部署组或部署配置层级。
- **D ❌ 错误**：错误。线性部署逐步放量，不是先让子集用户验证再全量，且 ECS 仍需蓝绿部署类型并依赖告警回滚。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：CodeDeploy 对 ECS 不支持独立的 canary 部署策略类型，只能蓝绿加流量渐进配置，且未配置告警回滚依据。

**正确思路**：CodeDeploy 对 ECS 只支持蓝绿部署：创建自定义金丝雀（TimeBasedCanary）流量配置，先把小部分流量切到新任务集验证；再配置 CloudWatch 告警与回滚覆盖，验证失败时自动回滚。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · SAM 与 Lambda 别名渐进部署（错 1 题）

#### Q256｜正确答案 C、E｜你的答案 B、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 E**　这些选项可以保留。
> - **错选 B**　update-stack-instances 用于 CloudFormation StackSets 实例更新，不是更新 Lambda 代码的命令。
> - **漏选 C**　CodeUri 指向本地目录时 sam deploy 会自动打包上传新代码并更新栈，能部署新版本。

**题干**
A developer is using the AWS Serverless Application Model (AWS SAM) to create a prototype for an AWS Lambda function. The AWS SAM template contains an AWS::Serverless::Function resource that has the CodeUri property that points to an Amazon S3 location. The developer wants to identify the correct commands for deployment before creating a CI/CD pipeline.
The developer creates an archive of the Lambda function code named package.zip. The developer uploads the .zip file archive to the S3 location specified in the CodeUri property. The developer runs the sam deploy command and deploys the Lambda function. The developer updates the Lambda function code and uses the same steps to deploy the new version of the Lambda function. The sam deploy command fails and returns an error of no changes to deploy.
Which solutions will deploy the new version? (Choose two.)

**选项文本**
- **A.** Use the aws cloudformation update-stack command instead of the sam deploy command.
- **B.** Use the aws cloudformation update-stack-instances command instead of the sam deploy command.
- **C.** Update the CodeUri property to reference the local application code folder. Use the sam deploy command.
- **D.** Update the CodeUri property to reference the local application code folder. Use the aws cloudformation create-change-set command and the aws cloudformation execute-change-set command.
- **E.** Update the CodeUri property to reference the local application code folder. Use the aws cloudformation package command and the aws cloudformation deploy command.

**逐项解析**
- **A ❌ 错误**：错误。模板仍指向同一 S3 URI，CloudFormation 不感知 S3 对象内容变化，update-stack 同样报无更新。
- **B ❌ 错误（你的选择）**：错误。用户选的 B：update-stack-instances 用于 CloudFormation StackSets 实例更新，不是更新 Lambda 代码的命令。
- **C ✅ 正确**：正确。CodeUri 指向本地目录时 sam deploy 会自动打包上传新代码并更新栈，能部署新版本。
- **D ❌ 错误**：错误。change set 不会打包本地代码，本地路径无法直接用于变更集；需先 package 上传，该组合不适用。
- **E ✅ 正确（你的选择）**：正确。aws cloudformation package 上传本地代码生成指向新 S3 位置的模板，再用 deploy 更新栈即可部署新版本。

**你为什么错**
- 你选了 **B**：错误。用户选的 B：update-stack-instances 用于 CloudFormation StackSets 实例更新，不是更新 Lambda 代码的命令。

**正确思路**：CodeUri 指向 S3 URI 时模板文本没变，CloudFormation 检测不到 S3 对象变更，所以 sam deploy 报无更改。改为引用本地代码目录后，sam deploy 或 cloudformation package+deploy 会重新上传并按新哈希更新模板。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · 基础设施变更流水线与回滚（错 1 题）

#### Q58｜正确答案 A、D｜你的答案 A、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 E**　只创建变更集不执行，基础设施改动不会生效。审批后必须执行变更集才能更新资源。
> - **漏选 D**　先创建变更集预览基础设施改动并暂停审批，批准后执行变更集再触发 CodeDeploy，完整且安全。

**题干**
A company runs an application on Amazon EC2 instances. The company uses a series of AWS CloudFormation stacks to define the application resources. A developer performs updates by building and testing the application on a laptop and then uploading the build output and CloudFormation stack templates to Amazon S3. The developer's peers review the changes before the developer performs the CloudFormation stack update and installs a new version of the application onto the EC2 instances.
The deployment process is prone to errors and is time-consuming when the developer updates each EC2 instance with the new application. The company wants to automate as much of the application deployment process as possible while retaining a final manual approval step before the modification of the application or resources.
The company already has moved the source code for the application and the CloudFormation templates to AWS CodeCommit. The company also has created an AWS CodeBuild project to build and test the application.
Which combination of steps will meet the company’s requirements? (Choose two.)

**选项文本**
- **A.** Create an application group and a deployment group in AWS CodeDeploy. Install the CodeDeploy agent on the EC2 instances.
- **B.** Create an application revision and a deployment group in AWS CodeDeploy. Create an environment in CodeDeploy. Register the EC2 instances to the CodeDeploy environment.
- **C.** Use AWS CodePipeline to invoke the CodeBuild job, run the CloudFormation update, and pause for a manual approval step. After approval, start the AWS CodeDeploy deployment.
- **D.** Use AWS CodePipeline to invoke the CodeBuild job, create CloudFormation change sets for each of the application stacks, and pause for a manual approval step. After approval, run the CloudFormation change sets and start the AWS CodeDeploy deployment.
- **E.** Use AWS CodePipeline to invoke the CodeBuild job, create CloudFormation change sets for each of the application stacks, and pause for a manual approval step. After approval, start the AWS CodeDeploy deployment.

**逐项解析**
- **A ✅ 正确（你的选择）**：正确。CodeDeploy 应用和部署组加实例代理是自动部署应用版本的必要准备。
- **B ❌ 错误**：错误。CodeDeploy 没有 environment 概念，那是 Elastic Beanstalk 的术语；应为应用和部署组。
- **C ❌ 错误**：错误。在人工审批前就执行 CloudFormation 更新，违背修改资源前需人工批准的要求。
- **D ✅ 正确**：正确。先创建变更集预览基础设施改动并暂停审批，批准后执行变更集再触发 CodeDeploy，完整且安全。
- **E ❌ 错误（你的选择）**：错误。用户选的 E：只创建变更集不执行，基础设施改动不会生效；审批后必须执行变更集才能更新资源。

**你为什么错**
- 你选了 **E**：错误。用户选的 E：只创建变更集不执行，基础设施改动不会生效；审批后必须执行变更集才能更新资源。

**正确思路**：自动化部署需要 CodeDeploy：先创建 CodeDeploy 应用和部署组并在 EC2 安装代理；CodePipeline 触发 CodeBuild 构建测试、为每个 CloudFormation 栈创建变更集后暂停等待人工审批，批准后再执行变更集并启动 CodeDeploy 部署。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 01_SDLC自动化 · 流水线自动化测试分层（错 1 题）

#### Q364｜正确答案 D｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　用 Elastic Beanstalk 部署应用并托管压测工具增加管理负担，且 EventBridge 无法直接控制流水线放行或失败，回滚发生在部署之后而非测试门禁，不符合要求。
> - **应选 D**　CodeBuild 托管运行测试、S3 存产物、CloudWatch 告警和 Lambda 自定义操作，端到端复用原生 CI/CD 服务，最少运维且能在指标不达标时阻止生产部署。

**题干**
A company is developing an ecommerce application on AWS. The company wants to make sure that the application can handle sudden increases in traffic.
The company uses AWS CodePipeline for its CI/CD process. The company must implement a solution to integrate automated load testing into the CI/CD pipeline to validate the application's performance. The solution must perform production deployment only if the performance exceeds a threshold.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Deploy the application by using AWS Elastic Beanstalk. Enable load balancing. Use Elastic Beanstalk to deploy tools for load tests. Run the tests during each deployment, and roll back the deployment if performance thresholds are unmet. Create an AWS Lambda function to monitor test metrics. Set up alarms for performance thresholds. Configure Amazon EventBridge to return an error if a test fails and to proceed with production deployment if a test passes.
- **B.** Implement AWS Fargate tasks to run tools for load tests. Use Amazon Elastic container Service (Amazon ECS) to manage the test containers. Create AWS Lambda functions to analyze the test results. Integrate the functions with CodePipeline by using custom actions to initiate and evaluate the tests. Program the functions to return an error if a test fails and to proceed with production deployment if a test passes.
- **C.** Launch Amazon EC2 instances to run tools for load tests. Store test scripts in a GitHub repository. Use AWS Step Functions to orchestrate the tests and result analysis in the CodePipeline workflow. Use Amazon EventBridge to invoke an AWS Lambda function based on the test results. Program the function to return an error if a test fails and to proceed with production deployment if a test passes.
- **D.** Use AWS CodeBuild to run tools for load tests, store the test artifacts in Amazon S3, and configure a CodePipeline stage to invoke the CodeBuild project. Use Amazon CloudWatch to monitor the test metrics and to set up alarms for performance thresholds. Integrate an AWS Lambda function into the pipeline by using a custom action. Program the function to return an error if a test fails and to proceed with production deployment if a test passes.

**逐项解析**
- **A ❌ 错误（你的选择）**：用 Elastic Beanstalk 部署应用并托管压测工具增加管理负担，且 EventBridge 无法直接控制流水线放行或失败，回滚发生在部署之后而非测试门禁，不符合要求（你选此项）。
- **B ❌ 错误**：自建 ECS/Fargate 任务和自定义动作来运行与评估测试，需要管理任务定义、容器和分析函数，运维开销高于 CodeBuild。
- **C ❌ 错误**：自管 EC2 运行压测、GitHub 存脚本再用 Step Functions 编排，组件多、维护成本最高，不符合 LEAST operational overhead。
- **D ✅ 正确**：CodeBuild 托管运行测试、S3 存产物、CloudWatch 告警和 Lambda 自定义操作，端到端复用原生 CI/CD 服务，最少运维且能在指标不达标时阻止生产部署。

**你为什么错**
- 你选了 **A**：用 Elastic Beanstalk 部署应用并托管压测工具增加管理负担，且 EventBridge 无法直接控制流水线放行或失败，回滚发生在部署之后而非测试门禁，不符合要求（你选此项）。

**正确思路**：CodeBuild 是完全托管构建服务，作为 CodePipeline 阶段可直接运行负载测试工具，无需自管服务器；测试产物自动存 S3，可向 CloudWatch 发布指标并设告警；再用 Lambda 自定义操作检查结果，失败时返回错误阻断流水线、通过则继续部署，运维开销最小。

**错因分类（主因）**：A 概念/服务分工混淆

#### 01_SDLC自动化 · 蓝绿金丝雀滚动与全量部署（错 1 题）

#### Q293｜正确答案 A｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　Route 53 记录指向 ALB，流量进入哪个目标组由 ALB 监听器决定，而非 Route 53。目标组也没有可供 Route 53 指向的独立端点，更新 Route 53 不能把流量切到绿色目标组。
> - **应选 A**　先在绿色环境完成滚动重启部署新版本，再用 AWS CLI 更新 ALB 把流量切到绿色目标组，顺序正确且一次性切换。

**题干**
A DevOps engineer needs to configure a blue/green deployment for an existing three-tier application. The application runs on Amazon EC2 instances and uses an Amazon RDS database. The EC2 instances run behind an Application Load Balancer (ALB) and are in an Auto Scaling group.
The DevOps engineer has created launch templates, Auto Scaling groups, and ALB target groups for the blue environment and the green environment. Each target group specifies which application version, blue or green, will be loaded on the EC2 instances. An Amazon Route 53 record for www.example.com points to the ALB.
The deployment must shift traffic all at once from the blue environment to the green environment.
Which solution will meet these requirements?

**选项文本**
- **A.** Starta rolling restart of the Auto Scaling group for the green environment to deploy the new application version to the green environment's EC2 instances. When the rolling restart is complete, use an AWS CLI command to update the ALB to send traffic to the green environment's target group.
- **B.** Use an AWS CLI command to update the ALB to send traffic to the green environments target group. Start a rolling restart of the Auto Scaling group for the green environment to deploy the new application version to the green environment's EC2 instances.
- **C.** Update the launch template to deploy the green environment's application version to the blue environment's EC2 instances. Do not change the target groups or the Auto Scaling groups in either environment. Perform a rolling restart of the blue environments EC2 instances.
- **D.** Starta rolling restart of the Auto Scaling group for the green environment to deploy the new application version to the green environment's EC2 instances. When the rolling restart is complete, update Route 53 to point to the green environment's endpoint on the ALB.

**逐项解析**
- **A ✅ 正确**：先在绿色环境完成滚动重启部署新版本，再用 AWS CLI 更新 ALB 把流量切到绿色目标组，顺序正确且一次性切换。
- **B ❌ 错误**：顺序颠倒，在绿色实例尚未部署新版本前就切换流量，用户会访问旧版本或未就绪实例。
- **C ❌ 错误**：更新蓝色环境启动模板并滚动重启属于原地滚动部署，不是蓝绿部署，还会直接改动现网蓝色实例。
- **D ❌ 错误（你的选择）**：你选错的选项。Route 53 记录指向 ALB，流量进入哪个目标组由 ALB 监听器决定，而非 Route 53；目标组也没有可供 Route 53 指向的独立端点，更新 Route 53 不能把流量切到绿色目标组。

**你为什么错**
- 你选了 **D**：你选错的选项。Route 53 记录指向 ALB，流量进入哪个目标组由 ALB 监听器决定，而非 Route 53；目标组也没有可供 Route 53 指向的独立端点，更新 Route 53 不能把流量切到绿色目标组。

**正确思路**：蓝绿部署应先把绿色环境的实例部署就绪，再把流量一次性切到绿色目标组。先用绿色 ASG 的滚动重启部署新版本，完成后通过 AWS CLI 修改 ALB 监听器规则，把流量全部指向绿色目标组，即实现 all at once 切换，同时保留蓝色环境用于回滚。

**错因分类（主因）**：A 概念/服务分工混淆

#### 02_配置管理与IaC · CloudFormation Hooks 与主动控制（错 1 题）

#### Q447｜正确答案 D｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　SCP 挂在组织根上会影响整个组织所有账户，而题干只要求新账户。且 SCP 拦的是 RunInstances API，在堆栈执行中才失败，而非用 Guard Hook 在模板校验阶段提前阻断，不是最贴合要求的 CloudFormation 原生控制。
> - **应选 D**　Guard 规则校验实例类型是否在批准列表，Guard Hook 在新账户激活后在堆栈操作前评估，阻止不合规资源创建。

**题干**
A company uses an organization in AWS Organizations that has all features enabled to manage multiple AWS accounts. The company has enabled AWS Config in all accounts. The company requires developers to create AWS CloudFormation stacks in a new AWS account to test features for a new application that the developers are building.
The company wants to ensure that the developers can use only approved Amazon EC2 instance types for the application.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an AWS Lambda function that returns SUCCESS when the EC2 instance type property matches a value from a list of approved instance types. Activate a CloudFormation Guard Hook in the new AWS account to run the Lambda function.
- **B.** Create an AWS config rule that uses the desired-instance-type rule in the new AWS account. Provide the list of approved instance types in the rule configuration. Create a remediation for the AWS config rule that uses the AWS-StopEC2Instance remediation action.
- **C.** Create an SCP that includes a Deny effect for ec2:RunInstnaces when the ec2:InstanceType property does not match a value from a list of approved instance types. Attach the SCP to the root of the organization.
- **D.** Create a CloudFormation Guard rule to ensure that the EC2 instance type matches a value from a list of approved instance types. Activate a Guard Hook in the new AWS account to run the Guard rule.

**逐项解析**
- **A ❌ 错误**：CloudFormation Guard Hook 运行的是 Guard 规则而非 Lambda；选项把 Guard Hook 与 Lambda 混用，且需自行编写逻辑，不符合 Guard Hook 的用法。
- **B ❌ 错误**：AWS Config desired-instance-type 属于事后检测，在实例创建后才判定不合规，补救是停止实例，不能阻止通过堆栈创建。
- **C ❌ 错误（你的选择）**：你选错的选项。SCP 挂在组织根上会影响整个组织所有账户，而题干只要求新账户；且 SCP 拦的是 RunInstances API，在堆栈执行中才失败，而非用 Guard Hook 在模板校验阶段提前阻断，不是最贴合要求的 CloudFormation 原生控制。
- **D ✅ 正确**：Guard 规则校验实例类型是否在批准列表，Guard Hook 在新账户激活后在堆栈操作前评估，阻止不合规资源创建。

**你为什么错**
- 你选了 **C**：你选错的选项。SCP 挂在组织根上会影响整个组织所有账户，而题干只要求新账户；且 SCP 拦的是 RunInstances API，在堆栈执行中才失败，而非用 Guard Hook 在模板校验阶段提前阻断，不是最贴合要求的 CloudFormation 原生控制。

**正确思路**：CloudFormation Guard Hook 是预置前的预防性控制：在创建/更新堆栈、实际创建资源之前评估模板属性，发现非批准实例类型即阻止操作。创建 Guard 规则校验 EC2 实例类型并在新账户激活 Guard Hook，即可在堆栈层面拦住不合规模板。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 02_配置管理与IaC · Golden AMI 与 EC2 Image Builder（错 1 题）

#### Q250｜正确答案 C｜你的答案 B｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　容器镜像是构建并推送到 ECR，CodeDeploy 用于部署应用/EC2/ECS，并非向 ECR 发布镜像的工具。且未使用 Image Builder 的容器配方。
> - **应选 C**　用 EC2 Image Builder 容器配方构建基础镜像，直接分发到三个区域的 ECR 仓库并每周运行，原生满足要求。

**题干**
A company uses containers for its applications. The company learns that some container images are missing required security configurations.
A DevOps engineer needs to implement a solution to create a standard base image. The solution must publish the base image weekly to the us-west-2 Region, us-east-2 Region, and eu-central-1 Region.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an EC2 Image Builder pipeline that uses a container recipe to build the image. Configure the pipeline to distribute the image to an Amazon Elastic Container Registry (Amazon ECR) repository in us-west-2. Configure ECR replication from us-west-2 to us-east-2 and from us-east-2 to eu-central-1. Configure the pipeline to run weekly.
- **B.** Create an AWS CodePipeline pipeline that uses an AWS CodeBuild project to build the image. Use AWS CodeDeploy to publish the image to an Amazon Elastic Container Registry (Amazon ECR) repository in us-west-2. Configure ECR replication from us-west-2 to us-east-2 and from us-east-2 to eu-central-1. Configure the pipeline to run weekly.
- **C.** Create an EC2 Image Builder pipeline that uses a container recipe to build the image. Configure the pipeline to distribute the image to Amazon Elastic Container Registry (Amazon ECR) repositories in all three Regions. Configure the pipeline to run weekly.
- **D.** Create an AWS CodePipeline pipeline that uses an AWS CodeBuild project to build the image. Use AWS CodeDeploy to publish the image to Amazon Elastic Container Registry (Amazon ECR) repositories in all three Regions. Configure the pipeline to run weekly.

**逐项解析**
- **A ❌ 错误**：Image Builder 只分发到 us-west-2，再依赖 ECR 从 us-west-2→us-east-2→eu-central-1 的复制链；跨区域复制按源注册表配置，链式复制不可靠，不如直接分发到三个区域简单。
- **B ❌ 错误（你的选择）**：你选错的选项。容器镜像是构建并推送到 ECR，CodeDeploy 用于部署应用/EC2/ECS，并非向 ECR 发布镜像的工具；且未使用 Image Builder 的容器配方。
- **C ✅ 正确**：用 EC2 Image Builder 容器配方构建基础镜像，直接分发到三个区域的 ECR 仓库并每周运行，原生满足要求。
- **D ❌ 错误**：同样错误地使用 CodeDeploy 发布镜像到 ECR，服务职责不符。

**你为什么错**
- 你选了 **B**：你选错的选项。容器镜像是构建并推送到 ECR，CodeDeploy 用于部署应用/EC2/ECS，并非向 ECR 发布镜像的工具；且未使用 Image Builder 的容器配方。

**正确思路**：EC2 Image Builder 的容器配方可构建标准化容器基础镜像，其分发设置可直接把镜像推送到多个区域的 ECR 仓库，并设置每周运行，直接满足三区域发布要求，无需依赖跨区域复制链。

**错因分类（主因）**：A 概念/服务分工混淆

#### 02_配置管理与IaC · Service Catalog 自助交付（错 1 题）

#### Q39｜正确答案 D｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　StackSets 面向管理员跨账户/跨区域批量部署，不提供带审批、约束、版本和标签选项的自助产品目录，开发者难以按版本自助部署，也无法强制标签与区域限制。
> - **应选 D**　用经审批模板创建 Service Catalog 产品，按版本提供自助部署并配合约束、标签选项和区域限制，保证资源合规。

**题干**
A company wants to use AWS CloudFormation for infrastructure deployment. The company has strict tagging and resource requirements and wants to limit the deployment to two Regions. Developers will need to deploy multiple versions of the same application.
Which solution ensures resources are deployed in accordance with company policy?

**选项文本**
- **A.** Create AWS Trusted Advisor checks to find and remediate unapproved CloudFormation StackSets.
- **B.** Create a CloudFormation drift detection operation to find and remediate unapproved CloudFormation StackSets.
- **C.** Create CloudFormation StackSets with approved CloudFormation templates.
- **D.** Create AWS Service Catalog products with approved CloudFormation templates.

**逐项解析**
- **A ❌ 错误**：Trusted Advisor 检查只给出建议和发现项，不能阻止或自动修复未批准的部署。
- **B ❌ 错误**：漂移检测用于比较实际资源与模板的差异，属于发现机制，不能保证部署符合标签和资源策略。
- **C ❌ 错误（你的选择）**：你选错的选项。StackSets 面向管理员跨账户/跨区域批量部署，不提供带审批、约束、版本和标签选项的自助产品目录，开发者难以按版本自助部署，也无法强制标签与区域限制。
- **D ✅ 正确**：用经审批模板创建 Service Catalog 产品，按版本提供自助部署并配合约束、标签选项和区域限制，保证资源合规。

**你为什么错**
- 你选了 **C**：你选错的选项。StackSets 面向管理员跨账户/跨区域批量部署，不提供带审批、约束、版本和标签选项的自助产品目录，开发者难以按版本自助部署，也无法强制标签与区域限制。

**正确思路**：AWS Service Catalog 允许管理员用经审批的 CloudFormation 模板创建产品并按版本管理，开发者通过产品组合自助部署多个版本；结合启动约束、TagOptions 等可强制标签与资源规范，并通过允许的区域限制部署范围，符合公司策略。

**错因分类（主因）**：A 概念/服务分工混淆

#### 02_配置管理与IaC · Systems Manager Automation 与 State Manager（错 1 题）

#### Q470｜正确答案 C｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　Inventory 资源数据同步到 S3 每次同步覆盖同一对象（写入当前快照），不能天然形成历史变更记录，还需额外的版本化设计。仅靠生命周期删除对象也无法保留历史追踪。
> - **应选 C**　SSM Inventory 采集清单，AWS Config 记录 ManagedInstanceInventory 的配置历史并追踪变更，保留期可设 7 年，满足要求且运维开销最小。

**题干**
A DevOps engineer needs a solution to catalog all applications that are installed on on-premises servers and Amazon EC2 instances. The solution must track historical changes and retain the data for 7 years.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Install the AWS Systems Manager Agent (SSM Agent) on the on-premises servers and the EC2 instances. Use Systems Manager Inventory to collect inventory data. Set the retention period for the inventory data to 7 years.
- **B.** Install AWS Systems Manager Agent (SSM Agent) on the on-premises servers and the EC2 instances. Use Systems Manager Inventory to collect inventory data. Use a Systems Manager resource data sync to send inventory data from all the managed nodes to a single Amazon S3 bucket. Set an object lifecycle rule to delete objects after 7 years.
- **C.** Install the AWS Systems Manager Agent (SSM Agent) on the on-premises servers and the EC2 instances. Use Systems Manager Inventory to collect inventory data. Use AWS Config to capture history and track changes. Set the retention period for the AWS Config data to 7 years.
- **D.** Configure an Amazon S3 bucket with an object lifecycle rule that deletes objects after 7 years. Create a custom script to collect inventory data from the on-premises servers and the EC2 instances. Configure the script to send the inventory data to the S3 bucket. Configure an IAM role for the EC2 instances and IAM Roles Anywhere for the on-premises servers with appropriate permissions.

**逐项解析**
- **A ❌ 错误**：Systems Manager Inventory 自身没有可设置为 7 年的保留期配置，无法满足长期保留要求。
- **B ❌ 错误（你的选择）**：你选错的选项。Inventory 资源数据同步到 S3 每次同步覆盖同一对象（写入当前快照），不能天然形成历史变更记录，还需额外的版本化设计；仅靠生命周期删除对象也无法保留历史追踪。
- **C ✅ 正确**：SSM Inventory 采集清单，AWS Config 记录 ManagedInstanceInventory 的配置历史并追踪变更，保留期可设 7 年，满足要求且运维开销最小。
- **D ❌ 错误**：自写脚本采集并用 IAM Roles Anywhere 管理本地服务器权限，需要自行开发运维，运维开销远高于原生方案。

**你为什么错**
- 你选了 **B**：你选错的选项。Inventory 资源数据同步到 S3 每次同步覆盖同一对象（写入当前快照），不能天然形成历史变更记录，还需额外的版本化设计；仅靠生命周期删除对象也无法保留历史追踪。

**正确思路**：SSM Agent 可同时管理 EC2 与本地服务器，Systems Manager Inventory 采集已安装应用清单；AWS Config 可记录 AWS::SSM::ManagedInstanceInventory 资源类型的配置历史并追踪变更，且支持最长 7 年的保留期，直接满足历史追踪和长期留存，运维开销最小。

**错因分类（主因）**：A 概念/服务分工混淆

#### 02_配置管理与IaC · UpdatePolicy 与 Auto Scaling 组更新（错 1 题）

#### Q112｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　安装 CloudWatch 代理加订阅过滤器和 Lambda 调用 SignalResource 过于复杂，仍需更新策略配合，且日志流式处理有延迟、可靠性差。
> - **应选 A**　cfn-signal 上报结果配合 WaitOnResourceSignals 和超时设置，CloudFormation 能感知 user data 失败并令部署失败。

**题干**
A DevOps engineer has implemented a CI/CD pipeline to deploy an AWS CloudFormation template that provisions a web application. The web application consists of an Application Load Balancer (ALB), a target group, a launch template that uses an Amazon Linux 2 AMI, an Auto Scaling group of Amazon EC2 instances, a security group, and an Amazon RDS for MySQL database. The launch template includes user data that specifies a script to install and start the application.
The initial deployment of the application was successful. The DevOps engineer made changes to update the version of the application with the user data. The CI/CD pipeline has deployed a new version of the template. However, the health checks on the ALB are now failing. The health checks have marked all targets as unhealthy.
During investigation, the DevOps engineer notices that the CloudFormation stack has a status of UPDATE_COMPLETE. However, when the DevOps engineer connects to one of the EC2 instances and checks /var/log/messages, the DevOps engineer notices that the Apache web server failed to start successfully because of a configuration error.
How can the DevOps engineer ensure that the CloudFormation deployment will fail if the user data fails to successfully finish running?

**选项文本**
- **A.** Use the cfn-signal helper script to signal success or failure to CloudFormation. Use the WaitOnResourceSignals update policy within the CloudFormation template. Set an appropriate timeout for the update policy.
- **B.** Create an Amazon CloudWatch alarm for the UnhealthyHostCount metric. Include an appropriate alarm threshold for the target group. Create an Amazon Simple Notification Service (Amazon SNS) topic as the target to signal success or failure to CloudFormation.
- **C.** Create a lifecycle hook on the Auto Scaling group by using the AWS::AutoScaling::LifecycleHook resource. Create an Amazon Simple Notification Service (Amazon SNS) topic as the target to signal success or failure to CloudFormation. Set an appropriate timeout on the lifecycle hook.
- **D.** Use the Amazon CloudWatch agent to stream the cloud-init logs. Create a subscription filter that includes an AWS Lambda function with an appropriate invocation timeout. Configure the Lambda function to use the SignalResource API operation to signal success or failure to CloudFormation.

**逐项解析**
- **A ✅ 正确**：cfn-signal 上报结果配合 WaitOnResourceSignals 和超时设置，CloudFormation 能感知 user data 失败并令部署失败。
- **B ❌ 错误**：CloudWatch 告警 UnhealthyHostCount 只能事后通知，不能把结果回传给 CloudFormation 使其部署失败，SNS 也不是 CloudFormation 信号机制。
- **C ❌ 错误**：ASG 生命周期钩子用于扩缩容时暂停实例，不参与 CloudFormation 堆栈更新的完成判定，SNS 无法替代 cfn-signal。
- **D ❌ 错误（你的选择）**：安装 CloudWatch 代理加订阅过滤器和 Lambda 调用 SignalResource 过于复杂，仍需更新策略配合，且日志流式处理有延迟、可靠性差（你选此项）。

**你为什么错**
- 你选了 **D**：安装 CloudWatch 代理加订阅过滤器和 Lambda 调用 SignalResource 过于复杂，仍需更新策略配合，且日志流式处理有延迟、可靠性差（你选此项）。

**正确思路**：在模板中为 Auto Scaling 组设置 WaitOnResourceSignals 更新策略，并在 user data 末尾用 cfn-signal 上报成功或失败及超时，CloudFormation 会等待信号；脚本失败时堆栈更新失败并回滚，使部署状态反映配置错误。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 02_配置管理与IaC · cfn-init 与 cfn-signal 实例引导（错 1 题）

#### Q80｜正确答案 D｜你的答案 C｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 C**　SSM Resource Data Sync 只同步 SSM 资源数据（如 Inventory），不能把配置文件内容推送到实例。
> - **应选 D**　CloudFormation Init 元数据承载配置，cfn-init 启动时写入、cfn-hup 轮询更新，满足源码同管和最小延迟要求。

**题干**
An application running on a set of Amazon EC2 instances in an Auto Scaling group requires a configuration file to operate. The instances are created and maintained with AWS CloudFormation. A DevOps engineer wants the instances to have the latest configuration file when launched, and wants changes to the configuration file to be reflected on all the instances with a minimal delay when the CloudFormation template is updated. Company policy requires that application configuration files be maintained along with AWS infrastructure configuration files in source control.
Which solution will accomplish this?

**选项文本**
- **A.** In the CloudFormation template, add an AWS Config rule. Place the configuration file content in the rule’s InputParameters property, and set the Scope property to the EC2 Auto Scaling group. Add an AWS Systems Manager Resource Data Sync resource to the template to poll for updates to the configuration.
- **B.** In the CloudFormation template, add an EC2 launch template resource. Place the configuration file content in the launch template. Configure the cfn-init script to run when the instance is launched, and configure the cfn-hup script to poll for updates to the configuration.
- **C.** In the CloudFormation template, add an EC2 launch template resource. Place the configuration file content in the launch template. Add an AWS Systems Manager Resource Data Sync resource to the template to poll for updates to the configuration.
- **D.** In the CloudFormation template, add CloudFormation init metadata. Place the configuration file content in the metadata. Configure the cfn-init script to run when the instance is launched, and configure the cfn-hup script to poll for updates to the configuration.

**逐项解析**
- **A ❌ 错误**：AWS Config 规则用于合规评估，其 InputParameters 不能存放配置文件并分发到实例，Resource Data Sync 也不同步配置。
- **B ❌ 错误**：launch template 只定义实例启动参数，未配置 cfn-init/cfn-hup 元数据无法更新配置，且更新模板不会自动刷新已有实例。
- **C ❌ 错误（你的选择）**：SSM Resource Data Sync 只同步 SSM 资源数据（如 Inventory），不能把配置文件内容推送到实例（你选此项）。
- **D ✅ 正确**：CloudFormation Init 元数据承载配置，cfn-init 启动时写入、cfn-hup 轮询更新，满足源码同管和最小延迟要求。

**你为什么错**
- 你选了 **C**：SSM Resource Data Sync 只同步 SSM 资源数据（如 Inventory），不能把配置文件内容推送到实例（你选此项）。

**正确思路**：把配置文件内容放入 CloudFormation Init 元数据，与基础设施同存源码库；实例启动时由 cfn-init 写入文件，cfn-hup 轮询元数据，模板更新后可在最短延迟内把变更应用到所有实例。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · Application Auto Scaling 与 Lambda 并发（错 1 题）

#### Q211｜正确答案 A、C、E｜你的答案 B、D、F｜已标记｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 B**　Lambda 每个并发实例独立运行，代码内连接池无法跨并发实例共享连接，效果有限。应由 RDS Proxy 统一管理连接池。
> - **错选 D**　在 handler 内每次调用都打开和关闭连接会为每个请求新建连接，增加数据库连接压力，使问题更严重。
> - **错选 F**　直连 Aurora 集群端点会绕过 RDS Proxy 的连接池与保护机制，高并发下连接数激增导致延迟上升。
> - **漏选 A**　RDS Proxy 连接 Aurora reader 端点并设置最大连接比例，可池化保护数据库，缓解高并发下的延迟与吞吐问题。
> - **漏选 C**　在 handler 外初始化数据库连接，同一执行环境的后续调用可复用连接，避免每次调用新建连接。
> - **漏选 E**　Lambda 连接代理端点，才能利用 RDS Proxy 的连接池和连接数保护。

**题干**
A DevOps engineer is building an application that uses an AWS Lambda function to query an Amazon Aurora MySQL DB cluster. The Lambda function performs only read queries. Amazon EventBridge events invoke the Lambda function.
As more events invoke the Lambda function each second, the database's latency increases and the database's throughput decreases. The DevOps engineer needs to improve the performance of the application.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Use Amazon RDS Proxy to create a proxy. Connect the proxy to the Aurora cluster reader endpoint. Set a maximum connections percentage on the proxy.
- **B.** Implement database connection pooling inside the Lambda code. Set a maximum number of connections on the database connection pool.
- **C.** Implement the database connection opening outside the Lambda event handler code.
- **D.** Implement the database connection opening and closing inside the Lambda event handler code.
- **E.** Connect to the proxy endpoint from the Lambda function.
- **F.** Connect to the Aurora cluster endpoint from the Lambda function.

**逐项解析**
- **A ✅ 正确**：RDS Proxy 连接 Aurora reader 端点并设置最大连接比例，可池化保护数据库，缓解高并发下的延迟与吞吐问题。
- **B ❌ 错误（你的选择）**：你选错的选项。Lambda 每个并发实例独立运行，代码内连接池无法跨并发实例共享连接，效果有限；应由 RDS Proxy 统一管理连接池。
- **C ✅ 正确**：在 handler 外初始化数据库连接，同一执行环境的后续调用可复用连接，避免每次调用新建连接。
- **D ❌ 错误（你的选择）**：你选错的选项。在 handler 内每次调用都打开和关闭连接会为每个请求新建连接，增加数据库连接压力，使问题更严重。
- **E ✅ 正确**：Lambda 连接代理端点，才能利用 RDS Proxy 的连接池和连接数保护。
- **F ❌ 错误（你的选择）**：你选错的选项。直连 Aurora 集群端点会绕过 RDS Proxy 的连接池与保护机制，高并发下连接数激增导致延迟上升。

**你为什么错**
- 你选了 **B**：你选错的选项。Lambda 每个并发实例独立运行，代码内连接池无法跨并发实例共享连接，效果有限；应由 RDS Proxy 统一管理连接池。
- 你选了 **D**：你选错的选项。在 handler 内每次调用都打开和关闭连接会为每个请求新建连接，增加数据库连接压力，使问题更严重。
- 你选了 **F**：你选错的选项。直连 Aurora 集群端点会绕过 RDS Proxy 的连接池与保护机制，高并发下连接数激增导致延迟上升。

**正确思路**：Lambda 并发执行会快速耗尽数据库连接。使用 RDS Proxy 并在其上设置最大连接比例，可池化复用连接保护 Aurora；Lambda 在 handler 外初始化阶段打开连接，让同一执行环境的多次调用复用连接；Lambda 连接 RDS Proxy 端点而非集群端点，且只读查询走 reader 端点，从而降低延迟、提升吞吐。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · 故障隔离与混沌工程（错 1 题）

#### Q375｜正确答案 C｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　CodePipeline 阶段不支持直接配置 AWS FIS 操作来引用实验模板，没有这种内置 action。
> - **应选 C**　Lambda 函数调用 StartExperiment 并作为流水线 Lambda 操作执行，集成简单、运维开销最小。

**题干**
A company uses a pipeline in AWS CodePipeline to deploy an application. The company created an AWS Fault Injection Service (AWS FIS) experiment template to test the resiliency of the application. A DevOps engineer needs to integrate the experiment into the pipeline.
Which solution will meet this requirement?

**选项文本**
- **A.** Configure a new stage in the pipeline that includes an AWS FIS action. Configure the action to reference the AWS FIS experiment template. Grant the pipeline access to start the experiment.
- **B.** Create an Amazon EventBridge scheduler. Grant the scheduler permission to start the AWS FIS experiment. Configure a new stage in the pipeline that includes an action to invoke the EventBridge scheduler.
- **C.** Create an AWS Lambda function to start the AWS FIS experiment. Grant the Lambda function permission to start the experiment. Create a new stage in the pipeline that has a Lambda action. Set the action to invoke the Lambda function.
- **D.** Export the AWS FIS experiment template to an Amazon S3 bucket. Create an AWS CodeBuild unit test project that has a buildspec that starts the AWS FIS experiment. Grant the CodeBuild project access to start the experiment. Configure a new stage in the pipeline that includes an action to run the CodeBuild unit test project.

**逐项解析**
- **A ❌ 错误（你的选择）**：CodePipeline 阶段不支持直接配置 AWS FIS 操作来引用实验模板，没有这种内置 action（你选此项）。
- **B ❌ 错误**：EventBridge 调度器不能由 CodePipeline 阶段直接调用，需要额外封装，增加间接层。
- **C ✅ 正确**：Lambda 函数调用 StartExperiment 并作为流水线 Lambda 操作执行，集成简单、运维开销最小。
- **D ❌ 错误**：将模板导出到 S3 再用 CodeBuild buildspec 启动实验，引入构建项目和额外步骤，开销高于直接使用 Lambda。

**你为什么错**
- 你选了 **A**：CodePipeline 阶段不支持直接配置 AWS FIS 操作来引用实验模板，没有这种内置 action（你选此项）。

**正确思路**：CodePipeline 没有原生 AWS FIS 操作，需要用 Lambda 调用 StartExperiment 启动实验并授予 fis 启动权限，再在流水线新增 Lambda 调用阶段，组件少且无需额外构建环境。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · 数据库故障转移与切换演练（错 1 题）

#### Q255｜正确答案 B、D｜你的答案 B、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 B**　这些选项可以保留。
> - **错选 E**　Global Accelerator 的端点组绑定单一区域，不能把两个区域的 ALB 放入同一个端点组，选项描述不成立。
> - **漏选 D**　两区 ALB 加 Route 53 故障转移路由与健康检查，主区异常时切到备区 ALB，ASG 保障容量，满足 10 分钟 RTO。

**题干**
A company needs a strategy for failover and disaster recovery of its data and application. The application uses a MySQL database and Amazon EC2 instances. The company requires a maximum RPO of 2 hours and a maximum RTO of 10 minutes for its data and application at all times.
Which combination of deployment strategies will meet these requirements? (Choose two.)

**选项文本**
- **A.** Create an Amazon Aurora Single-AZ cluster in multiple AWS Regions as the data store. Use Aurora's automatic recovery capabilities in the event of a disaster.
- **B.** Create an Amazon Aurora global database in two AWS Regions as the data store. In the event of a failure, promote the secondary Region to the primary for the application. Update the application to use the Aurora cluster endpoint in the secondary Region.
- **C.** Create an Amazon Aurora cluster in multiple AWS Regions as the data store. Use a Network Load Balancer to balance the database traffic in different Regions.
- **D.** Set up the application in two AWS Regions. Use Amazon Route 53 failover routing that points to Application Load Balancers in both Regions. Use health checks and Auto Scaling groups in each Region.
- **E.** Set up the application in two AWS Regions. Configure AWS Global Accelerator to point to Application Load Balancers (ALBs) in both Regions. Add both ALBs to a single endpoint group. Use health checks and Auto Scaling groups in each Region.

**逐项解析**
- **A ❌ 错误**：Aurora Single-AZ 不存在跨区域自动恢复的用法，单区集群跨区部署不提供自动故障转移，无法保证 RTO。
- **B ✅ 正确（你的选择）**：Aurora 全局数据库跨区复制延迟低，故障时提升辅助区为集群，RPO 与 RTO 均满足要求。
- **C ❌ 错误**：NLB 是区域级负载均衡，不能把数据库流量跨区域分发；Aurora 也不应通过 NLB 做跨区故障转移。
- **D ✅ 正确**：两区 ALB 加 Route 53 故障转移路由与健康检查，主区异常时切到备区 ALB，ASG 保障容量，满足 10 分钟 RTO。
- **E ❌ 错误（你的选择）**：Global Accelerator 的端点组绑定单一区域，不能把两个区域的 ALB 放入同一个端点组，选项描述不成立；用户误选。

**你为什么错**
- 你选了 **E**：Global Accelerator 的端点组绑定单一区域，不能把两个区域的 ALB 放入同一个端点组，选项描述不成立；用户误选。

**正确思路**：RPO 2 小时、RTO 10 分钟内：Aurora 全局数据库跨两区复制并在故障时提升辅助区，满足数据库指标；应用部署两区并用 Route 53 故障转移路由、健康检查、ALB 与 ASG，实现分钟级应用切换。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 03_弹性云方案 · 缓存与 CDN 加速（错 1 题）

#### Q421｜正确答案 B｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　多个 CloudFront 分发加 Route 53 延迟路由需分别管理和同步，延迟路由按 DNS 位置选路而非利用边缘节点，且缺少源故障转移，运维工作量更大。
> - **应选 B**　单分发加 Origin Shield、缓存行为 TTL、跨 Region 源故障转移和 S3 复制，最简洁地满足全球性能与高可用。

**题干**
A global company uses Amazon S3 to host its product catalog website in the us-east-1 Region. The company must improve website performance for users across different geographical regions and must reduce the load on the origin server. The company must implement a highly available cross-Region solution that uses Amazon CloudFront.
Which solution will meet these requirements with the LEAST operational effort?

**选项文本**
- **A.** Set up multiple CloudFront distributions. Point each distribution to another S3 bucket in a different Region. Use Amazon Route 53 latency-based routing to direct users to the nearest distribution. Enable S3 replication between the S3 bucket in us-east-1 and the S3 bucket in the different Region.
- **B.** Enable CloudFront with Origin Shield in us-east-1. Configure global edge locations. Set up cache behaviors with optimal TTLs for static content and dynamic content. Configure origin failover to an S3 bucket in a different Region. Enable S3 replication between the S3 bucket in us-east-1 and the S3 bucket in the different Region.
- **C.** Enable CloudFront with Origin Shield in us-east-1. Configure Amazon ElastiCache clusters in multiple Regions to serve as a distributed caching layer between CloudFront and the S3 origin. Set up a replication script to synchronize the S3 bucket in us-east-1 to an S3 bucket in a different Region. Use Amazon EventBridge to schedule the script to run once a day.
- **D.** Enable CloudFront with Origin Shield in the eu-west-1 Region. Configure Regional edge caches. Implement AWS Global Accelerator to route requests to the nearest Regional edge location. Enable S3 replication between the S3 bucket in us-east-1 and an S3 bucket in a different Region.

**逐项解析**
- **A ❌ 错误（你的选择）**：多个 CloudFront 分发加 Route 53 延迟路由需分别管理和同步，延迟路由按 DNS 位置选路而非利用边缘节点，且缺少源故障转移，运维工作量更大（你选此项）。
- **B ✅ 正确**：单分发加 Origin Shield、缓存行为 TTL、跨 Region 源故障转移和 S3 复制，最简洁地满足全球性能与高可用。
- **C ❌ 错误**：在多 Region 建 ElastiCache 作为缓存层并用脚本每日同步，属于自建方案，复杂度和成本高。
- **D ❌ 错误**：把 Origin Shield 放在 eu-west-1 并叠加 Global Accelerator，架构冗余且错位，Global Accelerator 不用于 CloudFront 边缘选路。

**你为什么错**
- 你选了 **A**：多个 CloudFront 分发加 Route 53 延迟路由需分别管理和同步，延迟路由按 DNS 位置选路而非利用边缘节点，且缺少源故障转移，运维工作量更大（你选此项）。

**正确思路**：单一 CloudFront 分发即可通过全球边缘缓存提速并减轻源站负载；在 us-east-1 启用 Origin Shield 增加集中缓存降低回源，配置到另一 Region S3 的源故障转移并结合 S3 复制实现跨区高可用，操作最少。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch Logs 与 Logs Insights（错 1 题）

#### Q191｜正确答案 A｜你的答案 D｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 D**　Athena 适合临时 SQL 查询而非日志告警，且 CloudWatch 指标筛选器作用于日志而非 Athena 查询结果，方案不可行。
> - **应选 A**　WAF 原生支持把日志发送到 CloudWatch Logs，metric filter 可按模式生成指标并建告警，团队无需自建基础设施，运维开销最小。

**题干**
A company uses AWS WAF to protect its cloud infrastructure. A DevOps engineer needs to give an operations team the ability to analyze log messages from AWS WAF. The operations team needs to be able to create alarms for specific patterns in the log output.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Create an Amazon CloudWatch Logs log group. Configure the appropriate AWS WAF web ACL to send log messages to the log group. Instruct the operations team to create CloudWatch metric filters.
- **B.** Create an Amazon OpenSearch Service cluster and appropriate indexes. Configure an Amazon Kinesis Data Firehose delivery stream to stream log data to the indexes. Use OpenSearch Dashboards to create filters and widgets.
- **C.** Create an Amazon S3 bucket for the log output. Configure AWS WAF to send log outputs to the S3 bucket. Instruct the operations team to create AWS Lambda functions that detect each desired log message pattern. Configure the Lambda functions to publish to an Amazon Simple Notification Service (Amazon SNS) topic.
- **D.** Create an Amazon S3 bucket for the log output. Configure AWS WAF to send log outputs to the S3 bucket. Use Amazon Athena to create an external table definition that fits the log message pattern. Instruct the operations team to write SQL queries and to create Amazon CloudWatch metric filters for the Athena queries.

**逐项解析**
- **A ✅ 正确**：WAF 原生支持把日志发送到 CloudWatch Logs，metric filter 可按模式生成指标并建告警，团队无需自建基础设施，运维开销最小。
- **B ❌ 错误**：自建 OpenSearch 集群、Firehose 索引和仪表板成本与运维复杂度高，不符合 LEAST operational overhead。
- **C ❌ 错误**：S3 存日志后为每个模式写 Lambda 检测并发布 SNS，代码维护量大，新增模式都要改代码。
- **D ❌ 错误（你的选择）**：Athena 适合临时 SQL 查询而非日志告警，且 CloudWatch 指标筛选器作用于日志而非 Athena 查询结果，方案不可行；用户误选。

**你为什么错**
- 你选了 **D**：Athena 适合临时 SQL 查询而非日志告警，且 CloudWatch 指标筛选器作用于日志而非 Athena 查询结果，方案不可行；用户误选。

**正确思路**：运维团队需分析 WAF 日志并按模式告警，最省运维的是把 WAF 日志写入 CloudWatch Logs 日志组，再用 metric filter 创建指标和告警。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch 代理与自定义指标（错 1 题）

#### Q300｜正确答案 C｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　基础监控 5 分钟一次不满足 60 秒要求，且 MemoryBytesUsed 不是 EC2 内置指标，不装代理无法获得。
> - **应选 C**　详细监控以 1 分钟间隔提供 NetworkIn，CloudWatch 代理采集 mem_used，满足 60 秒粒度及内存监控要求。

**题干**
A DevOps engineer deploys an application to a fleet of Amazon Linux EC2 instances. The DevOps engineer needs to monitor system metrics across the fleet. The DevOps engineer wants to monitor the relationship between network traffic and memory utilization for the application code. The DevOps engineer wants to track the data on a 60 second interval.
Which solution will meet these requirements?

**选项文本**
- **A.** Use Amazon CloudWatch basic monitoring to collect the NetworkIn metric and the MemoryBytesUsed metric. Graph the metrics in CloudWatch.
- **B.** Use Amazon CloudWatch detailed monitoring to collect the NetworkIn metric and the MemoryBytesUsed metric. Graph the metrics in CloudWatch.
- **C.** Use Amazon CloudWatch detailed monitoring to collect the NetworkIn metric. Install the CloudWatch agent on the EC2 instances to collect the mem_used metric. Graph the metrics in CloudWatch.
- **D.** Use Amazon CloudWatch basic monitoring to collect the built-in NetworkIn metric. Install the CloudWatch agent on the EC2 instances to collect the mem_used metric. Graph the metrics in CloudWatch.

**逐项解析**
- **A ❌ 错误（你的选择）**：基础监控 5 分钟一次不满足 60 秒要求，且 MemoryBytesUsed 不是 EC2 内置指标，不装代理无法获得（你选此项）。
- **B ❌ 错误**：详细监控粒度正确，但 MemoryBytesUsed 并非 EC2 原生指标，未安装 CloudWatch 代理无法采集内存。
- **C ✅ 正确**：详细监控以 1 分钟间隔提供 NetworkIn，CloudWatch 代理采集 mem_used，满足 60 秒粒度及内存监控要求。
- **D ❌ 错误**：基础监控的 NetworkIn 为 5 分钟粒度，不满足 60 秒间隔要求，尽管代理采集 mem_used 正确。

**你为什么错**
- 你选了 **A**：基础监控 5 分钟一次不满足 60 秒要求，且 MemoryBytesUsed 不是 EC2 内置指标，不装代理无法获得（你选此项）。

**正确思路**：CloudWatch 默认基础监控为 5 分钟粒度，60 秒间隔需启用详细监控获取 NetworkIn；EC2 默认不采集内存指标，需在实例安装 CloudWatch 代理收集 mem_used，再在 CloudWatch 绘制两者关系图。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch 指标与维度（错 1 题）

#### Q195｜正确答案 A、D、F｜你的答案 A、D、E｜错因：B 机制细节/配置边界不清

> **作答复盘　·　注意题库前提**
> - **已选对 A、D**　这些选项可以保留。
> - **错选 E**　把更多历史数据留在内存并不等于日查询会更快。若查询只覆盖最近一天，额外的旧数据不参与此次查询，反而增加内存存储用量。
> - **漏选 F**　题库假设热数据留在内存、历史数据在磁存储保留更久。实际应先让内存窗口覆盖日查询范围，单凭两个保留期的大小关系不能断定查询速度。

**题干**
A company is developing an application that will generate log events. The log events consist of five distinct metrics every one tenth of a second and produce a large amount of data.
The company needs to configure the application to write the logs to Amazon Timestream. The company will configure a daily query against the Timestream table.
Which combination of steps will meet these requirements with the FASTEST query performance? (Choose three.)

**选项文本**
- **A.** Use batch writes to write multiple log events in a single write operation.
- **B.** Write each log event as a single write operation.
- **C.** Treat each log as a single-measure record.
- **D.** Treat each log as a multi-measure record.
- **E.** Configure the memory store retention period to be longer than the magnetic store retention period.
- **F.** Configure the memory store retention period to be shorter than the magnetic store retention period.

**逐项解析**
- **A ✅ 正确（你的选择）**：batch writes 将多条日志合并为一次写入，提高写入吞吐并降低开销。
- **B ❌ 错误**：逐条写入写入次数多、吞吐低，无法高效处理每 0.1 秒 5 个指标的大量数据。
- **C ❌ 错误**：每个日志拆成多条 single-measure 记录会显著增加记录数，查询需扫描更多数据，性能更差。
- **D ✅ 正确（你的选择）**：multi-measure 记录把同一日志的 5 个指标存为一行，减少记录数量与扫描量，查询更快。
- **E ❌ 错误（你的选择）**：Timestream 要求内存存储保留期短于磁存储保留期，内存保留更长的配置不成立且成本高；用户误选。
- **F ✅ 正确**：内存存储保留期短于磁存储保留期符合服务约束，近期热数据在内存存储供每日查询快速访问，旧数据在磁存储长期保留。

**你为什么错**
- 你选了 **E**：Timestream 要求内存存储保留期短于磁存储保留期，内存保留更长的配置不成立且成本高；用户误选。

**正确思路**：高频日志写 Timestream 且每日查询要最快：批量写入减少写开销；每条日志含 5 个指标，用 multi-measure 记录减少记录数提升查询速度；内存存储保留期设为短于磁存储保留期，符合服务约束，近期数据在内存存储供每日查询快速读取。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · CloudWatch 指标流（错 1 题）

#### Q341｜正确答案 A｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　订阅筛选器处理的是日志而非指标，无法收集和转换应用的自定义指标，也不能自动捕获新增指标，不满足题干对指标数据的要求。
> - **应选 A**　指标流按命名空间过滤收集应用及 CloudWatch 指标，新增指标自动包含。Firehose + Lambda 完成转换并写到 S3，满足全部要求。

**题干**
A company runs several applications in the same AWS account. The applications send logs to Amazon CloudWatch.
A data analytics team needs to collect performance metrics and custom metrics from the applications. The analytics team needs to transform the metrics data before storing the data in an Amazon S3 bucket. The analytics team must automatically collect any new metrics that are added to the CloudWatch namespace.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Configure a CloudWatch metric stream to include metrics from the application and the CloudWatch namespace. Configure the metric stream to deliver the metrics to an Amazon Data Firehose delivery stream. Configure the Firehose delivery stream to invoke an AWS Lambda function to transform the data. Configure the delivery stream to send the transformed data to the S3 bucket.
- **B.** Configure a CloudWatch metrics stream to include all the metrics and to deliver the metrics to an Amazon Data Firehose delivery stream. Configure the Firehose delivery stream to invoke an AWS Lambda function to transform the data. Configure the delivery stream to send the transformed data to the S3 bucket.
- **C.** Configure metric filters for the CloudWatch logs to create custom metrics. Configure a CloudWatch metric stream to deliver the application metrics to the S3 bucket.
- **D.** Configure subscription filters on the application log groups to target an Amazon Data Firehose delivery stream. Configure the Firehose delivery stream to invoke an AWS Lambda function to transform the data. Configure the delivery stream to send the transformed data to the S3 bucket.

**逐项解析**
- **A ✅ 正确**：正确。指标流按命名空间过滤收集应用及 CloudWatch 指标，新增指标自动包含；Firehose + Lambda 完成转换并写到 S3，满足全部要求。
- **B ❌ 错误**：错误。包含所有指标会把全部命名空间的无关海量数据也收集进来，未按应用命名空间过滤，成本更高且超出题干需求。
- **C ❌ 错误**：错误。指标过滤器由日志生成新指标，不能收集应用已有的自定义指标；且指标流直送 S3 无法完成题干要求的转换。
- **D ❌ 错误（你的选择）**：错误（你选的）。订阅筛选器处理的是日志而非指标，无法收集和转换应用的自定义指标，也不能自动捕获新增指标，不满足题干对指标数据的要求。

**你为什么错**
- 你选了 **D**：错误（你选的）。订阅筛选器处理的是日志而非指标，无法收集和转换应用的自定义指标，也不能自动捕获新增指标，不满足题干对指标数据的要求。

**正确思路**：CloudWatch 指标流可按命名空间订阅应用与 CloudWatch 指标，自动纳入新增指标，再经 Firehose 调用 Lambda 转换并写入 S3，全托管无需自建轮询，运维开销最低。

**错因分类（主因）**：A 概念/服务分工混淆

#### 04_监控与日志 · X-Ray 与 OpenTelemetry（错 1 题）

#### Q43｜正确答案 A、C｜你的答案 C、E｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **已选对 C**　这些选项可以保留。
> - **错选 E**　每个请求都要计算指标并发起上传调用，统计本身就增加了用户等待的时间。汇总指标也无法像请求追踪那样定位耗时发生在哪个环节。
> - **漏选 A**　在本地服务器侧安装 CloudWatch agent 采集并上传相关日志，采集在代理中完成，不阻塞请求，能提供排障所需数据。

**题干**
A DevOps team manages an API running on-premises that serves as a backend for an Amazon API Gateway endpoint. Customers have been complaining about high response latencies, which the development team has verified using the API Gateway latency metrics in Amazon CloudWatch. To identify the cause, the team needs to collect relevant data without introducing additional latency.
Which actions should be taken to accomplish this? (Choose two.)

**选项文本**
- **A.** Install the CloudWatch agent server side and configure the agent to upload relevant logs to CloudWatch.
- **B.** Enable AWS X-Ray tracing in API Gateway, modify the application to capture request segments, and upload those segments to X-Ray during each request.
- **C.** Enable AWS X-Ray tracing in API Gateway, modify the application to capture request segments, and use the X-Ray daemon to upload segments to X-Ray.
- **D.** Modify the on-premises application to send log information back to API Gateway with each request.
- **E.** Modify the on-premises application to calculate and upload statistical data relevant to the API service requests to CloudWatch metrics.

**逐项解析**
- **A ✅ 正确**：正确。在本地服务器侧安装 CloudWatch agent 采集并上传相关日志，采集在代理中完成，不阻塞请求，能提供排障所需数据。
- **B ❌ 错误**：错误。在每次请求中由应用同步上传 X-Ray 分段会阻塞请求路径，引入额外延迟，违背题干约束。
- **C ✅ 正确（你的选择）**：正确。API Gateway 启用 X-Ray，应用捕获请求分段，由 X-Ray 守护进程异步缓冲并上传，不增加请求延迟。
- **D ❌ 错误**：错误。API Gateway 不接收应用回传日志，应用无法在请求中把日志“发回”网关，方案不可行且会增加延迟。
- **E ❌ 错误（你的选择）**：错误（你选的）。每次请求中计算并上传统计指标同样是在请求路径中做网络调用，增加延迟；且统计指标无法像 X-Ray 追踪那样定位具体环节的延迟原因。

**你为什么错**
- 你选了 **E**：错误（你选的）。每次请求中计算并上传统计指标同样是在请求路径中做网络调用，增加延迟；且统计指标无法像 X-Ray 追踪那样定位具体环节的延迟原因。

**正确思路**：要定位延迟且不增加延迟，需在网关启用 X-Ray、应用捕获分段并由 X-Ray 守护进程异步批量上报（C）；同时在本地服务器安装 CloudWatch agent 采集日志上传（A），代理采集不在请求路径中，不增加延迟。

**错因分类（主因）**：A 概念/服务分工混淆

#### 04_监控与日志 · 容器可观测性与托管 Prometheus（错 1 题）

#### Q298｜正确答案 B、C、E｜你的答案 A、D、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　CloudWatch agent 以 StatefulSet 部署不适合节点级指标采集，也不是在 EKS 上观测应用延迟的推荐方式。
> - **错选 D**　CloudWatchAgentAdminPolicy 权限过大，违反最小必要权限要求。
> - **错选 F**　控制平面日志记录集群管理和审计活动，其中没有应用请求耗时。仅开启这类日志得不到题干要求的应用延迟。
> - **漏选 B**　ADOT Collector 可采集应用与基础设施指标、追踪并发送到 CloudWatch，适合排查响应时间与稳定性问题。
> - **漏选 C**　IRSA 将服务账户映射到最小权限 IAM 角色，CloudWatchAgentServerPolicy 只授予向 CloudWatch 写入所需权限，符合最小权限。
> - **漏选 E**　IRSA 依赖集群的 IAM OIDC 提供方做身份联合，必须先配置 OIDC。

**题干**
A company has a web application that is hosted on an Amazon Elastic Kubernetes Service (Amazon EKS)
cluster. The EKS cluster runs on AWS Fargate that is available through an internet-facing Application Load Balancer.
The application is experiencing stability issues that lead to longer response times. A DevOps engineer needs to configure observability in Amazon CloudWatch to troubleshoot the issue. The solution must provide only the minimum necessary permissions.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Deploy the CloudWatch agent as a Kubernetes StatefulSet to the EKS cluster.
- **B.** Deploy the AWS Distro for OpenTelemetry Collector as a Kubernetes DaemonSet to the EKS cluster.
- **C.** Associate a Kubernetes service account with an IAM role by using IAM roles for service accounts in Amazon EKS. Use the CloudWatchAgentServerPolicy AWS managed policy.
- **D.** Associate a Kubernetes service account with an IAM role by using IAM roles for service accounts in Amazon EKS. Use the CloudWatchAgentAdminPolicy AWS managed policy.
- **E.** Configure an IAM OpenID Connect (OIDC) provider for the EKS cluster.
- **F.** Enable EKS control plane logging for the EKS cluster.

**逐项解析**
- **A ❌ 错误（你的选择）**：CloudWatch agent 以 StatefulSet 部署不适合节点级指标采集，也不是在 EKS 上观测应用延迟的推荐方式；用户误选。
- **B ✅ 正确**：ADOT Collector 可采集应用与基础设施指标、追踪并发送到 CloudWatch，适合排查响应时间与稳定性问题。
- **C ✅ 正确**：IRSA 将服务账户映射到最小权限 IAM 角色，CloudWatchAgentServerPolicy 只授予向 CloudWatch 写入所需权限，符合最小权限。
- **D ❌ 错误（你的选择）**：CloudWatchAgentAdminPolicy 权限过大，违反最小必要权限要求；用户误选。
- **E ✅ 正确**：IRSA 依赖集群的 IAM OIDC 提供方做身份联合，必须先配置 OIDC。
- **F ❌ 错误（你的选择）**：控制平面日志只记录 API 审计事件，不提供应用指标或延迟可观测性，不是必要步骤；用户误选。

**你为什么错**
- 你选了 **A**：CloudWatch agent 以 StatefulSet 部署不适合节点级指标采集，也不是在 EKS 上观测应用延迟的推荐方式；用户误选。
- 你选了 **D**：CloudWatchAgentAdminPolicy 权限过大，违反最小必要权限要求；用户误选。
- 你选了 **F**：控制平面日志只记录 API 审计事件，不提供应用指标或延迟可观测性，不是必要步骤；用户误选。

**正确思路**：需在 CloudWatch 中最小权限配置可观测性：用 ADOT Collector 采集指标与追踪发往 CloudWatch；通过 EKS IRSA 为服务账户绑定 IAM 角色并先配置 IAM OIDC 提供方；权限选用仅可写入的 CloudWatchAgentServerPolicy。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 04_监控与日志 · 日志保留导出与成本优化（错 1 题）

#### Q479｜正确答案 C｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　S3 Storage Lens 提供存储用量与活动聚合指标及建议，不能生成对象级重复清单，也不能调用 Lambda 删除对象。
> - **应选 C**　Inventory 提供对象清单，Athena 根据 ETag 筛出疑似重复对象，再由 Batch Operations 调用 Lambda。分段上传等情况下 ETag 不等于整个文件的 MD5，删除前还要核实内容。
>
> AWS 文档　[分段上传与校验](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html)

**题干**
A company uses machine learning (ML) on transactional data that a development team uploads from multiple sources to an Amazon S3 bucket. The development team finds duplicate objects in the S3 bucket across multiple prefixes. The duplications are increasing the company’s storage costs.
The company wants to implement an automated solution to identify and remove duplicate objects from the S3 bucket.
Which solution will meet this requirement?

**选项文本**
- **A.** Use Amazon S3 Storage Lens to scan the S3 bucket and prefixes, create an inventory of the duplicate objects, and invoke an AWS Lambda function to delete the duplicate objects.
- **B.** Configure AWS CloudTrail to record data events for the S3 bucket. Use Amazon Athena to query S3 data events to identify duplicate objects. Use an AWS Lambda function to delete duplicate objects.
- **C.** Use Amazon S3 Inventory to generate reports. Use Amazon Athena to query the reports based on ETag values. Use S3 Batch Operations and an AWS Lambda function to remove duplicate objects.
- **D.** Use AWS Config to identify object changes. Use Amazon EventBridge to delete duplicate objects by running the aws:executeScript action in AWS Systems Manager.

**逐项解析**
- **A ❌ 错误（你的选择）**：S3 Storage Lens 提供存储用量与活动聚合指标及建议，不能生成对象级重复清单，也不能调用 Lambda 删除对象；用户误选。
- **B ❌ 错误**：CloudTrail 数据事件记录 API 操作而非对象内容或 ETag，无法据此识别重复对象。
- **C ✅ 正确**：S3 Inventory 定期输出含 ETag 的对象元数据，Athena 可 SQL 比较找出相同 ETag 的重复对象，S3 Batch Operations 配合 Lambda 批量删除。
- **D ❌ 错误**：AWS Config 跟踪资源配置变更，不提供对象级清单，也不适合用 SSM 脚本批量删除 S3 重复对象。

**你为什么错**
- 你选了 **A**：S3 Storage Lens 提供存储用量与活动聚合指标及建议，不能生成对象级重复清单，也不能调用 Lambda 删除对象；用户误选。

**正确思路**：要自动识别并删除跨前缀重复对象：用 S3 Inventory 生成含 ETag 的清单报告，用 Athena 按 ETag 查询找出重复对象，再用 S3 Batch Operations 调用 Lambda 批量删除，可扩展且无需逐个扫描。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 05_事件响应 · AWS Health 事件集成（错 1 题）

#### Q123｜正确答案 B｜你的答案 D｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　CloudTrail 记录 API 调用审计，不包含 AWS 计划维护通知，AWS Support 与 CloudTrail 集成也不是事件通知渠道。
> - **应选 B**　EventBridge 可接收 AWS Health 事件并筛选 EC2 计划维护通知，经 SNS 与 Lambda 分发到 Slack 和邮箱，并附带实例标签信息。

**题干**
A media company has several thousand Amazon EC2 instances in an AWS account. The company is using Slack and a shared email inbox for team communications and important updates. A DevOps engineer needs to send all AWS-scheduled EC2 maintenance notifications to the Slack channel and the shared inbox. The solution must include the instances’ Name and Owner tags.
Which solution will meet these requirements?

**选项文本**
- **A.** Integrate AWS Trusted Advisor with AWS Config. Configure a custom AWS Config rule to invoke an AWS Lambda function to publish notifications to an Amazon Simple Notification Service (Amazon SNS) topic. Subscribe a Slack channel endpoint and the shared inbox to the topic.
- **B.** Use Amazon EventBridge to monitor for AWS Health events. Configure the maintenance events to target an Amazon Simple Notification Service (Amazon SNS) topic. Subscribe an AWS Lambda function to the SNS topic to send notifications to the Slack channel and the shared inbox.
- **C.** Create an AWS Lambda function that sends EC2 maintenance notifications to the Slack channel and the shared inbox. Monitor EC2 health events by using Amazon CloudWatch metrics. Configure a CloudWatch alarm that invokes the Lambda function when a maintenance notification is received.
- **D.** Configure AWS Support integration with AWS CloudTrail. Create a CloudTrail lookup event to invoke an AWS Lambda function to pass EC2 maintenance notifications to Amazon Simple Notification Service (Amazon SNS). Configure Amazon SNS to target the Slack channel and the shared inbox.

**逐项解析**
- **A ❌ 错误**：Trusted Advisor 与 Config 不提供 AWS 计划维护事件通知流，自定义 Config 规则也无法捕获维护事件。
- **B ✅ 正确**：EventBridge 可接收 AWS Health 事件并筛选 EC2 计划维护通知，经 SNS 与 Lambda 分发到 Slack 和邮箱，并附带实例标签信息。
- **C ❌ 错误**：CloudWatch 指标不包含计划维护通知，无法用指标告警触发 Lambda。
- **D ❌ 错误（你的选择）**：CloudTrail 记录 API 调用审计，不包含 AWS 计划维护通知，AWS Support 与 CloudTrail 集成也不是事件通知渠道；用户误选。

**你为什么错**
- 你选了 **D**：CloudTrail 记录 API 调用审计，不包含 AWS 计划维护通知，AWS Support 与 CloudTrail 集成也不是事件通知渠道；用户误选。

**正确思路**：AWS 计划维护通知属于 AWS Health 事件，可通过 EventBridge 捕获并路由到 SNS，再经 Lambda 格式化发送到 Slack 和共享邮箱，并可查询受影响实例的 Name 与 Owner 标签一并输出。

**错因分类（主因）**：A 概念/服务分工混淆

#### 05_事件响应 · Auto Scaling 活动与生命周期排查（错 1 题）

#### Q73｜正确答案 A｜你的答案 C｜错因：D 场景目标/优化词误判

> **作答复盘**
> - **错选 C**　Running 状态的预热池实例持续产生计算费用，虽然能缩短启动时间，但不是最具成本效益的方案。
> - **应选 A**　Stopped 状态的预热实例仅产生存储费用，需要时快速启动。生命周期钩子在应用就绪后再完成，避免过早接收流量，成本最低。

**题干**
A company has an application that runs on Amazon EC2 instances that are in an Auto Scaling group.
When the application starts up, the application needs to process data from an Amazon S3 bucket before the application can start to serve requests.
The size of the data that is stored in the S3 bucket is growing. When the Auto Scaling group adds new instances, the application now takes several minutes to download and process the data before the application can serve requests. The company must reduce the time that elapses before new EC2 instances are ready to serve requests.
Which solution is the MOST cost-effective way to reduce the application startup time?

**选项文本**
- **A.** Configure a warm pool for the Auto Scaling group with warmed EC2 instances in the Stopped state. Configure an autoscaling:EC2_INSTANCE_LAUNCHING lifecycle hook on the Auto Scaling group. Modify the application to complete the lifecycle hook when the application is ready to serve requests.
- **B.** Increase the maximum instance count of the Auto Scaling group. Configure an autoscaling:EC2_INSTANCE_LAUNCHING lifecycle hook on the Auto Scaling group. Modify the application to complete the lifecycle hook when the application is ready to serve requests.
- **C.** Configure a warm pool for the Auto Scaling group with warmed EC2 instances in the Running state. Configure an autoscaling:EC2_INSTANCE_LAUNCHING lifecycle hook on the Auto Scaling group. Modify the application to complete the lifecycle hook when the application is ready to serve requests.
- **D.** Increase the maximum instance count of the Auto Scaling group. Configure an autoscaling:EC2_INSTANCE_LAUNCHING lifecycle hook on the Auto Scaling group. Modify the application to complete the lifecycle hook and to place the new instance in the Standby state when the application is ready to serve requests.

**逐项解析**
- **A ✅ 正确**：正确。Stopped 状态的预热实例仅产生存储费用，需要时快速启动；生命周期钩子在应用就绪后再完成，避免过早接收流量，成本最低。
- **B ❌ 错误**：错误。增大最大实例数不缩短单实例的下载与处理耗时，只会增加实例和费用，未解决启动慢的问题。
- **C ❌ 错误（你的选择）**：错误（你选的）。Running 状态的预热池实例持续产生计算费用，虽然能缩短启动时间，但不是最具成本效益的方案。
- **D ❌ 错误**：错误。增大最大实例数无助于缩短启动时间；钩子完成后进入 Standby 还会把实例移出服务，且 Standby 同样持续计费，不能解决问题。

**你为什么错**
- 你选了 **C**：错误（你选的）。Running 状态的预热池实例持续产生计算费用，虽然能缩短启动时间，但不是最具成本效益的方案。

**正确思路**：预热池中 Stopped 状态的实例不收取计算费用（仅 EBS 存储），需要时可快速运行并拉取数据；配合启动生命周期钩子，在应用处理完数据前不加入服务，既缩短就绪时间又最省钱。

**错因分类（主因）**：D 场景目标/优化词误判

#### 05_事件响应 · Kinesis 事件流处理（错 1 题）

#### Q217｜正确答案 A、B、F｜你的答案 B、D、F｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 B、F**　这些选项可以保留。
> - **错选 D**　增大批次没有增加消费者的读取带宽。多个消费者仍会竞争同一分片的吞吐量，单次需要处理的记录却更多。
> - **漏选 A**　增强扇出为消费者提供专用吞吐，减少与其他消费者争用分片读取。

**题干**
A company has an application that runs on AWS Lambda and sends logs to Amazon CloudWatch Logs.
An Amazon Kinesis data stream is subscribed to the log groups in CloudWatch Logs. A single consumer Lambda function processes the logs from the data stream and stores the logs in an Amazon S3 bucket.
The company’s DevOps team has noticed high latency during the processing and ingestion of some logs.
Which combination of steps will reduce the latency? (Choose three.)

**选项文本**
- **A.** Create a data stream consumer with enhanced fan-out. Set the Lambda function that processes the logs as the consumer.
- **B.** Increase the ParallelizationFactor setting in the Lambda event source mapping.
- **C.** Configure reserved concurrency for the Lambda function that processes the logs.
- **D.** Increase the batch size in the Kinesis data stream.
- **E.** Turn off the ReportBatchItemFailures setting in the Lambda event source mapping.
- **F.** Increase the number of shards in the Kinesis data stream.

**逐项解析**
- **A ✅ 正确**：增强扇出为消费者提供专用吞吐，减少与其他消费者争用分片读取。
- **B ✅ 正确（你的选择）**：提高 ParallelizationFactor 让单分片可并发处理更多批次，提升处理并行度。
- **C ❌ 错误**：预留并发只是保证/限制可用并发配额，不提升 Kinesis 读取并行度，不能降低延迟。
- **D ❌ 错误（你的选择）**：增大批处理大小会让 Lambda 等更久凑批、单批处理更慢，反而增加延迟；用户选 D 方向错误。
- **E ❌ 错误**：关闭 ReportBatchItemFailures 后批内部分失败会整批重试，增加重复处理与延迟。
- **F ✅ 正确（你的选择）**：增加分片提高流的总并发读取能力，缩短积压与延迟。

**你为什么错**
- 你选了 **D**：增大批处理大小会让 Lambda 等更久凑批、单批处理更慢，反而增加延迟；用户选 D 方向错误。

**正确思路**：降低 Kinesis 日志消费延迟需提升并行吞吐：启用增强扇出并把处理 Lambda 设为消费者获得专用吞吐；在事件源映射提高 ParallelizationFactor 让同一分片并行更多批次；增加分片数提高整体并行度。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 05_事件响应 · Lambda 与 Step Functions 修复编排（错 1 题）

#### Q265｜正确答案 D｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　Kinesis + Lambda 只解决了输入解耦和并行消费，多步顺序、每步状态保存与失败步骤单独重试仍需自己在代码中实现，未满足只重跑失败步骤。
> - **应选 D**　用 Step Functions 把各步骤解耦为任务并调用 Lambda（每步 5 分钟内，适配 Lambda），借助状态机重试与捕获，仅重跑失败步骤。

**题干**
A company is running a custom-built application that processes records. All the components run on Amazon EC2 instances that run in an Auto Scaling group. Each record's processing is a multistep sequential action that is compute-intensive. Each step is always completed in 5 minutes or less.
A limitation of the current system is that if any steps fail, the application has to reprocess the record from the beginning. The company wants to update the architecture so that the application must reprocess only the failed steps.
What is the MOST operationally efficient solution that meets these requirements?

**选项文本**
- **A.** Create a web application to write records to Amazon S3. Use S3 Event Notifications to publish to an Amazon Simple Notification Service (Amazon SNS) topic. Use an EC2 instance to poll Amazon SNS and start processing. Save intermediate results to Amazon S3 to pass on to the next step.
- **B.** Perform the processing steps by using logic in the application. Convert the application code to run in a container. Use AWS Fargate to manage the container instances. Configure the container to invoke itself to pass the state from one step to the next.
- **C.** Create a web application to pass records to an Amazon Kinesis data stream. Decouple the processing by using the Kinesis data stream and AWS Lambda functions.
- **D.** Create a web application to pass records to AWS Step Functions. Decouple the processing into Step Functions tasks and AWS Lambda functions.

**逐项解析**
- **A ❌ 错误**：错误。用 EC2 轮询 SNS 并自建处理，仍需自行管理步骤状态和失败重跑，轮询模式效率低，无法保证只重做失败步骤。
- **B ❌ 错误**：错误。容器内用代码串联步骤并自我调用，没有内建的状态与重试编排，失败仍旧从头开始，运维复杂。
- **C ❌ 错误（你的选择）**：错误（你选的）。Kinesis + Lambda 只解决了输入解耦和并行消费，多步顺序、每步状态保存与失败步骤单独重试仍需自己在代码中实现，未满足只重跑失败步骤。
- **D ✅ 正确**：正确。用 Step Functions 把各步骤解耦为任务并调用 Lambda（每步 5 分钟内，适配 Lambda），借助状态机重试与捕获，仅重跑失败步骤。

**你为什么错**
- 你选了 **C**：错误（你选的）。Kinesis + Lambda 只解决了输入解耦和并行消费，多步顺序、每步状态保存与失败步骤单独重试仍需自己在代码中实现，未满足只重跑失败步骤。

**正确思路**：Step Functions 原生编排多步顺序任务，每个步骤是独立状态，可配置重试与错误捕获，失败时只重跑失败步骤并从上次状态继续，无需从头重处理，运维最省心。

**错因分类（主因）**：A 概念/服务分工混淆

#### 05_事件响应 · Trusted Advisor 与服务配额监控（错 1 题）

#### Q182｜正确答案 B｜你的答案 C｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 C**　AWS Health Dashboard 反映服务事件与账户健康问题，并不监控服务配额使用是否接近上限，其事件模式不适用。
> - **应选 B**　用 Lambda 定期刷新 Trusted Advisor 检查，EventBridge 规则匹配 Trusted Advisor 事件并触发 Lambda 通知负责人，复用现成检查，开发量最小。

**题干**
A company has multiple development groups working in a single shared AWS account. The senior manager of the groups wants to be alerted via a third-party API call when the creation of resources approaches the service limits for the account.
Which solution will accomplish this with the LEAST amount of development effort?

**选项文本**
- **A.** Create an Amazon EventBridge rule that runs periodically and targets an AWS Lambda function. Within the Lambda function, evaluate the current state of the AWS environment and compare deployed resource values to resource limits on the account. Notify the senior manager if the account is approaching a service limit.
- **B.** Deploy an AWS Lambda function that refreshes AWS Trusted Advisor checks, and configure an Amazon EventBridge rule to run the Lambda function periodically. Create another EventBridge rule with an event pattern matching Trusted Advisor events and a target Lambda function. In the target Lambda function, notify the senior manager.
- **C.** Deploy an AWS Lambda function that refreshes AWS Health Dashboard checks, and configure an Amazon EventBridge rule to run the Lambda function periodically. Create another EventBridge rule with an event pattern matching Health Dashboard events and a target Lambda function. In the target Lambda function, notify the senior manager.
- **D.** Add an AWS Config custom rule that runs periodically, checks the AWS service limit status, and streams notifications to an Amazon Simple Notification Service (Amazon SNS) topic. Deploy an AWS Lambda function that notifies the senior manager, and subscribe the Lambda function to the SNS topic.

**逐项解析**
- **A ❌ 错误**：错误。在 Lambda 中自行查询并比较资源已用量与配额上限，需要编写大量采集和判断逻辑，开发工作量较大。
- **B ✅ 正确**：正确。用 Lambda 定期刷新 Trusted Advisor 检查，EventBridge 规则匹配 Trusted Advisor 事件并触发 Lambda 通知负责人，复用现成检查，开发量最小。
- **C ❌ 错误（你的选择）**：错误（你选的）。AWS Health Dashboard 反映服务事件与账户健康问题，并不监控服务配额使用是否接近上限，其事件模式不适用。
- **D ❌ 错误**：错误。AWS Config 自定义规则需自行编写逻辑检测服务限制，再经 SNS 触发 Lambda，开发和运维开销最大。

**你为什么错**
- 你选了 **C**：错误（你选的）。AWS Health Dashboard 反映服务事件与账户健康问题，并不监控服务配额使用是否接近上限，其事件模式不适用。

**正确思路**：Trusted Advisor 提供 Service Limits 等服务配额使用检查，可由 Lambda 刷新检查，并由 EventBridge 规则匹配 Trusted Advisor 事件再触发 Lambda 调用第三方 API 告警，几乎无需自研逻辑，开发量最小。

**错因分类（主因）**：A 概念/服务分工混淆

#### 05_事件响应 · 告警到工单与聊天自动化（错 1 题）

#### Q79｜正确答案 B｜你的答案 A｜错因：E 题干缺漏/低置信题

> **作答复盘**
> - **错选 A**　构建、部署失败虽然也会出现 FAILED，但动作类别是 Build 或 Deploy。过滤条件还要求 category 等于 Approval，所以这两类事件都会被排除。
> - **应选 B**　同时满足 Approval 和 FAILED 的审批动作才会命中，包括被拒绝而失败的审批。模式没有限定流水线名称，因而覆盖所有流水线。

**题干**
A company is implementing AWS CodePipeline to automate its testing process. The company wants to be notified when the execution state fails and used the following custom event pattern in Amazon EventBridge:
Which type of events will match this event pattern?

**选项文本**
- **A.** Failed deploy and build actions across all the pipelines
- **B.** All rejected or failed approval actions across all the pipelines
- **C.** All the events across all pipelines
- **D.** Approval actions across all the pipelines

**逐项解析**
- **A ❌ 错误（你的选择）**：构建/部署动作失败的 detail-type 与审批动作不同，不匹配该审批事件模式；用户选 A 混淆了动作类型。
- **B ✅ 正确**：模式限定审批动作且只匹配 REJECTED/FAILED，正好覆盖所有流水线的被拒/失败审批。
- **C ❌ 错误**：模式带审批动作与失败状态过滤，远非匹配所有流水线事件。
- **D ❌ 错误**：模式还匹配拒绝/失败状态，并非所有审批动作都匹配。

**你为什么错**
- 你选了 **A**：构建/部署动作失败的 detail-type 与审批动作不同，不匹配该审批事件模式；用户选 A 混淆了动作类型。

**正确思路**：该自定义事件模式限定了 CodePipeline 审批动作（Approval）的执行状态事件，并匹配拒绝/失败结果，且无流水线名称过滤，因此匹配所有流水线中被拒绝或失败的审批动作。

**错因分类（主因）**：E 题干缺漏/低置信题

#### 05_事件响应 · 根因分析与故障定位（错 1 题）

#### Q357｜正确答案 A｜你的答案 D｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　未在集群上开启 DevOps Guru，无法监控该集群。额外用 EventBridge 接收数据库事件属冗余。
> - **应选 A**　在集群开启 Performance Insights 与 DevOps Guru，并由 DevOps Guru 经 SNS 通知，正好满足主动洞察与推荐动作。

**题干**
A company uses an Amazon Aurora PostgreSQL DB cluster and loads transactional data into the database every 5 hours. Data analysts use the Aurora PostgreSQL database to run short-running queries, create complex aggregated queries, and create simple reports that use the data. The data analysts also manually update the data, including deleting and inserting data.
The data analysts have reported performance issues. The database team recently identified a long-running idle transaction connection that affected performance by blocking other queries and preventing VACUUM operations. The team wants to be proactively notified about these potential operational issues and about the recommended actions to fix the issues.
The company's AWS account uses Amazon DevOps Guru to monitor all the applications in the account.
Which solution will meet these requirements?

**选项文本**
- **A.** Turn on Performance Insights and DevOps Guru in the existing Aurora PostgreSQL DB cluster. Configure DevOps Guru to send notifications to the database team by using Amazon Simple Notification Service (Amazon SNS).
- **B.** Turn on Performance Insights in the existing Aurora PostrgreSQL DB cluster. Configure Amazon EventBridge to receive events from the existing Aurora PostgreSQL DB cluster. Configure the Aurora PostgreSQL DB cluster to send notifications to the database team by using Amazon Simple Notification Service (Amazon SNS).
- **C.** Turn on Performance Insights and DevOps Guru in the existing Aurora PostgreSQL DB cluster. Configure the Aurora PostgreSQL DB cluster to send notifications to the database team by using Amazon Simple Email Service (Amazon SES).
- **D.** Turn on Performance Insights in the existing Aurora PostrgreSQL DB cluster. Configure Amazon EventBridge to receive events from the existing Aurora PostgreSQL DB cluster. Configure DevOps Guru to send notifications to the database team by using Amazon Simple Notification Service (Amazon SNS).

**逐项解析**
- **A ✅ 正确**：在集群开启 Performance Insights 与 DevOps Guru，并由 DevOps Guru 经 SNS 通知，正好满足主动洞察与推荐动作。
- **B ❌ 错误**：仅开 Performance Insights 并配 EventBridge，缺少 DevOps Guru 的主动运维洞察和建议。
- **C ❌ 错误**：DevOps Guru 原生集成 SNS，改用 SES 引入邮件发送且未体现通知配置，不是标准方案。
- **D ❌ 错误（你的选择）**：未在集群上开启 DevOps Guru，无法监控该集群；额外用 EventBridge 接收数据库事件属冗余。用户选 D 漏了启用 DevOps Guru。

**你为什么错**
- 你选了 **D**：未在集群上开启 DevOps Guru，无法监控该集群；额外用 EventBridge 接收数据库事件属冗余。用户选 D 漏了启用 DevOps Guru。

**正确思路**：DevOps Guru 能主动分析 Aurora PostgreSQL 性能并给出长时间空闲事务阻塞查询与 VACUUM 的原因和修复建议；在现有集群同时开启 Performance Insights 与 DevOps Guru，并让 DevOps Guru 通过 SNS 通知数据库团队，满足主动告警与建议。

**错因分类（主因）**：A 概念/服务分工混淆

#### 05_事件响应 · 自愈与故障转移（错 1 题）

#### Q414｜正确答案 C｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　设置容量为 1 只能保证伸缩组补回一台实例。新建实例的 ID 会变，无法按题意保留故障实例的身份与配置。
> - **应选 C**　StatusCheckFailed_System 的 ALARM 配合 EC2 recover 动作，在健康硬件上恢复原实例。

**题干**
A company runs a development environment website and database on an Amazon EC2 instance that uses Amazon Elastic Block Store (Amazon EBS) storage. The company wants to make the instance more resilient to underlying hardware issues. The company wants to automatically recover the EC2 instance if AWS determines the instance has lost network connectivity.
Which solution will meet these requirements?

**选项文本**
- **A.** Add the EC2 instance to an Auto Scaling group. Set the minimum, maximum, and desired capacity to 1.
- **B.** Add the EC2 instance to an Auto Scaling group. Configure a lifecycle hook to detach the EBS volume if the EC2 instance shuts down or terminates
- **C.** Create an Amazon CloudWatch alarm for the StatusCheckFailed_System metric. Add an EC2 action to recover the instance when the alarm state is in ALARM
- **D.** Create an Amazon CloudWatch alarm for the NetworkOut metric. Add an EC2 action to recover the instance when the alarm state is in INSUFFICIENT_DATA.

**逐项解析**
- **A ❌ 错误（你的选择）**：ASG 会终止并用新实例替换，不保留原实例与配置，且不基于系统状态检查恢复；容量设 1 达不到 recover 效果。用户选 A。
- **B ❌ 错误**：生命周期钩子用于启动/终止时暂停执行自定义动作，与网络中断恢复无关。
- **C ✅ 正确**：StatusCheckFailed_System 的 ALARM 配合 EC2 recover 动作，在健康硬件上恢复原实例。
- **D ❌ 错误**：NetworkOut 不是系统状态检查指标，且用 INSUFFICIENT_DATA 而非 ALARM 作触发，不成立。

**你为什么错**
- 你选了 **A**：ASG 会终止并用新实例替换，不保留原实例与配置，且不基于系统状态检查恢复；容量设 1 达不到 recover 效果。用户选 A。

**正确思路**：AWS 检测到实例失去网络连通性时系统状态检查失败，CloudWatch 的 StatusCheckFailed_System 进入 ALARM；为告警添加 EC2 recover 动作可在健康硬件上恢复原实例，保留实例 ID、配置与所挂 EBS 卷。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · IAM Access Analyzer 访问分析（错 1 题）

#### Q186｜正确答案 A｜你的答案 D｜错因：C 审题/多选条件漏判

> **作答复盘**
> - **错选 D**　D 已把账户移入新 OU，却把允许列表挂在管理账户上。移除 OU 的 FullAWSAccess 后，这张列表没有在目标 OU 生效，可能连原来使用的服务也被拦住。
> - **应选 A**　把只含活跃服务的允许列表挂在目标 OU，再分离该 OU 的 FullAWSAccess。这样 OU 中的账户才会受到这份服务范围限制。

**题干**
A company is launching an application. The application must use only approved AWS services. The account that runs the application was created less than 1 year ago and is assigned to an AWS Organizations OU.
The company needs to create a new Organizations account structure. The account structure must have an appropriate SCP that supports the use of only services that are currently active in the AWS account. The company will use AWS Identity and Access Management (IAM) Access Analyzer in the solution.
Which solution will meet these requirements?

**选项文本**
- **A.** Create an SCP that allows the services that IAM Access Analyzer identifies. Create an OU for the account. Move the account into the new OU. Attach the new SCP to the new OU. Detach the default FullAWSAccess SCP from the new OU.
- **B.** Create an SCP that denies the services that IAM Access Analyzer identifies. Create an OU for the account. Move the account into the new OU. Attach the new SCP to the new OU.
- **C.** Create an SCP that allows the services that IAM Access Analyzer identifies. Attach the new SCP to the organization's root.
- **D.** Create an SCP that allows the services that IAM Access Analyzer identifies. Create an OU for the account. Move the account into the new OU. Attach the new SCP to the management account. Detach the default FullAWSAccess SCP from the new OU.

**逐项解析**
- **A ✅ 正确**：按 Access Analyzer 识别服务创建允许 SCP，放新 OU 并分离 FullAWSAccess，恰好实现仅当前活跃服务的白名单。
- **B ❌ 错误**：拒绝列表无法覆盖所有未列出的服务，不能满足‘只允许活跃服务’的白名单要求。
- **C ❌ 错误**：附加到组织根会作用于所有账户，未建立新 OU 结构，也未分离 FullAWSAccess，白名单不生效。
- **D ❌ 错误（你的选择）**：SCP 对管理账户无效，且未把 SCP 附加到新 OU、未移入账户；只分离 FullAWSAccess 反而无有效允许。用户选 D 混淆了 SCP 作用对象。

**你为什么错**
- 你选了 **D**：SCP 对管理账户无效，且未把 SCP 附加到新 OU、未移入账户；只分离 FullAWSAccess 反而无有效允许。用户选 D 混淆了 SCP 作用对象。

**正确思路**：SCP 是允许列表机制，必须同时去掉默认 FullAWSAccess 才能只放行选定服务。用 IAM Access Analyzer 依据账户过去使用的服务生成列表并创建 SCP，新建 OU、移入账户、附加 SCP 后分离 FullAWSAccess，即可仅允许当前活跃服务。

**错因分类（主因）**：C 审题/多选条件漏判

#### 06_安全与合规 · IAM Identity Center 与身份联合（错 1 题）

#### Q270｜正确答案 A、D、F｜你的答案 B、C、F｜错因：B 机制细节/配置边界不清

> **作答复盘　·　注意题库前提**
> - **已选对 F**　这些选项可以保留。
> - **题库未计分 B**　这项与题库给分不同，但路径有依据。组织实例在管理账户启用，再把日常管理委派给成员账户，并不会因此授予团队登录管理账户的权限。
> - **错选 C**　AWSSSODirectoryAdministrator 授予目录管理权限。题目要为成员账户配置权限集和分配，开放目录管理既超出需要，也没有解决这项授权。
> - **题库选项 A**　题库想让团队只使用新账户。但在成员账户单独启用的账户实例不能管理组织内各账户的访问权限。这里要区分组织实例的位置和日常管理的账户。
> - **漏选 D**　将面向成员账户管理的 AWSSSOMemberAccountAdministrator 放入权限集后分配给团队组，按职责限制管理范围。
>
> AWS 文档　[组织实例](https://docs.aws.amazon.com/singlesignon/latest/userguide/organization-instances-identity-center.html) · [委派管理](https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html)

**题干**
A company uses AWS Organizations to manage hundreds of AWS accounts. The company has a team that is responsible for AWS Identity and Access Management (IAM).
The IAM team wants to implement AWS IAM Identity Center (AWS Single Sign-On). The IAM team must have only the minimum needed permissions to manage IAM Identity Center. The IAM team must not be able to gain unneeded access to the Organizations management account. The IAM team must be able to provision new IAM Identity Center permission sets and assignments for existing and new member accounts.
Which combination of steps will meet these requirements? (Choose three.)

**选项文本**
- **A.** Create a new AWS account for the IAM team. In the new account, enable IAM Identity Center. In the Organizations management account, register the new account as a delegated administrator for IAM Identity Center.
- **B.** Create a new AWS account for the IAM team. In the Organizations management account, enable IAM Identity Center. In the Organizations management account, register the new account as a delegated administrator for IAM Identity Center.
- **C.** In IAM Identity Center, create users and a group for the IAM team. Add the users to the group. Create a new permission set. Attach the AWSSSODirectoryAdministrator managed IAM policy to the group.
- **D.** In IAM Identity Center, create users and a group for the IAM team. Add the users to the group. Create a new permission set. Attach the AWSSSOMemberAccountAdministrator managed IAM policy to the group.
- **E.** Assign the permission set to the Organizations management account. Allow the IAM team group to use the permission set.
- **F.** Assign the permission set to the new AWS account. Allow the IAM team group to use the permission set.

**逐项解析**
- **A ✅ 正确**：在专用新账户启用 Identity Center 并由管理账户注册为委托管理员，可隔离管理账户权限。
- **B ❌ 错误（你的选择）**：先在管理账户启用会使实例以管理账户为中心，无法把新账户注册为委托管理员，团队可能触达管理账户，违背要求。
- **C ❌ 错误（你的选择）**：AWSSSODirectoryAdministrator 管理目录用户/组权限过宽，不符合最小权限，需要成员账户管理权限集。
- **D ✅ 正确**：AWSSSOMemberAccountAdministrator 足以创建权限集与分配到成员账户，权限最小。
- **E ❌ 错误**：分配给管理账户会让团队获得管理账户访问，违反‘不得获得管理账户不必要访问’。
- **F ✅ 正确（你的选择）**：把权限集分配给新账户，团队组通过它登录并管理权限集与分配。

**你为什么错**
- 你选了 **B**：先在管理账户启用会使实例以管理账户为中心，无法把新账户注册为委托管理员，团队可能触达管理账户，违背要求。
- 你选了 **C**：AWSSSODirectoryAdministrator 管理目录用户/组权限过宽，不符合最小权限，需要成员账户管理权限集。

**正确思路**：要让 IAM 团队以最小权限管理 Identity Center 且不获管理账户多余权限：新建专用账户并在其中启用 Identity Center，由管理账户将其注册为委托管理员；权限集附加 AWSSSOMemberAccountAdministrator 以管理成员账户权限集与分配；再将该权限集分配给新账户供团队组使用。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 06_安全与合规 · KMS 与 ACM 加密管理（错 1 题）

#### Q239｜正确答案 B｜你的答案 A｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 A**　题干已说明有一个专门创建、供服务账号承担的 IAM 角色去访问 Secrets Manager，问题不在 EKS 集群角色，而在 KMS 密钥策略未授权该调用角色。
> - **应选 B**　密钥策略缺少对服务账号所承担 IAM 角色的解密授权，是 Secrets Manager 因 KMS 拒绝而返回 403 的根因。

**题干**
A company uses an Amazon Elastic Kubernetes Service (Amazon EKS) cluster to deploy its web applications on containers. The web applications contain confidential data that cannot be decrypted without specific credentials.
A DevOps engineer has stored the credentials in AWS Secrets Manager. The secrets are encrypted by an AWS Key Management Service (AWS KMS) customer managed key. A Kubernetes service account for a third-party tool makes the secrets available to the applications. The service account assumes an IAM role that the company created to access the secrets.
The service account receives an Access Denied (403 Forbidden) error while trying to retrieve the secrets from Secrets Manager.
What is the root cause of this issue?

**选项文本**
- **A.** The IAM role that is attached to the EKS cluster does not have access to retrieve the secrets from Secrets Manager.
- **B.** The key policy for the customer managed key does not allow the Kubernetes service account IAM role to use the key.
- **C.** The key policy for the customer managed key does not allow the EKS cluster IAM role to use the key.
- **D.** The IAM role that is assumed by the Kubernetes service account does not have permission to access the EKS cluster.

**逐项解析**
- **A ❌ 错误（你的选择）**：错选。题干已说明有一个专门创建、供服务账号承担的 IAM 角色去访问 Secrets Manager，问题不在 EKS 集群角色，而在 KMS 密钥策略未授权该调用角色。
- **B ✅ 正确**：密钥策略缺少对服务账号所承担 IAM 角色的解密授权，是 Secrets Manager 因 KMS 拒绝而返回 403 的根因。
- **C ❌ 错误**：EKS 集群角色用于集群控制面操作，不参与应用调用 Secrets Manager 时的密钥解密，无需其访问密钥。
- **D ❌ 错误**：若角色无权访问 EKS 集群，故障会出现在身份挂载阶段，而不是已成功向 Secrets Manager 发起调用后返回 403；角色权限问题而非集群访问问题。

**你为什么错**
- 你选了 **A**：错选。题干已说明有一个专门创建、供服务账号承担的 IAM 角色去访问 Secrets Manager，问题不在 EKS 集群角色，而在 KMS 密钥策略未授权该调用角色。

**正确思路**：Secrets Manager 中的密钥由客户管理 KMS 密钥加密，获取密钥值时要解密，凭据持有方（Service Account 承担的 IAM 角色）必须在 KMS key policy 中获得 kms:Decrypt/GenerateDataKey 等权限，否则返回 AccessDenied。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · Macie 敏感数据发现（错 1 题）

#### Q169｜正确答案 A、D｜你的答案 A、E｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **已选对 A**　这些选项可以保留。
> - **错选 E**　题干未说明桶按 production 标签区分，只扫描标记为 production 的对象会漏掉其他环境与未打标签桶的敏感数据发现，不能只靠假设的标签做成本优化。
> - **漏选 D**　用最后修改时间条件限定扫描范围，只发现近期变更对象，避免反复扫描历史数据而不损失新数据发现能力。

**题干**
A company has a new AWS account that teams will use to deploy various applications. The teams will create many Amazon S3 buckets for application-specific purposes and to store AWS CloudTrail logs. The company has enabled Amazon Macie for the account.
A DevOps engineer needs to optimize the Macie costs for the account without compromising the account's functionality.
Which solutions will meet these requirements? (Choose two.)

**选项文本**
- **A.** Exclude S3 buckets that contain CloudTrail logs from automated discovery.
- **B.** Exclude S3 buckets that have public read access from automated discovery.
- **C.** Configure scheduled daily discovery jobs for all S3 buckets in the account.
- **D.** Configure discovery jobs to include S3 objects based on the last modified criterion.
- **E.** Configure discovery jobs to include S3 objects that are tagged as production only.

**逐项解析**
- **A ✅ 正确（你的选择）**：CloudTrail 日志桶对象量大、敏感数据发现价值低，排除在自动发现之外能明显降低扫描成本且不影响功能。
- **B ❌ 错误**：公开读桶往往正是高风险区域，排除它会漏掉最需要发现泄露的桶，不能以省钱为由排除。
- **C ❌ 错误**：每日对全部桶做发现作业是成本最高、最耗资源的配置，与优化成本的目标相反。
- **D ✅ 正确**：用最后修改时间条件限定扫描范围，只发现近期变更对象，避免反复扫描历史数据而不损失新数据发现能力。
- **E ❌ 错误（你的选择）**：错选。题干未说明桶按 production 标签区分，只扫描标记为 production 的对象会漏掉其他环境与未打标签桶的敏感数据发现，不能只靠假设的标签做成本优化。

**你为什么错**
- 你选了 **E**：错选。题干未说明桶按 production 标签区分，只扫描标记为 production 的对象会漏掉其他环境与未打标签桶的敏感数据发现，不能只靠假设的标签做成本优化。

**正确思路**：Macie 按被扫描数据和对象数量计费。CloudTrail 日志桶量大且不含需发现业务敏感数据，排除可显著节省费用；按对象最后修改时间筛选只扫描近期对象，减少重复扫描全部历史对象。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 06_安全与合规 · Secrets Manager 凭证轮换（错 1 题）

#### Q433｜正确答案 D｜你的答案 A｜错因：B 机制细节/配置边界不清

> **作答复盘**
> - **错选 A**　Secrets Manager 托管轮换不支持 ElastiCache(Redis OSS) 用户凭证，需使用对应 Lambda 模板。且未设置轮换窗口与保留路径，无法满足轮换要求。
> - **应选 D**　Secrets Manager 提供 ElastiCache(Redis OSS) 轮换 Lambda 模板，设 60 天计划和轮换窗口即可自动轮换。应用通过 Parameter Store 保留路径读取机密，满足全部要求。

**题干**
A company requires all its employees to access secrets and parameters through AWS Systems Manager Parameter Store. All secrets must automatically rotate every 60 days.
A DevOps engineer must add a new secret to give an application access to an Amazon ElastiCache (Redis OSS) cluster.
Which solution will meet these requirements with the LEAST operational overhead?

**选项文本**
- **A.** Create the secret in AWS Secrets Manager. Enable managed rotation. Set the rotation frequency to 60 days. Configure the application to reference the secret value by using the fully qualified path in Parameter Store.
- **B.** Create the secret in Parameter Store. Enable automatic rotation. Set the rotation frequency to 60 days. Configure the application to reference the secret value by using the fully qualified path in Parameter Store.
- **C.** Create the secret in Parameter Store. Create an AWS Lambda function to rotate the secret. Configure an Amazon EventBridge event to invoke the Lambda function every 60 days. Configure the application to provide the unique secret name to Parameter Store to retrieve the secret.
- **D.** Create the secret in AWS Secrets Manager. Enable rotation by AWS Lambda function. Use the Secrets Manager provided Lambda template for ElastiCache (Redis OSS) secrets. Set the rotation schedule to 60 days. Set a rotation window duration in Secrets Manager. Configure the application to provide the full reserved path to Parameter Store when the application accesses the secret.

**逐项解析**
- **A ❌ 错误（你的选择）**：错误（你选的）。Secrets Manager 托管轮换不支持 ElastiCache(Redis OSS) 用户凭证，需使用对应 Lambda 模板；且未设置轮换窗口与保留路径，无法满足轮换要求。
- **B ❌ 错误**：错误。Parameter Store 不提供密钥自动轮换功能，无法做到每 60 天自动轮换。
- **C ❌ 错误**：错误。在 Parameter Store 中自建 Lambda + EventBridge 定时轮换属于自定义实现，参数本身无轮换机制，运维开销高，不符合最低开销要求。
- **D ✅ 正确**：正确。Secrets Manager 提供 ElastiCache(Redis OSS) 轮换 Lambda 模板，设 60 天计划和轮换窗口即可自动轮换；应用通过 Parameter Store 保留路径读取机密，满足全部要求。

**你为什么错**
- 你选了 **A**：错误（你选的）。Secrets Manager 托管轮换不支持 ElastiCache(Redis OSS) 用户凭证，需使用对应 Lambda 模板；且未设置轮换窗口与保留路径，无法满足轮换要求。

**正确思路**：Parameter Store 不支持密钥自动轮换，需在 Secrets Manager 创建密钥，用官方提供的 ElastiCache(Redis OSS) 轮换 Lambda 模板按 60 天计划轮换并设轮换窗口，应用通过 Parameter Store 的 /aws/reference/secretsmanager/ 保留路径读取，运维开销最低。

**错因分类（主因）**：B 机制细节/配置边界不清

#### 06_安全与合规 · Security Hub 多账户集中与自动化（错 1 题）

#### Q170｜正确答案 B、C｜你的答案 B、E｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **已选对 B**　这些选项可以保留。
> - **错选 E**　Amazon Inspector 只做工作负载漏洞扫描，结果有限，不能跨账户汇聚并分组各类安全发现形成整体安全态势，应使用 Security Hub。
> - **漏选 C**　Security Hub 可跨账户集中收集、分组安全发现，并能在账户加入组织时自动检测/启用新账户，维持统一安全态势。

**题干**
A company uses an organization in AWS Organizations to manage its AWS accounts. The company recently acquired another company that has standalone AWS accounts. The acquiring company's DevOps team needs to consolidate the administration of the AWS accounts for both companies and retain full administrative control of the accounts. The DevOps team also needs to collect and group findings across all the accounts to implement and maintain a security posture.
Which combination of steps should the DevOps team take to meet these requirements? (Choose two.)

**选项文本**
- **A.** Invite the acquired company's AWS accounts to join the organization. Create an SCP that has full administrative privileges. Attach the SCP to the management account.
- **B.** Invite the acquired company's AWS accounts to join the organization. Create the OrganizationAccountAccessRole IAM role in the invited accounts. Grant permission to the management account to assume the role.
- **C.** Use AWS Security Hub to collect and group findings across all accounts. Use Security Hub to automatically detect new accounts as the accounts are added to the organization.
- **D.** Use AWS Firewall Manager to collect and group findings across all accounts. Enable all features for the organization. Designate an account in the organization as the delegated administrator account for Firewall Manager.
- **E.** Use Amazon Inspector to collect and group findings across all accounts. Designate an account in the organization as the delegated administrator account for Amazon Inspector.

**逐项解析**
- **A ❌ 错误**：SCP 只能限制权限，不能赋予管理员权限，也不存在“完整管理员权限的 SCP”；且附到管理账户无助于管理受邀账户。
- **B ✅ 正确（你的选择）**：受邀加入组织后在受邀账户创建 OrganizationAccountAccessRole，授权管理账户 AssumeRole，即获得对各账户的完整管理能力。
- **C ✅ 正确**：Security Hub 可跨账户集中收集、分组安全发现，并能在账户加入组织时自动检测/启用新账户，维持统一安全态势。
- **D ❌ 错误**：Firewall Manager 定位是跨账户部署防火墙/WAF/安全组等防护策略，不负责收集与分组安全发现。
- **E ❌ 错误（你的选择）**：错选。Amazon Inspector 只做工作负载漏洞扫描，结果有限，不能跨账户汇聚并分组各类安全发现形成整体安全态势，应使用 Security Hub。

**你为什么错**
- 你选了 **E**：错选。Amazon Inspector 只做工作负载漏洞扫描，结果有限，不能跨账户汇聚并分组各类安全发现形成整体安全态势，应使用 Security Hub。

**正确思路**：用 Organizations 邀请收购方独立账户加入组织，并在受邀账户创建 OrganizationAccountAccessRole 信任管理账户，实现集中管理；用 Security Hub 聚合所有账户的安全发现并自动纳入组织内新账户。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · WAF、Shield 与 Network Firewall（错 1 题）

#### Q8｜正确答案 A、C｜你的答案 D、E｜已标记｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 D**　GuardDuty 负责发现威胁。新建 ALB 或 API 时，它没有把 Web ACL 关联上去的策略动作。
> - **错选 E**　Config 托管规则可以报告资源缺少 Web ACL。E 仅配置检查规则，没有另外配置补救动作，新资源仍可能没有保护。
> - **漏选 A**　指定安全账户为 Firewall Manager 的委派管理员，是跨整个组织集中管理 WAF 策略的前提。
> - **漏选 C**　Firewall Manager 的 WAF 策略可自动把 Web ACL 关联到组织内新建的 ALB 与 API Gateway，从源头预防违规。

**题干**
A company’s security team requires that all external Application Load Balancers (ALBs) and Amazon API Gateway APIs are associated with AWS WAF web ACLs. The company has hundreds of AWS accounts, all of which are included in a single organization in AWS Organizations. The company has configured AWS Config for the organization. During an audit, the company finds some externally facing ALBs that are not associated with AWS WAF web ACLs.
Which combination of steps should a DevOps engineer take to prevent future violations? (Choose two.)

**选项文本**
- **A.** Delegate AWS Firewall Manager to a security account.
- **B.** Delegate Amazon GuardDuty to a security account.
- **C.** Create an AWS Firewall Manager policy to attach AWS WAF web ACLs to any newly created ALBs and API Gateway APIs.
- **D.** Create an Amazon GuardDuty policy to attach AWS WAF web ACLs to any newly created ALBs and API Gateway APIs.
- **E.** Configure an AWS Config managed rule to attach AWS WAF web ACLs to any newly created ALBs and API Gateway APIs.

**逐项解析**
- **A ✅ 正确**：指定安全账户为 Firewall Manager 的委派管理员，是跨整个组织集中管理 WAF 策略的前提。
- **B ❌ 错误**：GuardDuty 是威胁检测服务，既不是委派管理员对象，也没有 WAF 策略能力。
- **C ✅ 正确**：Firewall Manager 的 WAF 策略可自动把 Web ACL 关联到组织内新建的 ALB 与 API Gateway，从源头预防违规。
- **D ❌ 错误（你的选择）**：错选。GuardDuty 没有给资源附加 Web ACL 的策略机制，服务能力与需求不符。
- **E ❌ 错误（你的选择）**：错选。AWS Config 规则用于评估合规状态并标记不合规，不具备自动关联 WAF Web ACL 的修复动作，无法预防未来违规。

**你为什么错**
- 你选了 **D**：错选。GuardDuty 没有给资源附加 Web ACL 的策略机制，服务能力与需求不符。
- 你选了 **E**：错选。AWS Config 规则用于评估合规状态并标记不合规，不具备自动关联 WAF Web ACL 的修复动作，无法预防未来违规。

**正确思路**：Firewall Manager 需要先在组织内指定安全账户为委派管理员，再由 Firewall Manager 创建 WAF 策略，自动为新建的 ALB 和 API Gateway 关联 Web ACL，跨数百账户统一强制。

**错因分类（主因）**：A 概念/服务分工混淆

#### 06_安全与合规 · 审计与取证（错 1 题）

#### Q320｜正确答案 C｜你的答案 B｜错因：A 概念/服务分工混淆

> **作答复盘**
> - **错选 B**　IAM Access Analyzer 未使用访问分析给出的是未使用权限的发现，用于最小权限评估，并不统计最常用或最活跃的用户和角色。
> - **应选 C**　创建组织级 CloudTrail 轨迹，在 Athena 建带分区投影的表加载日志并查询，跨账户找出 top 用户与角色，无服务器即席查询，运维效率最高。

**题干**
A company has multiple AWS accounts in an organization in AWS Organizations that has all features enabled. The company’s DevOps administrator needs to improve security across all the company's AWS accounts. The administrator needs to identify the top users and roles in use across all accounts.
Which solution will meet these requirements with the MOST operational efficiency?

**选项文本**
- **A.** Create a new organization trail in AWS CloudTrail. Configure the trail to send log events to Amazon CloudWatch Logs. Create a CloudWatch Contributor Insights rule for the userIdentity.arn log field. View the results in CloudWatch Contributor Insights.
- **B.** Create an unused access analysis for the organization by using AWS Identity and Access Management Access Analyzer. Review the analyzer results and determine if each finding has the intended level of permissions required for the workload.
- **C.** Create a new organization trail in AWS CloudTrail. Create a table in Amazon Athena that uses partition projection. Load the Athena table with CloudTrail data. Query the Athena table to find the top users and roles.
- **D.** Generate a Service access report for each account by using Organizations. From the results, pull the last accessed date and last accessed by account fields to find the top users and roles.

**逐项解析**
- **A ❌ 错误**：错误。把组织级海量 CloudTrail 日志全部摄入 CloudWatch Logs 再跑 Contributor Insights 会带来较高日志费用，且按贡献者计数的能力有限，效率不及 Athena。
- **B ❌ 错误（你的选择）**：错误（你选的）。IAM Access Analyzer 未使用访问分析给出的是未使用权限的发现，用于最小权限评估，并不统计最常用或最活跃的用户和角色。
- **C ✅ 正确**：正确。创建组织级 CloudTrail 轨迹，在 Athena 建带分区投影的表加载日志并查询，跨账户找出 top 用户与角色，无服务器即席查询，运维效率最高。
- **D ❌ 错误**：错误。Organizations 的服务访问报告只到服务/账户级的最后访问日期，不提供用户或角色粒度的使用排行。

**你为什么错**
- 你选了 **B**：错误（你选的）。IAM Access Analyzer 未使用访问分析给出的是未使用权限的发现，用于最小权限评估，并不统计最常用或最活跃的用户和角色。

**正确思路**：组织级 CloudTrail 将日志集中写入 S3，用带分区投影的 Athena 表加载并查询 userIdentity 等字段，即可跨账户统计最活跃的用户和角色，无服务器、无需自建分析，运维效率最高。

**错因分类（主因）**：A 概念/服务分工混淆

---

*配套：`Part 4.1（高频错误复盘）`、`Part 3.7（AWS 设计背景与文档索引）`、`Part 2（冲刺计划）`、`archive/11_新增错题补充_2026-12-29.md（历史快照）`、主工作簿 `13_错题清单`。*

# Part 5 · 477 题完整状态与题库数据质量



---

## 六、477 题完整完成状态总表




| 练习位置 | 原题号 | 领域 | 考点 | 你的答案 | 正确答案 | 结果 | 已标记 |
|---:|---:|---|---|---|---|---|---|
| 1 | Q83 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | AD | ❌ 错误 |  |
| 2 | Q276 | 01_SDLC自动化 | CodePipeline 流水线编排 | BDE | ADE | ❌ 错误 |  |
| 3 | Q383 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 |  |
| 4 | Q272 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | BDF | ABC | ❌ 错误 |  |
| 5 | Q144 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | ✅ 正确 |  |
| 6 | Q217 | 05_事件响应 | Kinesis 事件流处理 | BDF | ABF | ❌ 错误 |  |
| 7 | Q233 | 06_安全与合规 | IAM 最小权限与角色设计 | AB | AE | ❌ 错误 |  |
| 8 | Q325 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | CD | CD | ✅ 正确 |  |
| 9 | Q33 | 06_安全与合规 | 补丁基线与 Patch Manager | A | A | ✅ 正确 | 是 |
| 10 | Q98 | 03_弹性云方案 | EC2 Auto Scaling | B | B | ✅ 正确 |  |
| 11 | Q237 | 05_事件响应 | EventBridge 事件驱动响应 | CEF | BCE | ❌ 错误 |  |
| 12 | Q248 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | A | A | ✅ 正确 |  |
| 13 | Q293 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | D | A | ❌ 错误 |  |
| 14 | Q372 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | A | A | ✅ 正确 |  |
| 15 | Q411 | 01_SDLC自动化 | CodePipeline 流水线编排 | A | A | ✅ 正确 |  |
| 16 | Q399 | 05_事件响应 | AWS Health 事件集成 | B | B | ✅ 正确 |  |
| 17 | Q436 | 05_事件响应 | 变更失败回滚 | A | A | ✅ 正确 |  |
| 18 | Q158 | 05_事件响应 | AWS Health 事件集成 | D | D | ✅ 正确 | 是 |
| 19 | Q238 | 06_安全与合规 | 漏洞扫描与 Inspector | DE | AE | ❌ 错误 |  |
| 20 | Q68 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | B | B | ✅ 正确 |  |
| 21 | Q306 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ACF | ACF | ✅ 正确 | 是 |
| 22 | Q122 | 06_安全与合规 | 跨账户访问与信任策略 | ADF | ADE | ❌ 错误 |  |
| 23 | Q329 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | ✅ 正确 |  |
| 24 | Q308 | 05_事件响应 | Config 规则自动修复 | C | A | ❌ 错误 |  |
| 25 | Q382 | 02_配置管理与IaC | CloudFormation StackSets | A | B | ❌ 错误 | 是 |
| 26 | Q353 | 05_事件响应 | Config 规则自动修复 | A | A | ✅ 正确 | 是 |
| 27 | Q35 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | D | A | ❌ 错误 | 是 |
| 28 | Q453 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | A | ✅ 正确 |  |
| 29 | Q333 | 06_安全与合规 | 补丁基线与 Patch Manager | D | A | ❌ 错误 | 是 |
| 30 | Q37 | 06_安全与合规 | 跨账户访问与信任策略 | BCE | BCE | ✅ 正确 |  |
| 31 | Q452 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | A | ❌ 错误 |  |
| 32 | Q349 | 04_监控与日志 | CloudWatch 异常检测 | D | A | ❌ 错误 |  |
| 33 | Q443 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BDE | BDE | ✅ 正确 |  |
| 34 | Q271 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | BE | AD | ❌ 错误 |  |
| 35 | Q13 | 05_事件响应 | Config 规则自动修复 | B | B | ✅ 正确 |  |
| 36 | Q121 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | BE | ❌ 错误 |  |
| 37 | Q120 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | A | ✅ 正确 |  |
| 38 | Q101 | 06_安全与合规 | Security Hub 多账户集中与自动化 | ACE | ACE | ✅ 正确 | 是 |
| 39 | Q357 | 05_事件响应 | 根因分析与故障定位 | D | A | ❌ 错误 | 是 |
| 40 | Q4 | 05_事件响应 | Config 规则自动修复 | A | B | ❌ 错误 | 是 |
| 41 | Q94 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | C | ❌ 错误 |  |
| 42 | Q331 | 06_安全与合规 | IAM 最小权限与角色设计 | B | A | ❌ 错误 |  |
| 43 | Q99 | 06_安全与合规 | 策略即代码与持续合规 | D | D | ✅ 正确 | 是 |
| 44 | Q174 | 06_安全与合规 | IAM 最小权限与角色设计 | A | C | ❌ 错误 | 是 |
| 45 | Q108 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | B | B | ✅ 正确 |  |
| 46 | Q424 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | B | B | ✅ 正确 | 是 |
| 47 | Q345 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | ✅ 正确 |  |
| 48 | Q131 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | D | A | ❌ 错误 |  |
| 49 | Q202 | 03_弹性云方案 | 多可用区与多区域架构 | B | B | ✅ 正确 | 是 |
| 50 | Q132 | 06_安全与合规 | IAM Identity Center 与身份联合 | A | A | ✅ 正确 | 是 |
| 51 | Q279 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | B | ✅ 正确 | 是 |
| 52 | Q190 | 06_安全与合规 | IAM 最小权限与角色设计 | CD | ADE | ❌ 错误 | 是 |
| 53 | Q323 | 06_安全与合规 | 漏洞扫描与 Inspector | AB | AB | ✅ 正确 |  |
| 54 | Q211 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | BDF | ACE | ❌ 错误 | 是 |
| 55 | Q282 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | AB | AD | ❌ 错误 |  |
| 56 | Q205 | 06_安全与合规 | S3 数据保护与公开访问控制 | A | D | ❌ 错误 |  |
| 57 | Q474 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 | 是 |
| 58 | Q146 | 04_监控与日志 | CloudWatch 异常检测 | A | B | ❌ 错误 |  |
| 59 | Q254 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | ✅ 正确 |  |
| 60 | Q212 | 05_事件响应 | EventBridge 事件驱动响应 | C | C | ✅ 正确 | 是 |
| 61 | Q480 | 05_事件响应 | 安全事件响应 | D | C | ❌ 错误 | 是 |
| 62 | Q330 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | ✅ 正确 |  |
| 63 | Q338 | 01_SDLC自动化 | ECS 部署控制器与断路器 | AD | AD | ✅ 正确 |  |
| 64 | Q133 | 06_安全与合规 | 策略即代码与持续合规 | A | C | ❌ 错误 |  |
| 65 | Q166 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | BC | ✅ 正确 |  |
| 66 | Q284 | 03_弹性云方案 | SQS 与 SNS 队列背压 | B | B | ✅ 正确 |  |
| 67 | Q184 | 06_安全与合规 | IAM 最小权限与角色设计 | BC | AB | ❌ 错误 |  |
| 68 | Q289 | 04_监控与日志 | CloudTrail 与组织跟踪 | C | B | ❌ 错误 |  |
| 69 | Q84 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | C | C | ✅ 正确 |  |
| 70 | Q27 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | D | D | ✅ 正确 |  |
| 71 | Q29 | 06_安全与合规 | 跨账户访问与信任策略 | BEF | BDE | ❌ 错误 |  |
| 72 | Q66 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | ❌ 错误 | 是 |
| 73 | Q434 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | C | ❌ 错误 |  |
| 74 | Q123 | 05_事件响应 | AWS Health 事件集成 | D | B | ❌ 错误 |  |
| 75 | Q442 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | B | B | ✅ 正确 |  |
| 76 | Q356 | 06_安全与合规 | IAM 最小权限与角色设计 | A | D | ❌ 错误 |  |
| 77 | Q219 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ACD | ADF | ❌ 错误 |  |
| 78 | Q8 | 06_安全与合规 | WAF、Shield 与 Network Firewall | DE | AC | ❌ 错误 | 是 |
| 79 | Q163 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | ACE | BCF | ❌ 错误 |  |
| 80 | Q285 | 03_弹性云方案 | Route 53 路由策略与区域切换 | C | C | ✅ 正确 |  |
| 81 | Q465 | 03_弹性云方案 | 无服务器弹性与异步调用 | CEF | CDF | ❌ 错误 |  |
| 82 | Q319 | 06_安全与合规 | IAM 最小权限与角色设计 | D | B | ❌ 错误 | 是 |
| 83 | Q298 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ADF | BCE | ❌ 错误 |  |
| 84 | Q457 | 01_SDLC自动化 | 流水线自动化测试分层 | A | A | ✅ 正确 |  |
| 85 | Q317 | 05_事件响应 | ECS 与 EKS 故障排查 | B | B | ✅ 正确 | 是 |
| 86 | Q220 | 05_事件响应 | 安全事件响应 | AE | AE | ✅ 正确 | 是 |
| 87 | Q19 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | D | ❌ 错误 |  |
| 88 | Q26 | 06_安全与合规 | IAM 最小权限与角色设计 | D | A | ❌ 错误 | 是 |
| 89 | Q358 | 06_安全与合规 | IAM 最小权限与角色设计 | AB | AB | ✅ 正确 | 是 |
| 90 | Q207 | 02_配置管理与IaC | 配置漂移检测与治理 | D | D | ✅ 正确 | 是 |
| 91 | Q10 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | C | ❌ 错误 |  |
| 92 | Q78 | 03_弹性云方案 | Route 53 路由策略与区域切换 | D | D | ✅ 正确 |  |
| 93 | Q340 | 06_安全与合规 | WAF、Shield 与 Network Firewall | D | D | ✅ 正确 | 是 |
| 94 | Q322 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | ACE | CEF | ❌ 错误 | 是 |
| 95 | Q470 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | C | ❌ 错误 |  |
| 96 | Q376 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | A | D | ❌ 错误 |  |
| 97 | Q194 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 | 是 |
| 98 | Q17 | 05_事件响应 | EventBridge 事件驱动响应 | C | C | ✅ 正确 |  |
| 99 | Q74 | 06_安全与合规 | S3 数据保护与公开访问控制 | C | D | ❌ 错误 | 是 |
| 100 | Q236 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | B | ✅ 正确 | 是 |
| 101 | Q342 | 06_安全与合规 | 流水线供应链安全 | D | D | ✅ 正确 |  |
| 102 | Q63 | 02_配置管理与IaC | CloudFormation StackSets | C | B | ❌ 错误 |  |
| 103 | Q266 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | C | D | ❌ 错误 | 是 |
| 104 | Q186 | 06_安全与合规 | IAM Access Analyzer 访问分析 | D | A | ❌ 错误 |  |
| 105 | Q221 | 06_安全与合规 | IAM 最小权限与角色设计 | D | C | ❌ 错误 |  |
| 106 | Q396 | 05_事件响应 | ECS 与 EKS 故障排查 | D | A | ❌ 错误 |  |
| 107 | Q246 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | B | ✅ 正确 | 是 |
| 108 | Q262 | 01_SDLC自动化 | CodeArtifact 制品仓库 | CDE | BCD | ❌ 错误 |  |
| 109 | Q429 | 01_SDLC自动化 | CodePipeline 流水线编排 | D | D | ✅ 正确 |  |
| 110 | Q195 | 04_监控与日志 | CloudWatch 指标与维度 | ADE | ADF | ❌ 错误 |  |
| 111 | Q309 | 05_事件响应 | Run Command 与 Session Manager | B | B | ✅ 正确 |  |
| 112 | Q447 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | C | D | ❌ 错误 |  |
| 113 | Q348 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | C | C | ✅ 正确 |  |
| 114 | Q20 | 05_事件响应 | AWS Health 事件集成 | A | A | ✅ 正确 |  |
| 115 | Q475 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | ✅ 正确 |  |
| 116 | Q96 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | ✅ 正确 |  |
| 117 | Q255 | 03_弹性云方案 | 数据库故障转移与切换演练 | BE | BD | ❌ 错误 |  |
| 118 | Q451 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | AD | AD | ✅ 正确 |  |
| 119 | Q270 | 06_安全与合规 | IAM Identity Center 与身份联合 | BCF | ADF | ❌ 错误 |  |
| 120 | Q312 | 06_安全与合规 | 漏洞扫描与 Inspector | B | A | ❌ 错误 |  |
| 121 | Q225 | 06_安全与合规 | IAM 最小权限与角色设计 | CE | AB | ❌ 错误 |  |
| 122 | Q115 | 03_弹性云方案 | EC2 Auto Scaling | D | D | ✅ 正确 |  |
| 123 | Q393 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | ✅ 正确 |  |
| 124 | Q210 | 04_监控与日志 | CloudWatch 代理与自定义指标 | AD | AD | ✅ 正确 |  |
| 125 | Q471 | 05_事件响应 | EventBridge 事件驱动响应 | C | A | ❌ 错误 |  |
| 126 | Q203 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | C | C | ✅ 正确 |  |
| 127 | Q87 | 06_安全与合规 | IAM 最小权限与角色设计 | BD | BD | ✅ 正确 |  |
| 128 | Q67 | 06_安全与合规 | 策略即代码与持续合规 | AE | AE | ✅ 正确 |  |
| 129 | Q152 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | B | D | ❌ 错误 |  |
| 130 | Q391 | 06_安全与合规 | IAM 最小权限与角色设计 | C | A | ❌ 错误 |  |
| 131 | Q408 | 04_监控与日志 | X-Ray 与 OpenTelemetry | A | A | ✅ 正确 |  |
| 132 | Q386 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | B | ✅ 正确 |  |
| 133 | Q160 | 06_安全与合规 | IAM 最小权限与角色设计 | BE | BE | ✅ 正确 |  |
| 134 | Q444 | 01_SDLC自动化 | ECS 部署控制器与断路器 | B | B | ✅ 正确 |  |
| 135 | Q151 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | D | D | ✅ 正确 |  |
| 136 | Q38 | 03_弹性云方案 | SQS 与 SNS 队列背压 | C | C | ✅ 正确 |  |
| 137 | Q214 | 03_弹性云方案 | CloudFront 源组故障转移 | B | B | ✅ 正确 | 是 |
| 138 | Q36 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ADE | ADE | ✅ 正确 |  |
| 139 | Q3 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | ✅ 正确 | 是 |
| 140 | Q199 | 01_SDLC自动化 | CodeArtifact 制品仓库 | BD | BD | ✅ 正确 | 是 |
| 141 | Q162 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | A | B | ❌ 错误 | 是 |
| 142 | Q397 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | D | ❌ 错误 |  |
| 143 | Q460 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | ✅ 正确 | 是 |
| 144 | Q61 | 06_安全与合规 | IAM 最小权限与角色设计 | C | D | ❌ 错误 |  |
| 145 | Q18 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | D | ✅ 正确 |  |
| 146 | Q104 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | ✅ 正确 | 是 |
| 147 | Q14 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | A | A | ✅ 正确 |  |
| 148 | Q302 | 06_安全与合规 | IAM 最小权限与角色设计 | D | B | ❌ 错误 |  |
| 149 | Q77 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | C | ❌ 错误 |  |
| 150 | Q111 | 02_配置管理与IaC | 变更集与嵌套栈 | D | D | ✅ 正确 |  |
| 151 | Q253 | 06_安全与合规 | 策略即代码与持续合规 | D | D | ✅ 正确 | 是 |
| 152 | Q307 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | D | D | ✅ 正确 | 是 |
| 153 | Q256 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | BE | CE | ❌ 错误 |  |
| 154 | Q410 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | A | ❌ 错误 |  |
| 155 | Q413 | 06_安全与合规 | IAM 最小权限与角色设计 | ADF | ABC | ❌ 错误 |  |
| 156 | Q49 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | C | C | ✅ 正确 |  |
| 157 | Q258 | 05_事件响应 | Run Command 与 Session Manager | C | C | ✅ 正确 | 是 |
| 158 | Q79 | 05_事件响应 | 告警到工单与聊天自动化 | A | B | ❌ 错误 |  |
| 159 | Q114 | 05_事件响应 | Config 规则自动修复 | B | B | ✅ 正确 |  |
| 160 | Q478 | 04_监控与日志 | 实时日志处理管道 | ADE | BDF | ❌ 错误 |  |
| 161 | Q172 | 06_安全与合规 | KMS 与 ACM 加密管理 | AE | AE | ✅ 正确 | 是 |
| 162 | Q274 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | B | ❌ 错误 |  |
| 163 | Q390 | 01_SDLC自动化 | CodeArtifact 制品仓库 | A | B | ❌ 错误 |  |
| 164 | Q374 | 01_SDLC自动化 | CodeArtifact 制品仓库 | C | A | ❌ 错误 |  |
| 165 | Q169 | 06_安全与合规 | Macie 敏感数据发现 | AE | AD | ❌ 错误 |  |
| 166 | Q142 | 02_配置管理与IaC | CloudFormation StackSets | C | C | ✅ 正确 |  |
| 167 | Q263 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | B | ✅ 正确 | 是 |
| 168 | Q240 | 03_弹性云方案 | 多可用区与多区域架构 | C | C | ✅ 正确 |  |
| 169 | Q414 | 05_事件响应 | 自愈与故障转移 | A | C | ❌ 错误 |  |
| 170 | Q204 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | A | ❌ 错误 | 是 |
| 171 | Q430 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 |  |
| 172 | Q52 | 06_安全与合规 | 策略即代码与持续合规 | A | B | ❌ 错误 |  |
| 173 | Q332 | 05_事件响应 | ECS 与 EKS 故障排查 | D | B | ❌ 错误 |  |
| 174 | Q155 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | B | ❌ 错误 |  |
| 175 | Q446 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | B | B | ✅ 正确 | 是 |
| 176 | Q12 | 03_弹性云方案 | 无服务器弹性与异步调用 | AD | AD | ✅ 正确 |  |
| 177 | Q404 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | ACF | ABC | ❌ 错误 |  |
| 178 | Q327 | 01_SDLC自动化 | CodePipeline 流水线编排 | BD | BD | ✅ 正确 |  |
| 179 | Q400 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | CEF | ACE | ❌ 错误 |  |
| 180 | Q90 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | A | ❌ 错误 |  |
| 181 | Q89 | 06_安全与合规 | S3 数据保护与公开访问控制 | BD | BD | ✅ 正确 | 是 |
| 182 | Q213 | 03_弹性云方案 | S3 跨区域复制与多区域接入点 | A | D | ❌ 错误 |  |
| 183 | Q257 | 06_安全与合规 | 漏洞扫描与 Inspector | A | A | ✅ 正确 | 是 |
| 184 | Q218 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 |  |
| 185 | Q168 | 03_弹性云方案 | 无服务器弹性与异步调用 | D | C | ❌ 错误 | 是 |
| 186 | Q47 | 06_安全与合规 | 补丁基线与 Patch Manager | ACF | ABF | ❌ 错误 |  |
| 187 | Q247 | 06_安全与合规 | 跨账户访问与信任策略 | B | A | ❌ 错误 |  |
| 188 | Q46 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | B | D | ❌ 错误 |  |
| 189 | Q281 | 04_监控与日志 | 集中日志与跨账户归档 | D | D | ✅ 正确 |  |
| 190 | Q464 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | D | B | ❌ 错误 |  |
| 191 | Q235 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | D | B | ❌ 错误 |  |
| 192 | Q437 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BC | BC | ✅ 正确 | 是 |
| 193 | Q468 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | A | ❌ 错误 |  |
| 194 | Q198 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | ✅ 正确 |  |
| 195 | Q405 | 01_SDLC自动化 | 流水线自动化测试分层 | A | A | ✅ 正确 | 是 |
| 196 | Q118 | 06_安全与合规 | 补丁基线与 Patch Manager | CDE | CEF | ❌ 错误 |  |
| 197 | Q441 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | A | ✅ 正确 | 是 |
| 198 | Q359 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | D | A | ❌ 错误 |  |
| 199 | Q62 | 04_监控与日志 | 实时日志处理管道 | C | D | ❌ 错误 |  |
| 200 | Q367 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | ✅ 正确 | 是 |
| 201 | Q315 | 01_SDLC自动化 | 流水线自动化测试分层 | B | B | ✅ 正确 |  |
| 202 | Q250 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | C | ❌ 错误 | 是 |
| 203 | Q275 | 04_监控与日志 | 实时日志处理管道 | D | D | ✅ 正确 |  |
| 204 | Q31 | 04_监控与日志 | 实时日志处理管道 | A | A | ✅ 正确 |  |
| 205 | Q150 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | C | ✅ 正确 |  |
| 206 | Q469 | 05_事件响应 | 安全事件响应 | A | A | ✅ 正确 | 是 |
| 207 | Q352 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | C | ✅ 正确 | 是 |
| 208 | Q401 | 04_监控与日志 | X-Ray 与 OpenTelemetry | B | B | ✅ 正确 |  |
| 209 | Q76 | 06_安全与合规 | S3 数据保护与公开访问控制 | B | D | ❌ 错误 |  |
| 210 | Q192 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | B | ✅ 正确 |  |
| 211 | Q58 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | AE | AD | ❌ 错误 |  |
| 212 | Q273 | 02_配置管理与IaC | IaC 测试与合规校验 | AD | AD | ✅ 正确 |  |
| 213 | Q419 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | C | C | ✅ 正确 | 是 |
| 214 | Q65 | 03_弹性云方案 | 多可用区与多区域架构 | CDF | CDF | ✅ 正确 |  |
| 215 | Q148 | 05_事件响应 | Kinesis 事件流处理 | B | B | ✅ 正确 |  |
| 216 | Q170 | 06_安全与合规 | Security Hub 多账户集中与自动化 | BE | BC | ❌ 错误 |  |
| 217 | Q159 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | A | ❌ 错误 |  |
| 218 | Q448 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | B | B | ✅ 正确 |  |
| 219 | Q450 | 06_安全与合规 | Macie 敏感数据发现 | B | B | ✅ 正确 | 是 |
| 220 | Q232 | 06_安全与合规 | 漏洞扫描与 Inspector | BD | BD | ✅ 正确 |  |
| 221 | Q157 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | BE | AE | ❌ 错误 |  |
| 222 | Q81 | 04_监控与日志 | 日志保留导出与成本优化 | BD | BD | ✅ 正确 |  |
| 223 | Q283 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | C | C | ✅ 正确 | 是 |
| 224 | Q239 | 06_安全与合规 | KMS 与 ACM 加密管理 | A | B | ❌ 错误 |  |
| 225 | Q228 | 05_事件响应 | Config 规则自动修复 | C | A | ❌ 错误 |  |
| 226 | Q191 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | D | A | ❌ 错误 |  |
| 227 | Q427 | 02_配置管理与IaC | CloudFormation 模板与栈 | A | A | ✅ 正确 |  |
| 228 | Q288 | 04_监控与日志 | CloudWatch 告警与复合告警 | A | B | ❌ 错误 | 是 |
| 229 | Q106 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | ❌ 错误 |  |
| 230 | Q463 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | BEF | ADF | ❌ 错误 |  |
| 231 | Q454 | 05_事件响应 | ECS 与 EKS 故障排查 | A | A | ✅ 正确 | 是 |
| 232 | Q472 | 03_弹性云方案 | 缓存与 CDN 加速 | B | B | ✅ 正确 |  |
| 233 | Q234 | 04_监控与日志 | SLI SLO 与业务指标监控 | B | B | ✅ 正确 |  |
| 234 | Q316 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | ✅ 正确 |  |
| 235 | Q406 | 04_监控与日志 | 日志保留导出与成本优化 | D | D | ✅ 正确 |  |
| 236 | Q125 | 06_安全与合规 | 跨账户访问与信任策略 | C | A | ❌ 错误 |  |
| 237 | Q39 | 02_配置管理与IaC | Service Catalog 自助交付 | C | D | ❌ 错误 |  |
| 238 | Q350 | 03_弹性云方案 | 缓存与 CDN 加速 | B | B | ✅ 正确 | 是 |
| 239 | Q230 | 04_监控与日志 | CloudTrail 与组织跟踪 | ACF | CEF | ❌ 错误 |  |
| 240 | Q479 | 04_监控与日志 | 日志保留导出与成本优化 | A | C | ❌ 错误 |  |
| 241 | Q103 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | ✅ 正确 |  |
| 242 | Q300 | 04_监控与日志 | CloudWatch 代理与自定义指标 | A | C | ❌ 错误 |  |
| 243 | Q141 | 04_监控与日志 | CloudWatch 告警与复合告警 | D | B | ❌ 错误 |  |
| 244 | Q182 | 05_事件响应 | Trusted Advisor 与服务配额监控 | C | B | ❌ 错误 |  |
| 245 | Q154 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | B | B | ✅ 正确 |  |
| 246 | Q292 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | ✅ 正确 |  |
| 247 | Q147 | 06_安全与合规 | 跨账户访问与信任策略 | C | C | ✅ 正确 |  |
| 248 | Q364 | 01_SDLC自动化 | 流水线自动化测试分层 | A | D | ❌ 错误 |  |
| 249 | Q387 | 03_弹性云方案 | 多可用区与多区域架构 | ACE | ACE | ✅ 正确 |  |
| 250 | Q438 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | ✅ 正确 |  |
| 251 | Q440 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | D | D | ✅ 正确 |  |
| 252 | Q23 | 01_SDLC自动化 | CodePipeline 流水线编排 | CE | CE | ✅ 正确 | 是 |
| 253 | Q16 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | B | A | ❌ 错误 |  |
| 254 | Q388 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 |  |
| 255 | Q421 | 03_弹性云方案 | 缓存与 CDN 加速 | A | B | ❌ 错误 |  |
| 256 | Q305 | 05_事件响应 | EventBridge 事件驱动响应 | B | C | ❌ 错误 |  |
| 257 | Q416 | 04_监控与日志 | 健康检查与合成监控 | D | D | ✅ 正确 |  |
| 258 | Q69 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | B | ❌ 错误 |  |
| 259 | Q43 | 04_监控与日志 | X-Ray 与 OpenTelemetry | CE | AC | ❌ 错误 |  |
| 260 | Q432 | 05_事件响应 | 安全事件响应 | AE | BE | ❌ 错误 |  |
| 261 | Q156 | 01_SDLC自动化 | Git 分支策略与 Trunk-based 开发 | A | A | ✅ 正确 |  |
| 262 | Q112 | 02_配置管理与IaC | UpdatePolicy 与 Auto Scaling 组更新 | D | A | ❌ 错误 |  |
| 263 | Q80 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | C | D | ❌ 错误 |  |
| 264 | Q375 | 03_弹性云方案 | 故障隔离与混沌工程 | A | C | ❌ 错误 |  |
| 265 | Q341 | 04_监控与日志 | CloudWatch 指标流 | D | A | ❌ 错误 |  |
| 266 | Q355 | 04_监控与日志 | 日志加密与敏感数据保护 | A | A | ✅ 正确 |  |
| 267 | Q243 | 04_监控与日志 | 跨账户可观测性与仪表盘 | ACE | ACE | ✅ 正确 |  |
| 268 | Q73 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | C | A | ❌ 错误 |  |
| 269 | Q265 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | C | D | ❌ 错误 |  |
| 270 | Q433 | 06_安全与合规 | Secrets Manager 凭证轮换 | A | D | ❌ 错误 |  |
| 271 | Q15 | 06_安全与合规 | 安全组与网络 ACL 设计 | C | C | ✅ 正确 |  |
| 272 | Q320 | 06_安全与合规 | 审计与取证 | B | C | ❌ 错误 |  |
| 273 | Q260 | 02_配置管理与IaC | 变更集与嵌套栈 | A | A | ✅ 正确 |  |
| 274 | Q222 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | C | B | ❌ 错误 |  |
| 275 | Q153 | 06_安全与合规 | 策略即代码与持续合规 | C | B | ❌ 错误 |  |
| 276 | Q209 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 |  |
| 277 | Q268 | 04_监控与日志 | 容器可观测性与托管 Prometheus | ACF | ACE | ❌ 错误 |  |
| 278 | Q251 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | A | ❌ 错误 |  |
| 279 | Q102 | 05_事件响应 | 安全事件响应 | D | A | ❌ 错误 |  |
| 280 | Q310 | 01_SDLC自动化 | CodePipeline 流水线编排 | DE | CE | ❌ 错误 |  |
| 281 | Q365 | 03_弹性云方案 | 数据库故障转移与切换演练 | C | D | ❌ 错误 |  |
| 282 | Q277 | 03_弹性云方案 | 多可用区与多区域架构 | BDE | BDE | ✅ 正确 |  |
| 283 | Q223 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | ❌ 错误 |  |
| 284 | Q206 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | A | B | ❌ 错误 |  |
| 285 | Q126 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | B | ✅ 正确 |  |
| 286 | Q244 | 05_事件响应 | ECS 与 EKS 故障排查 | BCE | BCE | ✅ 正确 |  |
| 287 | Q343 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | D | ✅ 正确 | 是 |
| 288 | Q165 | 05_事件响应 | Auto Scaling 活动与生命周期排查 | BDE | ABE | ❌ 错误 |  |
| 289 | Q24 | 05_事件响应 | 自愈与故障转移 | D | B | ❌ 错误 |  |
| 290 | Q6 | 06_安全与合规 | KMS 与 ACM 加密管理 | ACF | ADF | ❌ 错误 |  |
| 291 | Q384 | 06_安全与合规 | Macie 敏感数据发现 | A | A | ✅ 正确 |  |
| 292 | Q143 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | ✅ 正确 |  |
| 293 | Q252 | 06_安全与合规 | 漏洞扫描与 Inspector | BD | BD | ✅ 正确 |  |
| 294 | Q425 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | B | B | ✅ 正确 |  |
| 295 | Q314 | 05_事件响应 | AWS Health 事件集成 | A | A | ✅ 正确 |  |
| 296 | Q138 | 06_安全与合规 | KMS 与 ACM 加密管理 | AD | BD | ❌ 错误 |  |
| 297 | Q136 | 01_SDLC自动化 | 流水线自动化测试分层 | D | A | ❌ 错误 |  |
| 298 | Q347 | 02_配置管理与IaC | 配置漂移检测与治理 | A | A | ✅ 正确 |  |
| 299 | Q176 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 |  |
| 300 | Q2 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | C | C | ✅ 正确 |  |
| 301 | Q179 | 01_SDLC自动化 | Elastic Beanstalk 部署策略 | BCF | BCE | ❌ 错误 |  |
| 302 | Q9 | 06_安全与合规 | 策略即代码与持续合规 | B | C | ❌ 错误 | 是 |
| 303 | Q197 | 06_安全与合规 | IAM Identity Center 与身份联合 | ACE | BDE | ❌ 错误 |  |
| 304 | Q60 | 06_安全与合规 | 审计与取证 | B | B | ✅ 正确 |  |
| 305 | Q361 | 01_SDLC自动化 | CodeArtifact 制品仓库 | D | A | ❌ 错误 |  |
| 306 | Q75 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | B | B | ✅ 正确 |  |
| 307 | Q261 | 06_安全与合规 | IAM 最小权限与角色设计 | D | D | ✅ 正确 | 是 |
| 308 | Q420 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | A | A | ✅ 正确 |  |
| 309 | Q379 | 01_SDLC自动化 | 流水线自动化测试分层 | C | C | ✅ 正确 |  |
| 310 | Q458 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | C | D | ❌ 错误 |  |
| 311 | Q407 | 04_监控与日志 | CloudTrail 与组织跟踪 | C | C | ✅ 正确 |  |
| 312 | Q189 | 05_事件响应 | Config 规则自动修复 | C | C | ✅ 正确 |  |
| 313 | Q167 | 05_事件响应 | EventBridge 事件驱动响应 | A | A | ✅ 正确 | 是 |
| 314 | Q180 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | CE | ❌ 错误 |  |
| 315 | Q72 | 01_SDLC自动化 | CodePipeline 流水线编排 | B | B | ✅ 正确 |  |
| 316 | Q88 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | B | A | ❌ 错误 |  |
| 317 | Q328 | 03_弹性云方案 | 缓存与 CDN 加速 | D | D | ✅ 正确 |  |
| 318 | Q477 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | A | ❌ 错误 |  |
| 319 | Q335 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | B | B | ✅ 正确 |  |
| 320 | Q360 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | D | ✅ 正确 | 是 |
| 321 | Q311 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | B | B | ✅ 正确 | 是 |
| 322 | Q227 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | ✅ 正确 |  |
| 323 | Q117 | 04_监控与日志 | 日志保留导出与成本优化 | BCE | BCE | ✅ 正确 |  |
| 324 | Q417 | 04_监控与日志 | 集中日志与跨账户归档 | D | A | ❌ 错误 |  |
| 325 | Q371 | 04_监控与日志 | 日志保留导出与成本优化 | B | A | ❌ 错误 |  |
| 326 | Q461 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | AD | AB | ❌ 错误 |  |
| 327 | Q51 | 02_配置管理与IaC | 变更集与嵌套栈 | B | C | ❌ 错误 |  |
| 328 | Q57 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 |  |
| 329 | Q402 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | ❌ 错误 |  |
| 330 | Q134 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 |  |
| 331 | Q324 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | A | A | ✅ 正确 |  |
| 332 | Q422 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | D | D | ✅ 正确 |  |
| 333 | Q59 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | C | C | ✅ 正确 |  |
| 334 | Q201 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | BE | BCE | ❌ 错误 |  |
| 335 | Q245 | 06_安全与合规 | 跨账户访问与信任策略 | AD | BD | ❌ 错误 |  |
| 336 | Q295 | 05_事件响应 | Config 规则自动修复 | B | B | ✅ 正确 |  |
| 337 | Q105 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | C | B | ❌ 错误 |  |
| 338 | Q185 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | ✅ 正确 |  |
| 339 | Q56 | 01_SDLC自动化 | 跨账户流水线与审批门禁 | AE | AE | ✅ 正确 |  |
| 340 | Q183 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | B | B | ✅ 正确 | 是 |
| 341 | Q85 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | ✅ 正确 |  |
| 342 | Q127 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | BE | CD | ❌ 错误 |  |
| 343 | Q354 | 04_监控与日志 | CloudTrail 与组织跟踪 | D | A | ❌ 错误 |  |
| 344 | Q193 | 06_安全与合规 | 策略即代码与持续合规 | C | C | ✅ 正确 |  |
| 345 | Q28 | 03_弹性云方案 | EC2 Auto Scaling | C | D | ❌ 错误 |  |
| 346 | Q415 | 06_安全与合规 | 补丁基线与 Patch Manager | A | A | ✅ 正确 |  |
| 347 | Q431 | 05_事件响应 | ECS 与 EKS 故障排查 | A | C | ❌ 错误 |  |
| 348 | Q161 | 05_事件响应 | 安全事件响应 | A | A | ✅ 正确 |  |
| 349 | Q337 | 05_事件响应 | Lambda 与 Step Functions 修复编排 | D | AD | ❌ 错误 |  |
| 350 | Q267 | 03_弹性云方案 | EC2 Auto Scaling | CD | BD | ❌ 错误 |  |
| 351 | Q462 | 03_弹性云方案 | 缓存与 CDN 加速 | A | D | ❌ 错误 |  |
| 352 | Q55 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | A | A | ✅ 正确 |  |
| 353 | Q280 | 06_安全与合规 | IAM 最小权限与角色设计 | B | B | ✅ 正确 |  |
| 354 | Q380 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | C | C | ✅ 正确 |  |
| 355 | Q394 | 05_事件响应 | 根因分析与故障定位 | AC | AB | ❌ 错误 |  |
| 356 | Q423 | 05_事件响应 | 安全事件响应 | B | B | ✅ 正确 |  |
| 357 | Q32 | 04_监控与日志 | 实时日志处理管道 | BDF | BDF | ✅ 正确 |  |
| 358 | Q140 | 01_SDLC自动化 | CodePipeline 流水线编排 | C | A | ❌ 错误 |  |
| 359 | Q426 | 04_监控与日志 | CloudWatch 代理与自定义指标 | D | A | ❌ 错误 |  |
| 360 | Q455 | 01_SDLC自动化 | ECS 部署控制器与断路器 | D | C | ❌ 错误 |  |
| 361 | Q91 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | A | A | ✅ 正确 |  |
| 362 | Q259 | 06_安全与合规 | IAM 最小权限与角色设计 | ACE | ADF | ❌ 错误 |  |
| 363 | Q428 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | A | ❌ 错误 |  |
| 364 | Q30 | 06_安全与合规 | 策略即代码与持续合规 | C | C | ✅ 正确 |  |
| 365 | Q299 | 01_SDLC自动化 | 流水线自动化测试分层 | B | A | ❌ 错误 |  |
| 366 | Q418 | 02_配置管理与IaC | Parameter Store 与 Secrets Manager | ABE | AEF | ❌ 错误 |  |
| 367 | Q34 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | C | C | ✅ 正确 |  |
| 368 | Q445 | 04_监控与日志 | 集中日志与跨账户归档 | C | D | ❌ 错误 |  |
| 369 | Q95 | 01_SDLC自动化 | 基础设施变更流水线与回滚 | D | B | ❌ 错误 |  |
| 370 | Q241 | 06_安全与合规 | Macie 敏感数据发现 | BE | AD | ❌ 错误 |  |
| 371 | Q378 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | B | ❌ 错误 |  |
| 372 | Q326 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | ✅ 正确 | 是 |
| 373 | Q45 | 05_事件响应 | 自愈与故障转移 | D | C | ❌ 错误 |  |
| 374 | Q403 | 02_配置管理与IaC | AWS CDK 与 CDK Pipelines | C | B | ❌ 错误 |  |
| 375 | Q473 | 05_事件响应 | ECS 与 EKS 故障排查 | CD | CE | ❌ 错误 |  |
| 376 | Q466 | 05_事件响应 | Run Command 与 Session Manager | C | D | ❌ 错误 |  |
| 377 | Q296 | 06_安全与合规 | IAM Identity Center 与身份联合 | BCF | ADF | ❌ 错误 |  |
| 378 | Q385 | 03_弹性云方案 | 数据库故障转移与切换演练 | A | A | ✅ 正确 |  |
| 379 | Q53 | 06_安全与合规 | 漏洞扫描与 Inspector | ACD | ABE | ❌ 错误 |  |
| 380 | Q188 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | D | D | ✅ 正确 |  |
| 381 | Q82 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | BCF | BCF | ✅ 正确 |  |
| 382 | Q297 | 03_弹性云方案 | 数据库故障转移与切换演练 | D | C | ❌ 错误 |  |
| 383 | Q459 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | D | B | ❌ 错误 |  |
| 384 | Q124 | 05_事件响应 | 告警到工单与聊天自动化 | B | B | ✅ 正确 |  |
| 385 | Q100 | 05_事件响应 | Kinesis 事件流处理 | B | B | ✅ 正确 |  |
| 386 | Q412 | 04_监控与日志 | 容器可观测性与托管 Prometheus | B | B | ✅ 正确 | 是 |
| 387 | Q226 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | B | C | ❌ 错误 |  |
| 388 | Q97 | 06_安全与合规 | 漏洞扫描与 Inspector | D | D | ✅ 正确 |  |
| 389 | Q116 | 01_SDLC自动化 | 蓝绿金丝雀滚动与全量部署 | A | A | ✅ 正确 |  |
| 390 | Q318 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | CDF | CDE | ❌ 错误 |  |
| 391 | Q177 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | A | ✅ 正确 | 是 |
| 392 | Q149 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | C | C | ✅ 正确 |  |
| 393 | Q363 | 05_事件响应 | Config 规则自动修复 | A | A | ✅ 正确 |  |
| 394 | Q249 | 05_事件响应 | EventBridge 事件驱动响应 | D | A | ❌ 错误 |  |
| 395 | Q50 | 03_弹性云方案 | Route 53 路由策略与区域切换 | A | B | ❌ 错误 |  |
| 396 | Q139 | 03_弹性云方案 | SQS 与 SNS 队列背压 | CD | CD | ✅ 正确 |  |
| 397 | Q54 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | C | ❌ 错误 |  |
| 398 | Q21 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | D | ✅ 正确 |  |
| 399 | Q389 | 02_配置管理与IaC | CloudFormation StackSets | D | A | ❌ 错误 |  |
| 400 | Q130 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | A | A | ✅ 正确 |  |
| 401 | Q181 | 02_配置管理与IaC | Service Catalog 自助交付 | A | C | ❌ 错误 |  |
| 402 | Q137 | 06_安全与合规 | WAF、Shield 与 Network Firewall | C | C | ✅ 正确 |  |
| 403 | Q22 | 02_配置管理与IaC | CloudFormation 自定义资源、宏与模块 | B | B | ✅ 正确 |  |
| 404 | Q366 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | ABD | ACE | ❌ 错误 |  |
| 405 | Q339 | 06_安全与合规 | 策略即代码与持续合规 | C | C | ✅ 正确 |  |
| 406 | Q128 | 01_SDLC自动化 | CodeDeploy 部署与生命周期钩子 | BDE | BDE | ✅ 正确 |  |
| 407 | Q48 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | D | ❌ 错误 |  |
| 408 | Q92 | 05_事件响应 | EventBridge 事件驱动响应 | C | A | ❌ 错误 |  |
| 409 | Q93 | 03_弹性云方案 | 多可用区与多区域架构 | BD | BD | ✅ 正确 |  |
| 410 | Q44 | 03_弹性云方案 | 数据库故障转移与切换演练 | B | D | ❌ 错误 |  |
| 411 | Q395 | 01_SDLC自动化 | CodeArtifact 制品仓库 | C | C | ✅ 正确 |  |
| 412 | Q278 | 06_安全与合规 | IAM 最小权限与角色设计 | B | D | ❌ 错误 |  |
| 413 | Q70 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | D | ❌ 错误 |  |
| 414 | Q286 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | C | A | ❌ 错误 |  |
| 415 | Q231 | 06_安全与合规 | IAM Identity Center 与身份联合 | BE | BE | ✅ 正确 | 是 |
| 416 | Q7 | 01_SDLC自动化 | CodeDeploy 与 Auto Scaling 组集成 | BD | AD | ❌ 错误 |  |
| 417 | Q439 | 01_SDLC自动化 | ECS 部署控制器与断路器 | A | A | ✅ 正确 |  |
| 418 | Q362 | 03_弹性云方案 | CloudFront 源组故障转移 | B | A | ❌ 错误 |  |
| 419 | Q392 | 01_SDLC自动化 | Amazon ECR 容器镜像仓库 | C | C | ✅ 正确 |  |
| 420 | Q109 | 05_事件响应 | EventBridge 事件驱动响应 | B | A | ❌ 错误 |  |
| 421 | Q287 | 06_安全与合规 | IAM 最小权限与角色设计 | A | A | ✅ 正确 |  |
| 422 | Q173 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | A | B | ❌ 错误 |  |
| 423 | Q5 | 03_弹性云方案 | Aurora 与 DynamoDB 数据层弹性 | A | A | ✅ 正确 | 是 |
| 424 | Q119 | 03_弹性云方案 | 缓存与 CDN 加速 | D | D | ✅ 正确 |  |
| 425 | Q449 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | A | A | ✅ 正确 |  |
| 426 | Q187 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | ✅ 正确 |  |
| 427 | Q467 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | B | B | ✅ 正确 | 是 |
| 428 | Q334 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | BDF | CDE | ❌ 错误 |  |
| 429 | Q398 | 03_弹性云方案 | AWS Backup 跨区域跨账户备份 | B | A | ❌ 错误 |  |
| 430 | Q110 | 01_SDLC自动化 | CodeArtifact 制品仓库 | BD | AD | ❌ 错误 |  |
| 431 | Q200 | 01_SDLC自动化 | SAM 与 Lambda 别名渐进部署 | B | B | ✅ 正确 |  |
| 432 | Q196 | 02_配置管理与IaC | cfn-init 与 cfn-signal 实例引导 | CE | BE | ❌ 错误 |  |
| 433 | Q164 | 05_事件响应 | Config 规则自动修复 | A | A | ✅ 正确 |  |
| 434 | Q336 | 02_配置管理与IaC | CloudFormation StackSets | C | A | ❌ 错误 |  |
| 435 | Q71 | 05_事件响应 | EventBridge 事件驱动响应 | BCE | ACE | ❌ 错误 |  |
| 436 | Q476 | 03_弹性云方案 | Application Auto Scaling 与 Lambda 并发 | D | D | ✅ 正确 |  |
| 437 | Q321 | 02_配置管理与IaC | CloudFormation Hooks 与主动控制 | A | A | ✅ 正确 |  |
| 438 | Q264 | 01_SDLC自动化 | CodeArtifact 制品仓库 | AE | CD | ❌ 错误 |  |
| 439 | Q369 | 02_配置管理与IaC | 变更集与嵌套栈 | A | B | ❌ 错误 |  |
| 440 | Q41 | 05_事件响应 | 告警到工单与聊天自动化 | D | C | ❌ 错误 |  |
| 441 | Q294 | 03_弹性云方案 | EC2 Auto Scaling | C | C | ✅ 正确 |  |
| 442 | Q208 | 04_监控与日志 | 容器可观测性与托管 Prometheus | BCE | BCD | ❌ 错误 |  |
| 443 | Q370 | 03_弹性云方案 | Route 53 路由策略与区域切换 | C | A | ❌ 错误 |  |
| 444 | Q346 | 04_监控与日志 | CloudWatch 告警与复合告警 | AD | AD | ✅ 正确 |  |
| 445 | Q301 | 05_事件响应 | Run Command 与 Session Manager | B | A | ❌ 错误 |  |
| 446 | Q216 | 03_弹性云方案 | 无服务器弹性与异步调用 | B | D | ❌ 错误 |  |
| 447 | Q373 | 05_事件响应 | EventBridge 事件驱动响应 | D | D | ✅ 正确 |  |
| 448 | Q178 | 06_安全与合规 | 策略即代码与持续合规 | C | C | ✅ 正确 |  |
| 449 | Q304 | 03_弹性云方案 | 负载均衡跨区与后端故障恢复 | A | A | ✅ 正确 | 是 |
| 450 | Q368 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | ACF | ADE | ❌ 错误 |  |
| 451 | Q175 | 02_配置管理与IaC | Golden AMI 与 EC2 Image Builder | D | D | ✅ 正确 |  |
| 452 | Q224 | 05_事件响应 | ECS 与 EKS 故障排查 | B | A | ❌ 错误 |  |
| 453 | Q135 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | A | A | ✅ 正确 |  |
| 454 | Q86 | 06_安全与合规 | 安全组与网络 ACL 设计 | B | B | ✅ 正确 | 是 |
| 455 | Q242 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | C | C | ✅ 正确 | 是 |
| 456 | Q11 | 06_安全与合规 | IAM Identity Center 与身份联合 | ADE | BCF | ❌ 错误 |  |
| 457 | Q40 | 03_弹性云方案 | 多可用区与多区域架构 | BE | BD | ❌ 错误 |  |
| 458 | Q129 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | ABC | BCE | ❌ 错误 |  |
| 459 | Q215 | 06_安全与合规 | IAM 最小权限与角色设计 | C | C | ✅ 正确 |  |
| 460 | Q107 | 03_弹性云方案 | 数据库故障转移与切换演练 | D | D | ✅ 正确 |  |
| 461 | Q269 | 05_事件响应 | 安全事件响应 | C | B | ❌ 错误 |  |
| 462 | Q381 | 01_SDLC自动化 | 流水线自动化测试分层 | AC | BD | ❌ 错误 |  |
| 463 | Q377 | 03_弹性云方案 | 多可用区与多区域架构 | B | B | ✅ 正确 |  |
| 464 | Q1 | 04_监控与日志 | CloudWatch Logs 与 Logs Insights | B | A | ❌ 错误 |  |
| 465 | Q344 | 02_配置管理与IaC | Systems Manager Automation 与 State Manager | C | A | ❌ 错误 |  |
| 466 | Q303 | 02_配置管理与IaC | Organizations 与 Control Tower 账户工厂 | AC | DE | ❌ 错误 |  |
| 467 | Q409 | 01_SDLC自动化 | 源码仓库与 CodeConnections 集成 | D | A | ❌ 错误 |  |
| 468 | Q42 | 06_安全与合规 | 策略即代码与持续合规 | C | C | ✅ 正确 |  |
| 469 | Q113 | 05_事件响应 | Run Command 与 Session Manager | A | C | ❌ 错误 |  |
| 470 | Q456 | 03_弹性云方案 | 无服务器弹性与异步调用 | B | B | ✅ 正确 | 是 |
| 471 | Q435 | 04_监控与日志 | CloudWatch 代理与自定义指标 | A | A | ✅ 正确 |  |
| 472 | Q290 | 03_弹性云方案 | ECS 与 EKS 容器弹性 | D | D | ✅ 正确 | 是 |
| 473 | Q313 | 05_事件响应 | EventBridge 事件驱动响应 | ADE | BDE | ❌ 错误 |  |
| 474 | Q351 | 06_安全与合规 | IAM 最小权限与角色设计 | AC | CE | ❌ 错误 |  |
| 475 | Q171 | 01_SDLC自动化 | CodeBuild 构建与测试自动化 | D | B | ❌ 错误 |  |
| 476 | Q229 | 06_安全与合规 | IAM 最小权限与角色设计 | A | D | ❌ 错误 |  |
| 477 | Q64 | 01_SDLC自动化 | CodePipeline 流水线编排 | D | D | ✅ 正确 |  |



---

## 七、题库数据质量与基本事实缺陷（2027-01-01 核查）




本次对 477 题题干/选项结构及源 PDF 做了核查，修复和记录了以下问题：

1. **选项被合并导致答案与选项错位**：Q366 英文 A 含原 A+B、中文第 2 项含原 B+C，已恢复 6 个对齐选项并保持正确答案 A、C、E；Q373 选项 C 混入原 D 的 EventBridge 文本，已清理。
2. **题干/选项中的图片内容丢失**：源 PDF 把 SCP、IAM Policy、YAML、JSON、appspec 等以图片嵌入，旧导入只取文字导致内容缺失；已补齐 13 题：Q74、Q79、Q110、Q129、Q143、Q190、Q194、Q233、Q259、Q261、Q263、Q278、Q431。
3. **源数据 OCR/翻译明显错误**：Q233 的 `AWS JAM`→`AWS IAM`、`$cortext`→`$context`；Q190/Q194 的 `${aws:...}` 变量拼接已修正。
4. **中文缺失**：Q112、Q183、Q194、Q235、Q246、Q443 在源题库中文选项未对齐，B 列留空（Q194 目前仅英文）；这是源数据限制，不是页面渲染故障。
5. **未导入题目**：源 PDF Q25、Q145、Q291 的选项为图片，当前 477 题题库未包含（题目内容本身不完整）。
6. 选项文本中大量出现的“不存在概念/配置”本质上是出题人故意设置的干扰项（例如把 SCP 附加到 IAM 服务、给 CodePipeline 阶段配置不存在的 CloudWatch alarm action、修改 AWS 托管 KMS key 的密钥策略等），已在第四、五节逐题标出；答题时应先识别“这项配置在 AWS 中是否存在”，再判断语义。

# Part 6 · 错题脑图与决策树（Mermaid）



## DOP-C02 错题脑图与决策树（Mermaid）

> 在支持 Mermaid 的编辑器（Typora / Obsidian / VS Code Markdown Preview Mermaid / GitHub）中可直接渲染。也可打开同目录的 `DOP-C02_交互复习脑图.html` 查看无需插件的交互式脑图版本。

---

### 脑图 1：本次练习高频错误总览

```mermaid
mindmap
  root((DOP 练习复盘))
    结果
      已答 477
      答对 241
      答错 236
      正确率 50.5%
      标记 84
    权限治理
      IAM 最小权限 15 错
      SCP 继承与边界
      跨账户信任 4 错
      资源策略 vs 身份策略
      权限边界不阻止别人改角色
    CI/CD 与制品
      CodeDeploy 5 错
      CodePipeline 5 错
      CodeArtifact 4 错
      ECR 3 错
      跨账户流水线 3 错
      CodeBuild 2 错
    合规检测与修复
      Config 规则与修复 3 错
      策略即代码 2 错
      Patch Manager 3 错
      Inspector 2 错
      S3 保护 3 错
    S3 与存储容灾
      跨区域复制 6 错
      MRAP 故障切换
      存量复制 Batch Ops
      Backup 2 错
      数据库容灾 1 错
    监控与事件
      CloudWatch 异常检测 2 错
      CloudTrail 2 错
      实时日志 2 错
      EventBridge 2 错
      AWS Health 1 错
      容器可观测 1 错
    容器与无服务器
      EKS 排障 2 错
      ECS 排障 2 错
      ECS/EKS 弹性 2 错
      无服务器 2 错
      RDS Proxy
    未覆盖新考点
      Git 分支
      cfn-init 与 cfn-signal
      UpdatePolicy
      FIS 混沌
      Metric Streams
      Synthetics
      Logs 数据保护
      S3+Athena+QuickSight
      ASG warm pool
      Step Functions
      Trusted Advisor
      Secrets Manager 轮换
      SG/NACL 与 PrivateLink
      审计与取证
```

---

### 脑图 2：四件套——各自解决什么问题

```mermaid
mindmap
  root((治理与运维四件套))
    SCP 权限上限
      管能不能做
      组织 root OU 账户
      只限权不授权
      显式 Deny 优先
      每层交集
      管理账户不受限
      区域限制
      强制加密条件
      保护基线资源
    AWS Config 检测合规
      管现在合不合规
      配置记录器
      配置历史最长 7 年
      托管规则与自定义规则
      组织规则与合规包
      聚合器
      remediation 调 SSM Automation
      不阻止资源创建
      EventBridge 事件
    Systems Manager 节点运维
      管到机器上做什么
      Run Command 一次性
      Session Manager 交互 shell
      Patch Manager 补丁基线
      State Manager 持续关联
      Automation 多步 runbook
      Inventory 软件清单
      Hybrid Activations
      Maintenance Windows
      Parameter Store
    CloudFormation 模板部署
      管按模板创建变更
      Template 与 Stack
      Change Set 预览
      StackSets 跨账户
      Service Catalog
      cfn-init cfn-hup cfn-signal
      UpdatePolicy 等信号
      Custom Resource
      Macro 与 Module
      Hooks 与 Guard
      Drift detection
```

---

### 决策树 1：看到题干，先问哪一层

```mermaid
flowchart TD
    A[读题干] --> B{目标是阻止某个 API 或部署?}
    B -->|组织级 跨账户 任何入口| C[SCP<br/>区域限制 强制加密 保护资源]
    B -->|仅通过 CloudFormation 部署时| D[CloudFormation Guard Hook]
    B -->|账户内某个主体 或资源访问| E[IAM 身份策略 / 资源策略 / 权限边界]
    B -->|否| F{目标是检测配置是否合规 或保留历史?}
    F -->|是| G[AWS Config 规则 / 合规包 / 聚合器]
    G --> H{要自动修复吗?}
    H -->|是| I[Config remediation -> SSM Automation]
    H -->|否| J[Config + EventBridge / Security Hub 看板]
    F -->|否| K{目标是在机器或节点上执行操作?}
    K -->|一次性命令| L[SSM Run Command]
    K -->|安装补丁| M[SSM Patch Manager + Maintenance Window]
    K -->|持续维持配置| N[SSM State Manager]
    K -->|多步骤流程或修复| O[SSM Automation]
    K -->|收集安装清单| P[SSM Inventory]
    K -->|否| Q{目标是创建或变更基础设施?}
    Q -->|用模板 多账户| R[CloudFormation / StackSets]
    Q -->|自助审批产品| S[Service Catalog]
    Q -->|单机镜像构建| T[EC2 Image Builder]
```

---

### 决策树 2：SCP / Config / SSM / CloudFormation 具体场景选择

```mermaid
flowchart LR
    subgraph 预防
      A1[SCP Deny 条件<br/>s3:PutObject 非KMS]
      A2[CloudFormation Guard Hook<br/>实例类型白名单]
      A3[IAM Deny CreateBucket<br/>无AES-256]
    end
    subgraph 检测与修复
      B1[Config 托管规则<br/>开放22端口]
      B2[Config remediation<br/>SSM Automation 打标签]
      B3[Config + Security Hub<br/>集中合规看板]
    end
    subgraph 节点运维
      C1[SSM Patch Manager<br/>OS+自定义仓库补丁]
      C2[SSM State Manager<br/>持续下发应用配置]
      C3[SSM Inventory<br/>已安装应用目录]
    end
    subgraph 模板部署
      D1[CloudFormation StackSets<br/>组织基线]
      D2[cfn-signal + WaitOnResourceSignals<br/>等UserData成功]
      D3[Custom Resource<br/>删除前清空S3桶]
    end
    预防 --> 检测与修复 --> 节点运维 --> 模板部署
```

---

### 脑图 3：CI/CD 与制品链路

```mermaid
mindmap
  root((CI/CD 与制品))
    CodeCommit / GitHub
      分支策略
      main 生产
      testing 测试
      feature + PR
      分支保护 deny GitPush PutFile
    CodePipeline
      阶段与动作
      runOrder 并行
      PARALLEL
      SUPERSEDED
      QUEUED
      Manual Approval
      Lambda action
      S3 action
      CloudFormation action
      ECS deploy action
      执行历史 EventBridge
    CodeBuild
      buildspec
      单元测试
      Docker build
      aws ecr get-login-password
      imagedefinitions.json
      CODEBUILD_KMS_KEY_ID
      service role
    CodeDeploy
      AppSpec
      生命周期钩子
      部署组标签匹配
      组内OR 组间AND
      OneAtATime
      蓝绿切换 ALB target group
      alarm rollback
      ASG 集成
      ECS 蓝绿 canary
    CodeArtifact
      Domain 共享账户
      Repository 团队账户
      Upstream 共享仓
      External connection 公共源
      Repository policy
      授权 token
      VPC endpoint
      Origin controls
    ECR
      私有/公有仓库
      pull-through cache
      基础扫描/增强扫描
      跨区域复制
      VPC interface endpoint
      S3 gateway endpoint
    S3 通用制品
      artifact store
      跨账户 bucket policy
      customer managed KMS key
    Secrets Manager
      自动轮换 Lambda 模板
      Parameter Store 保留路径引用
```

---

### 脑图 4：S3 与存储容灾

```mermaid
mindmap
  root((S3 与存储容灾))
    跨区域复制 CRR
      必须开启版本控制
      复制规则 IAM role
      默认只复制新对象
      存量 S3 Batch Operations
      删除标记复制可选
      KMS 加密需授权目标密钥
      RTC 15分钟 SLA
    MRAP 多区域接入点
      单一全局端点
      active-passive
      SubmitMultiRegionAccessPointRoutes
      不是 Route 53 ARC
    Storage Gateway
      File Gateway
      RefreshCache
      第三方直接写S3不可见
    S3 数据保护
      阻止公共访问
      对象所有权禁用ACL
      authenticated-read 过宽
      创建时强制加密 IAM Deny
      Object Lambda 读取时脱敏
    AWS Backup
      跨账户 vault access policy
      源账户 KMS key policy 共享
      保管库锁
    FSx for NetApp ONTAP
      SMB + NFS
      SnapMirror 跨区
    Aurora Global Database
      RPO 2h RTO 10m
      手动 promote 副区
      Route 53 failover
```

---

### 决策树 3：合规与安全服务选择

```mermaid
flowchart TD
    Q[安全或合规需求] --> A{要阻止 API 行为?}
    A -->|组织级跨账户| SCP[SCP]
    A -->|CloudFormation 部署前| HOOK[CFN Guard Hook]
    A -->|账户内主体或资源| IAM[IAM/资源策略]
    Q --> B{要持续检测资源合规?}
    B -->|单个资源配置历史| CONFIG[AWS Config]
    B -->|多来源发现聚合打分| HUB[Security Hub]
    B -->|漏洞扫描| INSP[Inspector]
    Q --> C{威胁或异常行为?}
    C -->|EC2 挖矿等威胁| GD[GuardDuty]
    C -->|异常访问审计分析| CT[CloudTrail + Athena/Logs]
    C -->|敏感数据发现| MACIE[Macie]
    Q --> D{组织级 WAF/SG/NACL 策略?}
    D --> FM[Firewall Manager]
    Q --> E{权限分析/最小权限?}
    E --> AA[IAM Access Analyzer]
    Q --> F{组织账户结构?}
    F --> ORG[Organizations + Control Tower]
```

---

### 决策树 4：容器与无服务器排障

```mermaid
flowchart TD
    A[EKS/ECS/Lambda 问题] --> B{EKS 节点加入失败?}
    B -->|NodeCreationFailure| CIDR[检查 VPC 子网与 172.17.0.0/16 重叠]
    B -->|Pod 无法访问 AWS 服务| PODID[Pod Identity: EKS Auth API + Agent add-on]
    B -->|ServiceAccount 角色| IRSA[IRSA: OIDC + service account IAM role]
    A --> C{EKS 自动扩缩异常?}
    C -->|部署即扩到max 无流量| VPA[Vertical Pod Autoscaler 调 requests/limits]
    C -->|Pod数量按CPU| HPA[Horizontal Pod Autoscaler]
    C -->|节点不足| CA[Cluster Autoscaler]
    A --> D{ECS 任务反复启停?}
    D -->|ALB 健康检查失败| GRACE[增大 health check grace period]
    A --> E{Fargate 按 JVM 指标扩缩?}
    E --> CW[CloudWatch agent sidecar + alarm/step scaling]
    E --> AMP[ADOT sidecar + Managed Prometheus + target tracking]
    A --> F{Lambda 数据库或SQS问题?}
    F -->|连接耗尽| PROXY[RDS Proxy + reader endpoint + 连接初始化在handler外]
    F -->|SQS 重复处理| RBFI[ReportBatchItemFailures]
    F -->|单次长任务>15min| GLUE[AWS Glue Python Shell job]
```

---

### 脑图 5：未覆盖的 14 个新考点（按领域）

```mermaid
mindmap
  root((未覆盖新考点 14))
    01 SDLC
      Git 分支策略与 PR
    02 配置与IaC
      UpdatePolicy 与 ASG 更新
      cfn-init cfn-hup cfn-signal
    03 弹性
      FIS 混沌工程
    04 监控与日志
      CloudWatch Metric Streams
      Synthetics 合成监控
      Logs 数据保护与 Unmask
      S3+Athena+QuickSight 分析
    05 事件响应
      ASG warm pool 与生命周期
      Step Functions 编排
      Trusted Advisor 配额
    06 安全与合规
      Secrets Manager 轮换
      安全组/NACL 与 PrivateLink
      审计与取证 S3日志/CloudTrail
```

---

### 脑图 6：设计动机与 AWS 文档（知其所以然）

```mermaid
mindmap
  root((为什么这样设计))
    SCP 权限上限
      多账户统一护栏
      每层Allow交集
      显式Deny优先
      只限权不授权
      管理账户免疫
    AWS Config 检测合规
      配置项与关系历史
      异步记录 不阻塞请求
      规则检测 不阻止创建
      修复交给 SSM Automation
      聚合器与合规包
    Systems Manager 节点运维
      Agent出站拉取
      不需要入站端口
      Hybrid Activation 无长期密钥
      补丁Baseline与维护窗口分离
      配置 vs 密钥生命周期
    CloudFormation 模板部署
      声明式依赖图与回滚
      Change Set 预览
      cfn-init/signal 补控制面盲区
      Hooks 部署前校验
      Drift 只读不自动修
      StackSets 依托Organizations
    CI/CD与制品
      编排执行分离
      执行模式处理并发
      CodeDeploy生命周期钩子
      CodeArtifact管包
      ECR管镜像
      S3管流水线制品
    S3与容灾
      异步复制需版本控制
      新规则只管新对象
      存量用Batch Operations
      RTC 15分钟SLA
      MRAP全局端点
      Object Lambda读取时变换
    监控与容器
      指标流推模型
      Canary主动合成
      AnomalyDetection动态基线
      Pod Identity复用角色
      RDS Proxy池化连接
      SQS部分批失败重试
```

> 详细说明和官方文档链接见 `Part 3.7（AWS 设计背景与文档索引）`。

---

### 附带：Git 分支与流水线关系小图

```mermaid
flowchart LR
    F[feature 分支] -->|PR| T[testing 分支]
    T -->|部署| TE[测试环境]
    F -->|PR 合并| M[main 分支]
    M -->|部署| PE[生产环境]
    PR[PR 流水线 PARALLEL] -.->|快速反馈| F
    MB[主分支流水线 QUEUED] -.->|顺序发布| M
```

---

*可视化交互版见 `DOP-C02_交互复习脑图.html`。*
