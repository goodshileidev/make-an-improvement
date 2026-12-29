# Systems Manager / AWS Config / SCP / CloudFormation 到底分别解决什么问题？

> 这份材料专门解决本次练习中最高频的一类错误：**题干明明在问“防住 / 查到 / 修好 / 操作节点 / 用模板部署”，却选错了服务。**
>
> 先把四个服务放到一张图里，再逐个拆开，最后给出题干关键词 → 选项的决策表和本次错题映射。

---

## 0. 一句话版本

| 服务 | 一句话 | 核心问题 | 是否阻断 | 是否改资源 | 作用范围 |
|---|---|---|---|---|---|
| **AWS Systems Manager (SSM)** | 机器与节点的“运维工具箱” | 我要在这些 EC2 / on-prem / IoT 节点上**执行命令、打补丁、保持配置、收集清单、开 shell** | 否 | 会（通过 Run Command / Patch Manager / Automation / State Manager 真正执行动作） | 单账户（可跨账户/跨区域通过 Automation/Quick Setup 编排，面向被管理的节点） |
| **AWS Config** | 资源配置的“行车记录仪 + 体检报告” | 资源现在是什么配置？**合规吗？历史怎么变化？** | 否（检测/评估；remediation 是事后修复） | 否（自身不改资源；通过 remediation 调 SSM Automation 才改） | 账户 + 区域；可聚合器/组织规则/合规包跨账户汇总 |
| **SCP (Service Control Policy)** | 组织的“权限总闸/上限” | 这个 OU/账户里的 IAM 主体**最高能做什么、不能做什么** | **是（API 调用直接拒绝）** | 否（不主动改资源；只挡 API） | AWS Organizations 的 root / OU / 成员账户；管理账户不受限 |
| **AWS CloudFormation** | 基础设施的“声明式模板部署器” | 用模板**创建/更新/删除一组资源**，可重复、可版本化、可跨账户 StackSets | 可通过 Hooks/Guard 在部署前拦截（仅 CFN 路径） | **是（创建/更新/删除资源）** | 单账户单区域；StackSets 可跨账户跨区域；Service Catalog 做审批后的产品目录 |

> 记忆抓手：**SCP 管“准不准做”，CloudFormation 管“按模板做出来”，AWS Config 管“做出来以后合不合规、有没有漂移”，Systems Manager 管“到机器上把事做了”。**

---

## 1. 四服务总对比矩阵

| 维度 | AWS Systems Manager | AWS Config | SCP | AWS CloudFormation |
|---|---|---|---|---|
| **管理对象** | 被管理的节点：EC2、on-prem 服务器、IoT Greengrass、容器/ECS/EKS 任务（部分能力） | AWS 资源（EC2、S3、IAM、RDS、SG、Config recorder…）的**配置项** | Organizations 成员账户内的 IAM principal（用户/角色，含 root） | 模板中声明的 AWS / 第三方资源 |
| **核心机制** | SSM Agent 拉取命令/文档；文档（Command / Automation / Association）执行；Patch/Inventory/Parameter Store | 配置记录器（recorder）收集配置项；规则（managed/custom）+ 合规包评估；事件发 EventBridge | Organizations 策略求值：与 IAM identity/resource/permission boundary 求交集；显式 Deny 优先 | 模板解析 → 依赖图 → 资源 provider 创建/更新；Change Set 预览；Hooks 做前置校验 |
| **触发方式** | 手动、State Manager 计划、Maintenance Window、EventBridge、Config remediation | 配置变更触发、周期触发；组织规则/合规包 | 每次 API 调用时由 IAM/Organizations 评估 | 手动/API/CodePipeline 调起；Change Set；StackSets 自动部署新账户 |
| **输出/结果** | 命令输出、补丁合规状态、Inventory 数据、Automation 执行历史、参数值 | 配置历史、合规状态（COMPLIANT/NON_COMPLIANT）、合规包评分、聚合视图 | API 调用返回 AccessDenied；不会生成“合规报告” | Stack 状态（CREATE/UPDATE_COMPLETE）、事件、输出；drift detection 报告 |
| **典型考试关键词** | Patch baseline, Run Command, State Manager, Automation runbook, Session Manager, Hybrid Activations, Inventory, Maintenance Window | configuration history, compliance, Config rule, conformance pack, organization rule, aggregator, remediation action, drift history, retain 7 years | Organizations, OU, guardrail, deny, region restriction, prevent modification/deletion, allow-list SCP, `aws:RequestedRegion` | template, stack, change set, StackSets, service-managed permissions, cfn-init/cfn-hup/cfn-signal, WaitOnResourceSignals, drift detection, Hooks, custom resource, macro, module |
| **“它不做什么”** | ❌ 不负责判断 AWS 资源配置是否合规（合规检查在 Config/Security Hub）；❌ 不是 IaC；❌ 不阻止 API 调用 | ❌ 不阻止资源创建（检测发生在配置变更后）；❌ 自身不修改资源（要 remediation）；❌ 不记录谁调用了哪个 API（CloudTrail） | ❌ 不授予权限；❌ 不能挂到 IAM user/group/role；❌ 不管管理账户；❌ 不是合规检测/修复工具 | ❌ 不保护在控制台/CLI 手工创建的资源；❌ 不自动持续修复漂移；❌ 不是合规审计服务 |
| **常见错误选项** | 用 Run Command/Session Manager “调度补丁”；用 SSM 替代 Config 做合规；用 SSM Inventory 当配置历史 | 用 Config 规则“阻止创建”；用 Config 规则自动 attach WAF（应 Firewall Manager）；自定义规则忘给 Lambda resource policy | 用 SCP 给权限/加 allow 到错误层级；挂到管理账户/IAM 主体；把 permissions boundary 当 SCP；用 PAB 撤销资源策略访问 | 用 CloudFormation StackPolicy 替代权限控制；用 drift detection 做实时合规修复；用 AWS::CloudFormation::Init 以为是 SSM；UserData 改动以为会重跑 |

---

## 2. 逐个拆开：各自解决什么问题

### 2.1 AWS Systems Manager（SSM）：节点运维平面

**解决什么问题**：你有成百上千台 EC2、本地机房服务器、IoT Greengrass 设备，需要统一地跑命令、开 shell、打补丁、保持配置、收集软件清单、存配置参数、做多步骤自动化。

**关键能力与判断点**：

| 能力 | 用途 | 容易混淆的点 |
|---|---|---|
| **Run Command** | 一次性在目标节点执行 SSM document/命令 | 不是排程；排程用 State Manager 或 Maintenance Windows。不是合规评估。 |
| **Session Manager** | 无堡垒机、无公网入站端口的交互式 shell 审计会话 | 不能“推送补丁”；补丁用 Patch Manager + RunPatchBaseline。 |
| **Patch Manager** | 按 patch baseline 扫描/安装 OS + 应用补丁；按 patch group 分组；可在 Maintenance Window 里执行 `AWS-RunPatchBaseline` | 一个 **custom patch baseline** 可以同时包含默认 OS 仓库 + 自定义仓库；执行时用 **BaselineOverride** API 切换（Q333）。补丁合规结果在 SSM/Config 里看，不是 Inspector（Inspector 是漏洞扫描）。 |
| **State Manager** | 按计划/事件维持 Association（期望状态），持续把节点拉回配置 | 是持续状态维持，不是一次性；Configuration compliance 的“合规状态”是 SSM 关联级，不是 Config 资源级。 |
| **Automation** | 多步骤 runbook（可审批、分支、调其他 AWS API、批量资源操作） | Config remediation 的执行体是 Automation；不要把 Automation 和 Lambda 完全等价。 |
| **Inventory** | 收集节点上已安装应用、网络、补丁等清单；Resource Data Sync 发到 S3 | 收集“当前/周期性清单”，历史变更与 7 年保留通常配 **Config**（Q470）。 |
| **Hybrid Activations** | 把 on-prem 服务器注册为 managed instance；安装 SSM Agent + IAM service role | 不要给 on-prem 建 IAM access key（Q47）；IoT Greengrass 用 **token exchange role** 部署 SSM Agent（Q118）。 |
| **Maintenance Windows** | 定义允许执行运维任务的时间窗口与目标/并发 | Q47 补丁只能在非业务时间：Maintenance Window，而不是 EventBridge 每小时触发 Automation。 |
| **Parameter Store** | 存配置参数/密钥层级路径；SecureString 用 KMS 加密 | 没有内置自动轮换；要自动轮换用 **Secrets Manager**，应用可用 Parameter Store 保留路径 `/aws/reference/secretsmanager/...` 读取（Q433）。 |

