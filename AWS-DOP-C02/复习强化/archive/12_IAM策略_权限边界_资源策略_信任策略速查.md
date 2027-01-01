# IAM 策略、权限边界、资源策略、信任策略速查：到底谁限制谁？

> 这页专门解决“权限边界（permissions boundary）、IAM policy、resource policy、trust policy、SCP、session policy 到底有什么区别”的混乱。先看类比，再看表，最后看求值公式和错题。

## 0. 一张生活化类比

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

## 1. 六种策略/限制对象总表

| 类型 | 挂在哪 | 作用是授予还是限制 | 典型用途 | 不代表什么 |
|---|---|---|---|---|
| **Identity-based policy** | IAM 用户 / 组 / 角色 | 授予该主体权限 | 给角色授予 S3 读、EC2 启动权限 | 不能定义“谁能 assume 这个角色” |
| **Resource-based policy** | 资源本身（S3 桶、KMS key、Lambda、SQS/SNS、ECR repo、API Gateway 等） | 授予对资源的访问（可含 Deny） | 桶策略允许跨账户读；Lambda resource policy 允许 S3/Config 调用；KMS key policy 允许角色解密 | 不等于角色身份策略；很多服务跨账户要资源策略 + 身份策略/信任策略配合 |
| **Role trust policy** | IAM 角色（属于 resource-based policy 的特殊形式） | 只定义**谁能 AssumeRole** | 应用账户角色信任服务账户 CodePipeline role；信任 `codebuild.amazonaws.com`、`lambda.amazonaws.com` | **不定义** assume 后能做什么；assume 后要看角色的 identity policy |
| **Permissions boundary** | IAM 用户/角色（不能挂组） | **只限制**，不授予 | 给角色设最大权限上限，防止权限扩散 | 不能阻止别人修改这个角色；不是 SCP，不覆盖整个账户 |
| **SCP** | Organizations root / OU / member account | **只限制**，不授予；每层 Allow 求交集 | 限制 Region、强制加密条件、保护基线资源、allow-list 服务 | 不授予权限；管理账户不受限；不能挂 IAM 用户/组/角色 |
| **Session policy** | AssumeRole / GetFederationToken 临时会话 | **只限制**临时会话上限 | 给一次性会话更小权限 | 不能超出角色 identity policy 来授权 |

---

## 2. 求值逻辑：显式 Deny 永远最大

### 2.1 同账户 IAM 主体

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

### 2.2 跨账户访问

典型跨账户请求（例如服务账户要访问应用账户资源）：

1. **调用方账户**：调用者 identity policy 必须允许 `sts:AssumeRole`（或直接访问资源）；
2. **目标角色 trust policy**：允许调用方 principal AssumeRole；
3. **目标角色 identity policy**：决定 AssumeRole 后能做什么；
4. **目标资源策略**：S3 桶 policy / KMS key policy / ECR repo policy 等若涉及资源访问，也要允许；
5. 两边账户的 **SCP** 和调用方边界不得阻止。

> 所以跨账户失败时按这个顺序查：**trust policy → 调用方 sts:AssumeRole → 目标角色权限 → 资源策略/KMS key policy → SCP/权限边界**。

### 2.3 权限边界 vs 资源策略的一个细节

- 权限边界限制的是**身份策略（identity-based policies）**能授予的最大权限；身份策略与权限边界取交集。
- 同账户的 **resource-based policy** 若直接授权给 IAM 用户 ARN，可以绕过身份策略/权限边界中的隐式拒绝（但显式 Deny 仍优先；对角色 ARN/角色会话还有细节差异，见 [AWS 文档](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)）。
- 考试中最常考的不是这个细节，而是：**权限边界只限制被附加的实体，不能阻止其他主体修改该角色（Q26 的坑）**。

---

## 3. 用具体场景判断该用哪个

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

## 4. 关系流程图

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

## 5. 高频陷阱（对照你的错题）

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

## 6. 一句话总结

> **Identity policy 授权“你能做什么”；resource policy 授权“谁能用这个资源”；trust policy 授权“谁能扮演这个角色”；permissions boundary/SCP/session policy 只设上限不授予；显式 Deny 永远最大。**

## 7. AWS 官方文档

- [IAM 策略求值逻辑](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [Permissions boundaries（含 resource-based policy 交互细节）](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)
- [跨账户 IAM 角色](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [IAM roles 概念](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)
- [iam:PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)
- [SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html)
- [IAM Principal 元素](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html)

---

*配套：`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`09_管理账户_服务账户_应用账户与AssumeRole.md`、`10_AWS服务关联关系与常见配置图谱.md`、`06_错题选项逐项解析.md`。*