**SSM 的边界**：SSM 能“碰机器”，但它不回答“这个 S3 桶是不是应该加密、整个组织是否合规、谁修改了 IAM 角色”。这些是 Config / SCP / CloudTrail / Security Hub 的问题。

**本次错题映射**：
- Q4：EBS 缺标签 → Config 规则 + remediation 调 SSM Automation runbook 打标签（SSM 是修复执行体，不是检测者）。
- Q47：EC2 + on-prem 统一打补丁 → EC2 用 instance profile，on-prem 用 Hybrid Activation，加 Maintenance Window。
- Q118：EC2 + Greengrass + on-prem 补丁 → EC2 instance profile、on-prem hybrid activation + SSM Agent、Greengrass token exchange role + SSM Agent、Patch Manager + Maintenance Window。
- Q333：OS 补丁 + 自定义仓库补丁 → 一个 custom patch baseline 包含两者 + RunPatchBaseline + BaselineOverride。
- Q470：安装应用清单 + 7 年历史 → SSM Inventory 采集当前清单 + **AWS Config** 记录 `AWS::SSM::ManagedInstanceInventory` 的配置历史（两者是“采集 vs 历史/合规”，不是替代关系）。
- Q434：外部 API 凭证每月重置 → **Secrets Manager** 存密钥并轮换；CodeBuild 的 KMS key 用 `CODEBUILD_KMS_KEY_ID` 并给 CodeBuild service role key policy 权限（Parameter Store 自动轮换不行）。

---

### 2.2 AWS Config：资源配置与合规评估

**解决什么问题**：持续记录 AWS 资源配置变化，按规则判断当前资源是否合规，保留配置历史；可自动/手动修复；可在组织级别统一评估。

**核心概念**：

- **Configuration Recorder**：记录资源快照与变更历史（note: 只记录支持资源类型；不记录 API 调用者身份，那是 CloudTrail）。
- **Config Rule**：
  - **Managed rule**：如 `vpc-sg-openonly-to-authorized-ports`、`s3-bucket-server-side-encryption-enabled`、`desired-instance-type`、`restricted-ssh`、`cloudtrail-enabled`、`ec2-volume-inuse-check` 等。
  - **Custom Lambda rule**：托管规则不覆盖时自己写评估函数。Lambda 被 Config 调用失败先查 **resource-based policy 允许 `config.amazonaws.com` invoke**（Q228），而不是 Lambda execution role 的 IAM 权限。
  - **Custom policy rule (Guard)**：用 Guard 策略写规则，不跑代码。
  - **Organization rule / Conformance pack**：组织整体下发，跨账户一致。
- **Remediation**：规则发现不合规后可执行 remediation action；通常指向 **SSM Automation document**，可自动/手动、重试、参数映射。Config 本身不改资源（Q4/Q308）。
- **Aggregator**：把多账户多区域 Config 数据聚到一个账户看。
- **Retention**：配置历史保留最长 7 年（Q470 用它满足 7 年留档）。
- **EventBridge**：Config compliance change 事件可以发给 EventBridge 做后续 Lambda/Step Functions 流程。

**Config 的边界与常见坑**：

- **不是预防控制**：资源先创建、配置记录器收集到变更后，规则才评估。要阻止未加密 EBS/桶/实例类型，用 SCP、IAM 条件、CloudFormation Hooks 或服务端策略；Config 可以事后修复/删除，但不是“创建前拒绝”。（Q76 选 IAM deny 条件；Q52 是要求“mark non-compliant”所以选 Config 组织规则 + SCP 保护 Config 不被停用；Q447 选 CFN Guard Hook。）
- **Config 规则不能自动 attach WAF**：检测已有关联可以，组织级自动修复/预防 WAF 关联用 **AWS Firewall Manager**（Q8）。
- **CloudFormation drift detection ≠ Config**：drift detection 只检查 CloudFormation 管理的资源是否偏离模板，不会修复，也不是持续合规/安全标准仪表盘；Q133 要求近实时识别不合规 + 15 分钟内自动修复 + 集中 dashboard → Config + conformance pack/remediation + Security Hub。
- **Config 不是 API 审计**：Q289/Q230 是 CloudTrail + CloudWatch Logs；Config 记录的是资源配置状态变化，不记录所有 API 调用者/请求参数。
- **Config 不是服务配额监控**：Q182 用 Trusted Advisor + EventBridge；Config 自定义规则不直接给服务配额告警。
- **新账户自动开 Config**：用 CloudFormation **StackSets** 服务管理权限 + 自动部署（Q63），不是用 SCP “允许 Config API 调用”或 EventBridge CreateAccount 后手动 Lambda。

**本次错题映射**：
- Q4（修复）、Q308（安全组开放 SSH → Config 托管规则 + remediation）、Q228（自定义 Config 规则 Lambda invoke 权限）、Q52（EBS 未加密 → Config 组织规则 + SCP 禁止删除 Config）、Q133（Config + Security Hub 看板）、Q470（Config 历史 7 年）、Q66（StackSets 基线 + SCP 保护）。
- Q76（创建时强制加密 → IAM 条件拒绝，不是 Config）、Q447（CFN Guard Hook 事前拦截，不是 Config desired-instance-type 事后检测）、Q8（Firewall Manager，不是 Config auto-attach）。

---

### 2.3 SCP（Service Control Policy）：组织的权限上限与护栏

**解决什么问题**：AWS Organizations 里，管理账户要对所有成员账户设统一护栏：限制可用区域、禁止删除/修改某些基线资源、强制加密条件、只允许已批准服务、限制为只读等。

**7 条考试核心规则**：

1. **只限权，不授权**：SCP 里 Allow 只是“允许通过这一层”，并不给 IAM 用户任何权限；最终还要 IAM identity/resource policy 允许。SCP 里 Deny 会一票否决。
2. **层级交集**：root → OU → 子 OU → account 每一层都必须允许；任何一层没允许（或被 Deny）就不行。默认 `FullAWSAccess` 让所有 API 通过，若使用 allow-list SCP 要**同时移除目标 OU 上的 FullAWSAccess**（Q186）。
3. **挂载位置**：只挂 root、OU、member account；**不能挂到 IAM user/group/role**（Q184 错项）；**管理账户不受 SCP 限制**（Q186 D 错）。
4. **显式 Deny 优先**；SCP 的 Allow/Deny 与 IAM/resource/permission boundary 一起求值。
5. **典型护栏写法**：
   - 区域限制：Deny 所有非全球服务，或使用 `aws:RequestedRegion`；需要配合 CloudTrail/CloudWatch Logs 做越界活动告警（Q184）。
   - 强制加密：Deny `s3:PutObject`，条件 `StringNotEquals: s3:x-amz-server-side-encryption = aws:kms`（Q356）；注意题干若问“上传对象”是 `s3:PutObject`，不是 `s3:CreateBucket`。
   - 保护角色/资源：Deny IAM 修改/删除动作，条件 `ArnNotEquals` 可信管理员角色（Q26）；或限制只有 pipeline role 能修改生产资源（Q391）。
   - 只允许已用服务：用 IAM Access Analyzer 识别已使用服务，写 allow-list SCP（Q186）。
   - 撤销某 OU 访问：SCP Deny S3 挂到那 2 个 OU（Q221）；不要给 `OrganizationAccountAccessRole` 设 permissions boundary 假装撤销整个 OU。
6. **SCP 不阻止资源策略直连**：例如 S3 bucket policy 允许某公网 IP 段访问，SCP 限制的是成员账户内 IAM principal 的 API 权限，不替你改桶策略；需要对桶配 resource policy 限制 IP（Q221、Q331）。
7. **SCP 不是 permissions boundary**：
   - SCP 作用于整个 OU/账户；
   - Permissions boundary 附加到单个 IAM 用户/角色，只限制这个实体，不能阻止其他实体修改它（Q26 D 错在把边界附到被保护角色上——别人仍有权限改它）；
   - 权限边界不授予权限（Q413 中 ABAC 用 principal tag/resource tag 条件，不是 boundary）。
   - **资源策略**也不需要 SCP 来“授予”；资源策略管资源本身的访问（S3 bucket policy、Lambda resource policy、API Gateway resource policy、KMS key policy）。

**本次错题映射**：
- Q174（子 OU SCP 允许列表限制 → 改子 OU SCP）、Q184（区域限制 SCP + CloudTrail 全区域告警）、Q186（Access Analyzer + allow-list SCP + 新 OU 移除 FullAWSAccess）、Q26（SCP 保护审计角色）、Q221（桶资源策略改 IP + SCP 挂两个 OU）、Q356（SCP 强制 S3 KMS 加密）、Q391（SCP 只允许 pipeline role 修改生产）、Q190（SCP + 审批规则/标签条件）、Q66（SCP 保护基线 CloudTrail/Config 资源）。

> 注意：Q66 选项 D 的表述“SCP 禁止更新/删除 CloudTrail/Config 资源，除非 management account administrator”结合 CloudFormation StackSets 基线；考试想考的是 **StackSets 下发基线 + SCP 保护基线**，但你要理解如果 SCP 一刀切禁止所有 CloudTrail/Config 资源也会影响团队成员编辑自己的 trails/rules——所以选项里条件设置/资源范围要精确；考试按答案 D 的“基线保护”思路记。

---

### 2.4 AWS CloudFormation：声明式 IaC 与部署控制

**解决什么问题**：把基础设施写成 JSON/YAML 模板，CloudFormation 按依赖关系创建/更新/删除资源（栈），可重复部署、版本控制、回滚、预览变更、跨账户多区域部署、提供审批后的产品目录。

**必须掌握的分层**：

| 能力 | 解决的问题 | 常见考点 |
|---|---|---|
| **Stack / Template / Change Set** | 模板实例化；Change Set 先预览再执行 | Q58 要人工审批 + 变更可控 → CodePipeline 创建 change set + Manual Approval + execute change set + CodeDeploy |
| **Stack Policy** | 保护栈中资源不被更新替换 | 不能代替 IAM/SCP 权限控制；只防 stack update 时误改特定资源 |
| **Termination Protection / DeletionPolicy** | 防误删栈；删除时保留/快照资源 | 删除栈失败先查 DeletionPolicy/非空 S3 等 |
| **UpdatePolicy / CreationPolicy + cfn-signal** | 让栈创建/更新等待实例/ASG 信号，失败则栈回滚 | Q112 改 UserData 后 ALB 健康检查失败，但 stack 已 UPDATE_COMPLETE → 用 cfn-signal + UpdatePolicy `WaitOnResourceSignals` + timeout；UserData 只在启动跑一次（Q196）。 |
| **cfn-init / cfn-hup** | cfn-init 按模板 metadata 运行安装配置；cfn-hup 监视 metadata 变化并重新应用 | Q80 配置随源码走 + 更新模板后尽快反映到运行中实例 → CloudFormation::Init metadata + cfn-init + cfn-hup；Q196 改 user data 对运行中实例无效 → cfn-init/cfn-hup 或 SSM State Manager。 |
| **Custom Resource / Macro / Module** | 自定义资源在 Create/Update/Delete 调用 Lambda/SNS；Macro 在部署前改写模板；Module 复用资源组合 | Q235 删除栈失败因 S3 非空，custom resource Lambda 在 Delete 时要清空桶并返回响应；Q159 用 custom resource Lambda 条件开启 GuardDuty 避免 StackSets 失败（Conditions 不能运行时查资源状态）。 |
| **StackSets** | 一次模板部署到多个账户/区域；service-managed 权限配合 Organizations 自动部署新账户 | Q382 全组织现有+未来账户部署 IAM 基线 → Organizations trusted access + service-managed StackSet + auto deployment；Q63 新账户自动启用 Config。 |
| **Service Catalog** | 用批准的 CloudFormation 产品做自助交付，限制开发者能部署什么 | Q39 限定两张表 + 模板合规 + 多版本 → Service Catalog products（不是直接给 StackSets）。 |
| **Hooks / Guard** | CloudFormation 部署前对资源属性做预防性检查；不合格直接失败；只覆盖 CloudFormation/Cloud Control 路径 | Q447 只允许批准的 EC2 实例类型 → CloudFormation Guard rule + Guard Hook；Config 是事后检测；SCP 是 API 级。 |
| **Drift detection** | 检测 CloudFormation 管理的资源是否偏离模板 | 只报告 drift，不自动修复，不管非 CFN 创建的资源；不能替代 Config 持续合规（Q133）。 |
| **CloudFormation service role + iam:PassRole** | 用服务角色执行模板资源创建，开发者不用拥有资源权限 | Q61 最小权限 → service role + 开发者 `iam:PassRole`（+ 信任策略允许 CloudFormation assume）。 |
| **StackSets vs Control Tower/AFT** | 多账户基线；Control Tower 提供落地区和账户工厂；AFT 是 Account Factory for Terraform | Q163 Customizations for AWS Control Tower (CfCT)：Service Catalog product + CloudFormation template + `AWSControlTowerBlueprintAccess` role；Q19 AFT Enterprise Support 用 `aft_feature_enterprise_support` feature flag 而非 CloudFormation 参数。 |

**CloudFormation 的边界**：它不评估“现有资源是否合规”（Config）；不记录“谁调用了 API”（CloudTrail）；不阻止控制台直接创建未加密资源（SCP/IAM/服务端设置）；不负责给节点打补丁（SSM）。

**本次错题映射**：
- Q112（UpdatePolicy + cfn-signal）、Q80/Q196（cfn-init/cfn-hup）、Q235（custom resource Delete 清空桶）、Q159（custom resource Lambda 条件开启 GuardDuty）、Q382/Q63（StackSets 服务管理 + 自动部署）、Q39（Service Catalog 管控产品）、Q447（Guard Hook 事前拦截）、Q58（Change Set + 审批）、Q61（service role + PassRole）、Q250（EC2 Image Builder 容器镜像分发到三区，不是 CodePipeline+CodeDeploy）、Q163/Q19（Control Tower/AFT 定制）。

---

## 2.5 设计背景：AWS 为什么这样设计它们

> 详细版和完整文档索引见 `07_AWS设计背景与文档索引.md`。

### 2.5.1 SCP：为什么是“每层交集 + 只限权”
Organizations 的目标是让企业在一个地方为成百上千账户设置**不可被成员账户绕过的上限**。官方文档定义：某个权限要最终允许，从 root 经过路径上每个 OU 到目标账户都必须有显式 Allow；默认的 `FullAWSAccess` 就是初始“全通过”。这解释了 Q174（子 OU 不 Allow EC2，账户管理员也开不了；给账户再加 SCP 无法扩大交集）和 Q186（allow-list 后必须移除新 OU 上的 FullAWSAccess）。SCP 不授予权限，是为了不破坏 IAM 最小权限/资源策略模型；管理账户不受限，是为了避免把组织锁死。只能挂到 root/OU/account，不能挂到 IAM 身份：SCP 是账户边界护栏，主体级上限另有 permissions boundary，但边界只限制被附加实体（所以 Q26 不能选给角色设边界来阻止别人改它）。
> 文档：[SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)

### 2.5.2 AWS Config：为什么“检测”和“修复”分开
Config 的职责是持续记录资源配置项与关系、评估规则并保留配置历史。合规判断经常需要历史与跨资源关系，不能放在创建请求的同步关键路径里；因此 Config 是**事后检测**，规则评估结果可发 EventBridge/SNS，修复动作通过 **SSM Automation 文档**执行（官方 remediation 文档明确写“Config applies remediation using AWS Systems Manager Automation documents”）。检测与执行分离带来两个好处：Config 专注配置模型，SSM 专注“怎么改资源”，修复可复用既有 runbook、支持审批和重试。因此 Q76（创建时强制加密）不能用 Config 规则，Q133（集中看板）需要 Config + Security Hub，Q228（自定义规则 Lambda 没被调用）先修 Lambda resource policy。
> 文档：[What Is AWS Config](https://docs.aws.amazon.com/config/latest/developerguide/WhatIsConfig.html)、[Remediation](https://docs.aws.amazon.com/config/latest/developerguide/remediation.html)

### 2.5.3 Systems Manager：为什么 Agent 主动出站
SSM 面向 AWS、on-prem、edge、multicloud 节点；节点可能在私网，不能要求开放入站端口。因此 SSM Agent 在节点上运行并**主动出站**连 SSM 服务端点拉任务；身份用 EC2 instance profile 或 Hybrid Activation + service role（不给长期 access key）。补丁影响业务，所以 Patch Manager 把“补丁基线（打什么）”与 Maintenance Window（何时打）分离；一个 custom baseline 可以同时包含默认 OS 仓库与自定义仓库，执行 `AWS-RunPatchBaseline` 时用 `BaselineOverride` 指定（Q333）。Run Command 一次性、State Manager 持续维持 Association、Automation 多步骤 runbook、Inventory 采集清单。Parameter Store 被设计为配置参数存储，不承担密钥自动轮换；Q433 把密钥放 Secrets Manager，应用再通过 Parameter Store 保留路径 `/aws/reference/secretsmanager/...` 引用（官方 retrieving secrets 文档）。
> 文档：[SSM 概览](https://docs.aws.amazon.com/systems-manager/latest/userguide/what-is-systems-manager.html)、[Hybrid/multicloud](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-managedinstances.html)、[Patch Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager.html)

### 2.5.4 CloudFormation：为什么既有声明式，又有 signal / Hooks
CloudFormation 通过模板/栈状态机管理资源依赖与回滚，但控制面看不到实例内 UserData 是否成功，所以有了 `cfn-init`（按 `AWS::CloudFormation::Init` metadata 执行）、`cfn-hup`（监听 metadata 变化重放）和 `cfn-signal`（回传 SUCCESS/FAILURE）；配合 `CreationPolicy`/`UpdatePolicy`（如 `AutoScalingRollingUpdate` + `WaitOnResourceSignals`）让栈等待结果。UserData 只在首次启动执行，所以改模板不会自动更新运行中实例（Q80/Q196），且没有 signal 时栈会 `UPDATE_COMPLETE` 但应用失败（Q112）。Hooks/Guard 在 provider 创建/更新资源前校验属性，是 CloudFormation 路径上的预防控制（Q447），无法拦控制台直接创建；drift detection 只对比模板与实际资源、故意只读不自动修改（Q133）；StackSets 用 service-managed 权限借助 Organizations 自动部署到现有与未来账户（Q382/Q63）。
> 文档：[UpdatePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatepolicy.html)、[cfn helper scripts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-helper-scripts-reference.html)、[Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-are-cloudformation-hooks.html)、[Drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html)

### 2.5.5 其他相关服务的设计动机
- **S3 复制/MRAP/RTC**：异步复制需版本控制；规则默认只复制新对象，存量用 Batch Operations；RTC 提供 15 分钟 SLA；MRAP 底层是 Global Accelerator 全局端点 + 路由切换。见 [S3 replication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication.html)、[RTC](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-time-control.html)、[MRAP](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPoints.html)。
- **CodePipeline 执行模式**：并发执行需要冲突策略——PR 用 PARALLEL 快速反馈，主分支用 QUEUED 保证顺序，SUPERSEDED 会取消旧执行。见 [Execution modes](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-execution-modes.html)。
- **CodeDeploy 标签组**：组内 OR、组间 AND，既支持按单个标签粗选，也支持多个维度交集精细圈定。见 [Tagging instances](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-tagging.html)。
- **EKS Pod Identity**：用 EKS Auth + 节点 Agent 发角色凭证，避免每集群 OIDC provider 与 trust 配置，一个角色可复用多个集群。见 [Pod Identity](https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html)。
- **Lambda + SQS / RDS Proxy**：Lambda 无限横向扩展会打爆数据库连接 → RDS Proxy 池化；SQS 整批失败重试会产生重复 → `ReportBatchItemFailures` 只重试失败项。见 [RDS Proxy](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html)、[Lambda SQS](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html)。

---

## 2.6 AWS Control Tower：解决什么问题，和 SCP / Config / SSM / CloudFormation 什么关系

**它解决什么问题**：企业要快速建立一个安全、合规、可扩展的**多账户 landing zone**：不用手工逐个账户创建基线（CloudTrail、Config、日志归档、IAM Identity Center、OU、角色、KMS、S3 日志桶），又能提供**标准化账户工厂**和**组织级护栏（controls）**，并持续检测账户/OU 偏离基线（drift）。

**它不是某一个服务的替代品，而是编排器**：

| 组成 | 作用 | 依赖/关联服务 |
|---|---|---|
| **Landing zone** | 建立多账户基础环境：组织 OU 结构、管理账户、日志归档账户、审计/安全账户、基线资源与角色 | Organizations、CloudTrail（组织跟踪到日志归档）、AWS Config（记录器/规则）、IAM Identity Center、S3/KMS、CloudFormation |
| **Controls（旧称 guardrails）** | 按 OU 强制/检测安全合规规则：预防型=**SCP**；检测型=**Config 规则**；主动控制=**CloudFormation Hooks/Guard** | SCP、AWS Config、CloudFormation Hooks、CloudFormation Guard |
| **Account Factory** | 用标准化模板自助创建/更新/纳管账户（网络配置、基线、OU 归属） | Service Catalog、CloudFormation、Organizations |
| **Drift detection / Dashboard** | 检测 OU/账户是否偏离 landing zone 基线并集中展示合规状态 | Organizations、CloudTrail、Config、Control Tower 管理账户 |
| **CfCT（Customizations for AWS Control Tower）** | 用 CloudFormation 模板 + Service Catalog 产品做 OU 级自定义基线，Q163 | CloudFormation、Service Catalog、Organizations |
| **AFT（Account Factory for Terraform）** | 用 Terraform 管理账户工厂/账户定制；Q19 通过 `aft_feature_enterprise_support` feature flag 设置 Enterprise Support | Terraform、Organizations、Control Tower |

**与四件套的关系**：

- **与 SCP**：Control Tower 的**预防型 controls 底层就是 SCP**，由控制塔在 OU/账户上管理；你仍可额外挂自定义 SCP。SCP 本身只限权不授权、不影响管理账户；Control Tower 的管理账户也是 Organizations 管理账户，不要把业务负载放进去。
- **与 AWS Config**：Control Tower 的**检测型 controls 底层是 Config 规则**，landing zone 在账户中启用 Config 记录器；Config 仍负责配置历史、合规评估与 remediation（可调 SSM Automation）。Config 不阻止创建；Control Tower controls 也不会自动替你修复所有问题，修复仍要 remediation/事件驱动。
- **与 Systems Manager**：Control Tower 管账户/OU 级别基线与护栏，**不负责给 EC2 打补丁或跑命令**；账户建好后，EC2/on-prem 节点运维仍由 SSM（Patch Manager、State Manager、Run Command、Automation、Inventory）完成。Config 自动修复可调用 SSM Automation。
- **与 CloudFormation**：Account Factory 与 CfCT 用 CloudFormation/Service Catalog 部署账户基线；主动控制（proactive controls）底层是 CloudFormation Hooks/Guard，在 CloudFormation 部署前拦截不合规资源。但 Control Tower 不会拦截控制台/CLI 手工创建的资源（那是 SCP/IAM/服务策略）。
- **与 IAM Identity Center**：Control Tower landing zone 会启用 Identity Center，用 permission sets 把中央用户/组映射到各账户角色；用户不需要在各账户建 IAM 用户，也不需要长期 access key。
- **与 StackSets**：需要把自定义模板推到现有+未来账户时，StackSets（service-managed + auto deployment）是通用机制；Control Tower 的 Account Factory/Controls 走自己的受管流程。Q382 问“跨所有现有与未来账户统一 IAM 基线”选 StackSets service-managed；Q66 要保留账户管理员编辑自有 CloudTrail/Config 的自由、只保护基线选 StackSets+SCP 而不是只靠 Control Tower。
- **与 SSM/Config/SCP/CFN 的决策口诀**：**Control Tower = 多账户开局+护栏编排；SCP = 拒绝 API；Config = 检测合规；SSM = 节点运维；CloudFormation = 模板部署/账户工厂底层**。

**Control Tower 常见配置/排错点**：
- Landing zone 必须在**某个 home region** 启用，选定的 region 会部署基线资源；
- 账户必须通过 Account Factory/注册流程纳入 Control Tower 才能被 OU controls 管理；
- 检测型 controls 需要 Config 启用；修改 Config recorder 可能导致 Config drift；
- 修改 OU 结构/基线权限可能导致 Control Tower drift；需要“re-register OU”或修复基线；
- 自定义基线优先用 **CfCT**（CloudFormation + Service Catalog）或 **AFT**（Terraform），不要手工改 Control Tower 托管资源；
- Q19：AFT 新账户 Support plan 变成 Basic 时，设置 `aft_feature_enterprise_support = True` 并重新部署 AFT；不要靠 Config conformance pack/Support ticket。
- Q163：Control Tower 自定义产品：创建 Service Catalog product + CloudFormation template + `AWSControlTowerBlueprintAccess` role（信任 `AWSControlTowerAdmin`，附 `AWSServiceCatalogAdminFullAccess`），启用 CfCT 部署；不是在管理账户直接给所有账户建 StackSet。

> **官方文档**：[Control Tower 概览](https://docs.aws.amazon.com/controltower/latest/userguide/what-is-control-tower.html)、[Controls/guardrails](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)、[Account Factory](https://docs.aws.amazon.com/controltower/latest/userguide/account-factory.html)、[CfCT](https://docs.aws.amazon.com/controltower/latest/userguide/cfct-overview.html)、[Landing zone 架构](https://docs.aws.amazon.com/controltower/latest/userguide/lz-architectures.html)

---

## 3. 最容易混淆的两两对比

### 3.1 SSM vs Config

| 问题 | 选 SSM | 选 Config |
|---|---|---|
| 在 EC2 / on-prem 上安装补丁 | ✅ Patch Manager + Maintenance Window | ❌（可以检测补丁合规，不负责安装） |
| 在节点上执行脚本/命令 | ✅ Run Command | ❌ |
| 持续维持节点上的软件/配置关联 | ✅ State Manager | ❌ |
| 检测某个 S3 桶是否公开/加密、EBS 是否加密、SG 是否开放 22 | ❌ | ✅ Config rule |
| 保存资源配置历史 7 年 | ❌（Inventory 只存清单；Resource Data Sync 不是合规历史） | ✅ 配置历史保留最长 7 年 |
| 自动修复不合规资源 | 作为 **remediation 的执行体**（Automation runbook） | ✅ 规则 + remediation action 触发 SSM |
| 收集安装应用清单 | ✅ Inventory | ❌ |
| 自动轮换密钥 | ❌ Parameter Store 无自动轮换 | ❌（Secrets Manager 做） |

**联合出题方式**：Q4/Q308 的“Config 规则 + 自动修复 + 最少开发量”= **Config 负责发现，SSM Automation 负责改**；Q470 “Inventory 采集 + 7 年历史”= **SSM Inventory + Config**。

### 3.2 Config vs SCP vs CloudFormation Hooks

| 需求 | Config | SCP | CloudFormation Hooks |
|---|---|---|---|
| 阻止任何人调用某 API（含控制台/CLI） | ❌ | ✅（成员账户 IAM 主体；管理账户不受限） | ❌（只管 CFN 路径） |
| 阻止通过 CloudFormation 创建不合规资源（如实例类型/加密属性） | ❌（事后检测） | 可拦 API，但不针对模板属性语义；看题意 | ✅ 部署前拦截，失败 Mode=Fail |
| 资源已存在，检测是否合规并保留历史 | ✅ | ❌ | ❌ |
| 组织级统一基线/合规报告 | ✅ Organization rule / conformance pack / aggregator | ❌（它是权限策略，不是合规评估） | 配合 Control Tower proactive controls 可组织级 |
| 自动修复已存在的不合规资源 | ✅ remediation → SSM Automation | ❌ | ❌ |
| 限制可使用 AWS 区域 | ❌ | ✅ `aws:RequestedRegion` 或 Deny 非全球服务 | ❌ |
| 保护资源不被删除/修改 | ❌（只能发现后补救） | ✅ Deny 对应修改/删除 API | ❌ |

**判断顺序**：
1. 题干出现 **“prevent / prohibit / deny / must not be able to” + 任何入口** → 优先 **SCP**（组织级）或 IAM/资源策略（账户内）。
2. 题干出现 **“through CloudFormation / stack deployment 时必须拦截不合规属性”** → **CloudFormation Hooks / Guard**。
3. 题干出现 **“detect / identify / mark noncompliant / compliance history / audit existing resources / dashboard”** → **AWS Config**（+ Security Hub 做汇总看板）。
4. 题干出现 **“automatically remediate after detection”** → Config remediation + SSM Automation。
5. 题干出现 **“install patches / run command on EC2 & on-prem / inventory”** → **SSM**。

### 3.3 SCP vs IAM 身份策略 vs 权限边界 vs 资源策略

| 工具 | 作用点 | 能否授予权限 | 能否限制权限 | 备注 |
|---|---|---|---|---|
| **IAM identity policy** | 用户/组/角色 | ✅ | 可写 Deny 但只作用于该实体 | 账户内主要授权方式 |
| **IAM resource policy** | 资源（S3 桶、KMS key、Lambda、API GW、SQS/SNS…） | ✅（可直接跨账户/匿名授权） | 可 Deny | Q331 API GW VPC 限制、Q233 Lambda invoke by S3/Config、Q221 S3 IP 限制、Q239 KMS key policy |
| **Permissions boundary** | 单个 IAM 用户/角色 | ❌（只设上限，不授权） | ✅ 上限 | 不能限制其他主体修改该角色（Q26 D 错）；附加到调用者/工作负载角色才有意义 |
| **SCP** | Organizations root/OU/账户内所有 IAM 主体 | ❌（Allow 只是通过） | ✅ 组织级上限 | 管理账户不受限；不能挂到 IAM 身份；Allow-list 需移除 FullAWSAccess |
| **Role trust policy** | 谁能 assume 这个角色 | 间接（允许 assume） | 限制 assume 主体 | 方向：目标账户角色信任来源账户（Q29、Q125、Q247） |
| **Session policy** | AssumeRole 临时会话 | ❌ | ✅ 收窄会话 | 与角色身份策略交集 |

### 3.4 Config vs CloudTrail vs EventBridge vs Security Hub

| 服务 | 回答什么问题 | 典型错题 |
|---|---|---|
| **CloudTrail** | **谁**在什么时候调用了什么 API？请求参数/来源 IP/结果 | Q289 组织跟踪 + S3 data events + Athena；Q230 org trail → CloudWatch Logs metric filter 告警 |
| **AWS Config** | 资源当前/历史**配置状态**、是否合规 | Q4/Q52/Q133/Q308 |
| **EventBridge** | 根据事件/计划**路由到目标**（Lambda/SNS/Step Functions/SSM） | Q237 规则加 log group + SQS standard DLQ；Q471 Glue 完成事件→SNS；Q123 AWS Health→Slack |
| **Security Hub** | 聚合多来源安全发现、按标准打分、集中看板 | Q133 集中 dashboard；Q170 汇总组织 finding；Q480 检测靠 GuardDuty，不是 Security Hub |
| **GuardDuty** | 威胁检测（异常行为、加密货币挖矿、恶意 IP） | Q480 挖矿 finding→EventBridge→Lambda terminate |
| **Inspector** | 漏洞扫描（EC2/ECR/Lambda 软件包漏洞） | Q312 ECR enhanced scanning 底层是 Inspector；Q52 不是 Inspector（配置合规） |
| **Macie** | S3 敏感数据发现与分类 | Q169 费用优化：排除 CloudTrail 日志桶、只扫描 production tag 对象 |
| **Firewall Manager** | 组织级统一管理 WAF/Shield/SG/NACL/DNS 防火墙策略 | Q8 自动给新建 ALB/API GW 关联 WAF Web ACL |
| **IAM Access Analyzer** | 权限分析：未使用权限、外部访问、策略校验、生成最小权限策略 | Q186 找出已使用服务写 SCP allow-list；Q320 不是用来找 top API 调用者 |

---

## 3.5 安全与治理六件套速查：Trusted Advisor / Inspector / Macie / GuardDuty / Guardrail / CloudTrail

> 先把名字写对：**Trusted Advisor**、**Amazon Inspector**、**Amazon Macie**、**Amazon GuardDuty**、**Guardrail（AWS 术语里通常指 AWS Control Tower 的控制/护栏）**、**AWS CloudTrail**。它们不是互相替代关系，而是各看一个维度。

| 服务 | 一句话 | 解决什么问题 | 看什么数据/对象 | 输出去哪 | 不做什么 | 典型题干 / 错题 |
|---|---|---|---|---|---|---|
| **Trusted Advisor** | 账户“体检 + 最佳实践顾问” | 账户有没有成本浪费、安全缺口、容错/性能问题、**服务配额快满了** | 账户级检查项：成本、性能、安全、容错、服务限制、运营卓越 | 控制台检查结果；Support API 可刷新；EventBridge 事件可自动化通知 | 不是配置历史（Config）、不是威胁检测（GuardDuty）、不是 AWS 服务健康公告（AWS Health） | “资源接近 service limits 通知第三方 API” → 定时 `RefreshTrustedAdvisorCheck` + EventBridge 事件 → Lambda（Q182） |
| **Amazon Inspector** | 工作负载“漏洞扫描器” | EC2/ECR/Lambda 里有没有已知软件漏洞、网络暴露风险 | EC2 实例（SSM 管理）、ECR 镜像、Lambda 函数代码包；CVE/软件包/网络可达性 | Findings → EventBridge / Security Hub / 控制台 | 不是资源配置合规（Config）、不是运行时威胁检测（GuardDuty）、不是 S3 敏感数据发现（Macie） | “ECR 私有仓库定期漏洞扫描” → 开启 **enhanced scanning**（由 Inspector 驱动，Q312）；Q238 镜像先扫描再晋级 |
| **Amazon Macie** | S3“敏感数据发现与分类” | S3 桶里有没有 PII、凭证、财务等敏感数据以及桶是否过度公开/未加密 | S3 桶、对象内容、桶安全属性（访问/加密/共享） | Sensitive data findings / policy findings → EventBridge / Security Hub | 不扫容器/主机漏洞（Inspector）、不做 API 威胁检测（GuardDuty）、不替代 Config 合规规则 | “优化 Macie 成本” → 排除 CloudTrail 日志桶、收窄扫描对象范围（Q169） |
| **Amazon GuardDuty** | 托管“威胁检测” | 账户/工作负载是否被入侵或异常活动：加密货币挖矿、异常 API、恶意 IP/DNS、凭证泄露等 | CloudTrail 管理事件、VPC Flow Logs、DNS 日志、EKS 审计日志、S3 数据事件、Runtime Monitoring 等 | Findings → EventBridge / Security Hub / 控制台 | 不阻止操作（不是 SCP/Hook）、不输出资源配置历史（Config）、不扫描镜像漏洞（Inspector） | “发现 EC2 挖矿立即终止” → GuardDuty finding → EventBridge → Lambda terminate（Q480）；Security Hub 只是聚合 |
| **Guardrail（护栏）** | 不是单一产品名；通常指 **Control Tower controls（旧称 guardrails）** 或组织级 SCP/Config 等护栏 | 在大规模多账户组织中设立不可绕过的安全/合规边界 | 组织/OU 级；预防型用 SCP，检测型用 Config 规则，主动型用 CloudFormation Hooks/Guard | Control Tower 控制状态/合规面板；SCP 直接拒绝 API；Config 记录不合规 | “guardrail”不是日志/威胁检测服务；Control Tower 也不是单一 SCP，而是 landing zone + controls + Account Factory 的组合 | 限制 Region/强制加密/保护基线 → SCP（Q184/Q356/Q26）；组织级检测不合规 → Config organization rule（Q52）；CFN 部署前拦截 → Hooks（Q447） |
| **AWS CloudTrail** | “API 调用审计日志” | 谁在什么时候、从哪里、对什么资源、做了什么 API 调用；用于审计/取证/合规 | 管理事件（默认）、数据事件（S3 对象/Lambda 调用等，需开启且额外计费）、Insights 事件 | Trail 投递到 S3 / CloudWatch Logs；控制台 Event history 90 天；CloudTrail Lake 可 SQL 查询 | 不保存资源当前配置状态（Config）、不做威胁检测（GuardDuty 会消费它）、不阻止 API | “谁在 S3 上用了 CLI 访问” → 组织跟踪 + 开启 S3 data events + Athena（Q289）；root 登录告警 → org trail → CloudWatch Logs metric filter/alarm（Q230） |

### 3.5.1 它们各自的“设计动机”一句话

- **Trusted Advisor**：账户级最佳实践检查需要跨服务汇总且不能阻塞业务，所以是**定期评估 + 建议**；配额检查靠它刷新 + EventBridge 事件自动化。
- **Inspector**：漏洞是软件包/镜像层的持续风险，需要扫描代理或镜像仓库集成；与 ECR enhanced scanning 配合，把“扫描”变成推送后自动持续行为。
- **Macie**：S3 是数据湖主体，敏感数据发现必须基于内容 ML/模式匹配；按扫描数据量计费，所以题目考成本优化（排除日志桶、只扫特定范围）。
- **GuardDuty**：不需要在每台机器装安全代理就能从日志/网络/API 行为中识别威胁；检测到 finding 后通过 EventBridge 驱动自动响应，而不是自己直接改资源。
- **Guardrail**：AWS Control Tower 把组织最佳实践分成**预防性（SCP/主动控制）**、**检测性（Config 规则）**、**主动控制（CloudFormation Hooks）**；它们只在 organization/OU 层生效，所以不要把它当单个日志服务。
- **CloudTrail**：审计需要不可否认的 API 事件记录，所以默认开启管理事件、组织跟踪集中投递到管理账户，数据事件按需开启；它是“事后审计”，不是“事前阻止”。

### 3.5.2 题干关键词 → 一眼选对

| 题目在问 | 选 |
|---|---|
| 账户的服务配额/最佳实践检查、成本优化建议 | **Trusted Advisor** |
| EC2/ECR/Lambda 的 CVE 漏洞、镜像扫描 | **Inspector**（ECR enhanced scanning 底层就是它） |
| S3 里有没有 PII/敏感信息、Macie 成本优化 | **Macie** |
| 检测挖矿/异常 API/恶意 IP/凭证泄露等威胁 | **GuardDuty** |
| 组织级禁止某 API/区域/未配置 → 事前拦截 | **SCP**（Control Tower 预防型 guardrail） |
| 资源是否合规、配置历史、自动修复 | **AWS Config** |
| 谁调用了 API、谁删了资源、root 登录审计 | **CloudTrail** |
| 多来源安全 findings 聚合、安全标准评分看板 | **Security Hub**（聚合层，不是检测源） |
| 组织级统一 WAF/SG/NACL 策略 | **Firewall Manager** |

### 3.5.3 最容易混的三组

1. **Inspector vs GuardDuty**：Inspector 看“软件/镜像/代码有什么漏洞”；GuardDuty 看“现在有没有被攻击/异常行为”。一个偏静态漏洞面，一个偏运行时威胁。
2. **Macie vs Config vs Inspector**：Macie 看 S3 **内容是否敏感**；Config 看**资源配置是否符合规则**；Inspector 看**软件包漏洞**。
3. **CloudTrail vs Config vs GuardDuty**：CloudTrail 是**API 审计原始记录**；Config 是**资源配置状态与合规历史**；GuardDuty 是**基于日志/流量做威胁检测**。GuardDuty 会消费 CloudTrail 事件，但不等于 CloudTrail。

**官方文档**：
- [Trusted Advisor](https://docs.aws.amazon.com/awssupport/latest/user/trusted-advisor.html)
- [Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html)
- [Amazon Macie](https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html)
- [Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/what-is-guardduty.html)
- [AWS Control Tower controls（guardrails）](https://docs.aws.amazon.com/controltower/latest/userguide/controls.html)
- [AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html)

---

## 4. 题干关键词 → 服务决策表（30 秒判断）

| 题干出现 | 首选 | 不该选 |
|---|---|---|
| “restrict which Regions can be used” / “prevent deletion” / “deny outside org” / “only approved services” | **SCP**（+ CloudTrail/Logs 做告警） | Config、IAM boundary、Control Tower 单独 |
| “enforce all S3 uploads use KMS” / “deny s3:PutObject unless…” | **SCP**（组织跨账户强制） | Config conformance pack（只能检测通知）、EventBridge 告警 |
| “protect baseline CloudTrail/Config resources from account admins, but allow own trails” | **CloudFormation StackSets + SCP**（基线/护栏） | Control Tower 一刀切、仅 stack policy |
| “create resources only if approved EC2 instance type through CloudFormation stacks” | **CloudFormation Guard Hook** | Config desired-instance-type、SCP（除非题干强调 API 层） |
| “detect noncompliant resources, retain configuration history, automatically remediate” | **AWS Config rules + SSM Automation remediation** | CloudTrail+Athena、CFN drift detection、Lambda 定时扫描 |
| “custom Config rule Lambda not running” | **Lambda resource policy allow Config invoke** | Lambda execution role、SNS policy、ECR policy |
| “patch on-prem + EC2 during maintenance window” | **SSM Patch Manager + Hybrid Activation + Maintenance Window** | Lambda/EventBridge 每小时、IAM access key、Inspector |
| “catalog installed applications + 7-year history” | **SSM Inventory + AWS Config** | 仅 Inventory（无 7 年合规历史）、仅 Config（不采集安装清单） |
| “account admin creates bucket without encryption; must encrypt at creation, AES-256” | **IAM/SCP deny CreateBucket unless condition** | Config rule remediation、Lambda 定时扫描 |
| “delete S3 bucket fails because not empty, stack deletion hangs” | **Custom resource Lambda on Delete empties bucket** | DeletionPolicy Empty（不支持）、WebsiteConfiguration |
| “stack UPDATE_COMPLETE but app failed to start after user data changed” | **cfn-init/cfn-hup + cfn-signal + WaitOnResourceSignals** | ALB health check alarm alone、ASG lifecycle hook alone |
| “CloudFormation template changed UserData, running EC2 not updated” | **cfn-init/cfn-hup 或 SSM State Manager association** | 重启栈/新建 launch template（不适用于已经运行实例）、UserData 重跑 |
| “grant developers ability to deploy CFN stacks with least privilege while service role has resource perms” | **CloudFormation service role + iam:PassRole** | 给开发者 AdministratorAccess/cloudformation:* |
| “cross-account CodePipeline CFN action access denied with aws/s3 KMS key” | **Customer managed KMS key policy + target roles + bucket policy** | 改 AWS managed key policy（不能改）、仅给 SCP |
| “artifact built in Account B, next Build in Account C fails, pipeline in A” | **在 A 中增加中转动作重新发布 artifact** | 给 C 的 CodeBuild 加权限即可 |
| “ECS integration test after build, least overhead” | **CodeBuild 产出 imagedefinitions.json + CodePipeline ECS deploy + Lambda API test** | CodeDeploy action + appspec、S3 script action |
| “S3 cross-region replicate all objects incl. existing; failover within 15 min” | **CRR + RTC + S3 Batch Operations（存量）+ MRAP + SubmitMultiRegionAccessPointRoutes** | Transfer Acceleration、Route 53 ARC routing control、AWS Batch |
| “File Gateway doesn't show objects written directly to S3” | **Lambda 定时调用 RefreshCache** | S3 SRR、Transfer SFTP |
| “S3 access pattern / top users & roles across org” | **S3 server access logging→Athena；CloudTrail org trail→Athena** | Storage Lens、IAM Access Analyzer、QuickSight alone |
| “Lambda function not triggered by S3 event notifications” | **Lambda resource policy 允许 S3 invoke**（或 SQS 目标） | 给执行角色加 S3 权限、S3 bucket policy alone |
| “EC2 memory utilization alarm” | **CloudWatch agent 采集内存自定义指标 + alarm** | 默认 CloudWatch 指标、target group 健康检查间隔 |
| “predict sudden changes in WAF blocked traffic, tune rules” | **Logs metric filter on blocked requests → custom metric → CloudWatch anomaly detection** | 静态阈值 alarm、Logs Insights anomaly detector alone |
| “VPC flow logs anomaly detection managed ML” | **CloudWatch Logs subscription → Firehose → S3 → Lookout for Metrics** | 自写 Lambda 异常检测、Kinesis Data Analytics SQL |
| “ECS Fargate JVM thread scaling metric on port 9404” | **CloudWatch agent sidecar scrape → alarm/step scaling 或 ADOT→AMP→target tracking** | metric filter on logs、VPC endpoint |
| “EKS Pod Identity access denied/config” | **EKS Auth API 可达 + Pod Identity Agent add-on + node role permissions** | OIDC provider（那是 IRSA）、STS endpoint alone |
| “EKS node fails join cluster, subnets…” | **检查 VPC 子网与 172.17.0.0/16 重叠** | kubeconfig、IAM OIDC |
| “Lambda Aurora connection quota exhausted / S3 same-prefix PUT slow / CPU intensive” | **RDS Proxy + increase Lambda memory + distribute S3 prefixes** | read replica alone、API Gateway、NLB |
| “SQS Lambda duplicate processing after partial batch failure” | **ReportBatchItemFailures in FunctionResponseTypes** | batch size=1、visibility timeout |
| “GuardDuty crypto mining terminate EC2 immediately with least dev” | **GuardDuty finding → EventBridge → Lambda terminate** | Security Hub as detector、VPC Flow/Athena、Route 53 logs |
| “EC2 hardware failure auto recover preserving EBS” | **CloudWatch StatusCheckFailed_System alarm → EC2 recover action** | ASG lifecycle hook、NetworkOut alarm |
| “Secrets must auto rotate every 60 days, accessed via Parameter Store” | **Secrets Manager rotation → Parameter Store reserved reference path** | Parameter Store auto rotation（不支持）、Lambda 自建轮换 |

---

## 5. 用本次错题练判断（10 道典型题）

> 先遮住答案，说出你的选择与理由，再看解析。

1. **Q174**：root SCP allow all，child OU SCP allow only DynamoDB/Lambda deny others；子 OU 账户的 Admin 用户启动 EC2 被拒。改什么？
   - **答 C：更新 child OU 的 SCP 允许 EC2。** SCP 每层交集；在账户上再挂新 SCP 不会扩大交集；IAM Policy 加 EC2 也无效。
2. **Q186**：用 IAM Access Analyzer 支持只使用“当前活跃的服务”，要最小权限 SCP。
   - **答 A：建 allow-list SCP → 建新 OU → 账户移入 → SCP 挂新 OU → 分离 FullAWSAccess。** 不能挂管理账户；不能只挂 SCP 不移除 FullAWSAccess（否则 FullAWSAccess 仍允许所有）。
3. **Q356**：确保组织所有 S3 PutObject 使用 KMS 加密。
   - **答 D：SCP deny `s3:PutObject`，条件 `s3:x-amz-server-side-encryption` != `aws:kms`，挂 root。** Config 只能检测+通知，不能阻止；`s3:CreateBucket` 不是上传对象动作。
4. **Q26**：审计应用 IAM role 不能被除可信管理员外任何人修改/删除。
   - **答 A：SCP Deny 修改审计角色 + 条件放行可信管理员，挂 root。** Permissions boundary 挂到被保护角色只限制它自己的权限，不阻止别人改它。
5. **Q447**：新账户里开发者只能用批准的 EC2 实例类型创建 CloudFormation 栈。
   - **答 D：CloudFormation Guard rule + 在该账户激活 Guard Hook。** 事前拦截 CFN 操作；Config 是事后检测；SCP 是 API 级不是因为题干明确 CFN stacks 模板校验。
6. **Q4**：EBS 卷必须都有 `Backup_Frequency` tag；存量漏打；必须至少 weekly。
   - **答 B：Config 托管规则检测 EC2::Volume 无该 tag 不合规 → remediation 调 SSM Automation runbook 打 weekly。** 自建 custom rule 开发量大；CloudTrail EventBridge 只捕新卷事件、不补存量。
7. **Q228**：Config 自定义 Lambda 规则评估时 Lambda function fails to run。
   - **答 A：修改 Lambda resource policy 授予 AWS Config 调用权限。** 执行角色权限不会让 Config 有 invoke 权限；SNS/ECR policy 无关。
8. **Q470**：采集 on-prem+EC2 已安装应用清单，保留历史变化 7 年，最低运维。
   - **答 C：SSM Agent + Inventory 采集 + AWS Config 记录历史（保留 7 年）。** Resource Data Sync 到 S3 只存清单数据，不提供 Config 式资源变更历史与合规视图。
9. **Q333**：Amazon Linux + 自定义应用补丁仓库，同时用默认 OS 仓库和自定义仓库，最低工作量。
   - **答 A：一个 custom patch baseline 包含默认 OS 仓库 + 自定义仓库；RunPatchBaseline + BaselineOverride API。** 两个 baseline 需要切换/管理；yum 手工命令/DC 不合要求。
10. **Q133**：组织内 CFN 强制，但生产支持团队可在控制台改资源；要近实时识别不合规并在 15 分钟内自动修复、集中仪表盘+时间戳。
    - **答 C：所有账户开 Config recorder + Security Hub（--no-enable-default-standards）+ managed/custom rules + conformance packs 自动修复 + Security Hub 管理账户 dashboard。** CFN drift detection 只检测 CFN 管理资源且不自动修；CloudTrail→Athena 延迟和开发量大。

---

## 6. 自测 12 题（只写答案）

1. 要阻止组织所有成员账户在非美区域创建资源，且要告警越界活动：____ + ____。
2. 要检测 EC2 是否开放 SSH 0.0.0.0/0 并自动删除：____ + ____。
3. 要通过 CloudFormation 部署阻止未批准的实例类型：____。
4. 要管理 on-prem 服务器补丁并只在非业务时间执行：____ + ____。
5. CloudFormation 改 UserData 后运行中实例没生效：____ + ____。
6. S3 对象上传必须是 KMS 加密，阻止不合规上传：____。
7. 谁修改了生产安全组、保留 1 年以上并查询：____。
8. 组织内多账户想一个看板汇总安全合规发现：____。
9. 要让开发者部署 CloudFormation 但开发者无资源权限：____。
10. 新账户加入组织后自动获得 CloudTrail/Config 基线：____。
11. 需要 7 年资源配置历史：____。
12. 需要采集已安装应用清单但不需要合规评估：____。

**参考答案**：
1. SCP（`aws:RequestedRegion`/Deny）+ CloudTrail 全区域→CloudWatch Logs metric filter/alarm
2. AWS Config 托管规则 + remediation（SSM Automation + Lambda）
3. CloudFormation Guard Hook
4. SSM Hybrid Activation/SSM Agent + Patch Manager + Maintenance Window
5. cfn-init + cfn-hup（或 SSM State Manager Association）
6. SCP Deny `s3:PutObject` 条件 `s3:x-amz-server-side-encryption` `aws:kms`
7. CloudTrail（组织跟踪/投递 S3）+ Athena/CloudWatch Logs
8. Security Hub（管理账户/委派管理员聚合）
9. CloudFormation service role + developer `iam:PassRole`
10. CloudFormation StackSets（service-managed + auto deployment）
11. AWS Config（配置历史最长 7 年）
12. SSM Inventory

---

*配套：`01_高频错题复盘.md`、`03_未作答新考点评估与学习材料.md`、`06_错题选项逐项解析.md`、`07_AWS设计背景与文档索引.md`、主工作簿 `16_易混服务对比` / `18_AWS设计背景与文档索引`。*
