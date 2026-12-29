# 管理账户、服务账户、应用账户与 AssumeRole 关系速查

> 这份材料专门解决多账户题里最常见的一组混淆：**谁是 management account？谁是 service/shared services account？谁是 application/workload account？谁信任谁？谁可以 AssumeRole 谁？**
>
> 术语提醒：“service account”不是 AWS Organizations 的正式账户类型。考试里它至少有 3 种含义：
> 1. **共享服务/工具账户**（shared services / tooling / central account）——放 CI/CD、制品库、共享网络/日志工具；
> 2. **IAM 服务角色**（service role / service-linked role）——例如 CodeBuild service role、Lambda execution role、CloudFormation service role；
> 3. **Kubernetes ServiceAccount**（EKS 里的 service account）——通过 IRSA 或 EKS Pod Identity 映射到 IAM Role。
>
> 本文先讲账户级，再讲角色级和 Kubernetes service account，最后给出 AssumeRole 的完整公式和错题映射。

---

## 0. 先记住三个账户的角色（不是三个固定产品）

| 账户角色 | 常见名称 | 负责什么 | 不应该放什么 | 关键特征 |
|---|---|---|---|---|
| **管理账户** | Management account / Payer account / Root account of Organization | 创建 Organizations、邀请/创建成员账户、管理 OU、账单与付款、SCP 根策略、注册委派管理员、组织级服务集成（CloudTrail/Config/GuardDuty/Security Hub 等信任访问） | 业务工作负载、长期应用资源、日常 CI/CD 部署（尽量不放） | **唯一默认不受 SCP 限制**的账户；`organizations:CreateAccount` 等组织管理动作通常只能在管理账户执行；创建成员账户时 AWS 自动在成员账户创建 `OrganizationAccountAccessRole`，信任管理账户 |
| **服务账户** | Service account / Shared services account / Tooling account / Build account / Central account | 集中提供共享服务：CI/CD（CodePipeline/CodeBuild）、制品（S3 制品桶、ECR、CodeArtifact）、共享网络（Transit Gateway/共享 VPC）、日志/监控工具、StackSets 管理、服务目录等 | 业务数据、直接面对客户的业务负载（除特殊网络/安全账户外） | 它的角色通常需要**跨账户 AssumeRole 到应用账户**执行部署；它自己一般不是被部署目标 |
| **应用账户** | Application account / Workload account / Member account | 运行具体业务应用；按环境（dev/test/prod）或团队/OU 隔离；承载 EC2/ECS/EKS/Lambda/RDS/S3 等资源 | SCP 的组织管理权限、组织级安全工具的管理账户职责（可委托） | **被部署目标**：在应用账户中创建部署角色并配置信任策略，允许服务账户的流水线/角色 AssumeRole 进来 |

> 实际组织往往还会拆出独立的 **Log archive、Security tooling、Network、Backup** 账户，但 DOP 题最常出现的是这三类关系：管理账户做组织治理，服务账户集中构建/部署，应用账户承载业务。

### 典型账户结构

```mermaid
flowchart TD
    Root[Organizations Root] --> Mgmt[Management Account<br/>Organizations / Billing / SCP root<br/>Delegated admin registration]
    Root --> Core[Core OU]
    Core --> Shared[Service / Shared Services Account<br/>CodePipeline CodeBuild ECR/CodeArtifact<br/>Artifact S3 StackSets admin Central network]
    Core --> Log[Log Archive / Security Tooling<br/>可选：集中日志、GuardDuty/Security Hub 委派管理员]
    Root --> Workload[Workload OU]
    Workload --> Dev[Application Account - Dev]
    Workload --> Test[Application Account - Test]
    Workload --> Prod[Application Account - Prod]
    Shared -. sts:AssumeRole<br/>跨账户部署 .-> Dev
    Shared -. sts:AssumeRole .-> Test
    Shared -. sts:AssumeRole .-> Prod
    Mgmt -. OrganizationAccountAccessRole<br/>组织管理/应急 .-> Shared
    Mgmt -. OrganizationAccountAccessRole .-> Prod
```

### 管理账户的“不要”和“特殊”

- **SCP 对管理账户不生效**：SCP 限制成员账户的 IAM 主体，管理账户不受 SCP 限制。因此不能把“防止误操作”的护栏只建在管理账户上。
- **管理账户不要放业务负载**：权限最大、攻击面最敏感；最佳实践是只做组织管理、账单、委派管理员注册、根级 SCP、组织级审计。
- **创建成员账户**：AWS Organizations 创建新账户时，会在新账户自动创建 `OrganizationAccountAccessRole`（默认 `AdministratorAccess`），其信任策略允许管理账户代入；管理账户中有 `sts:AssumeRole` 权限的 IAM 角色/用户可代入它。
- **Q247 为什么 Lambda 要从管理账户搬到专用账户后仍能创建账户**：Organizations 的 `CreateAccount` 权限属于管理账户；正确做法是在管理账户创建一个有 `organizations:CreateAccount` 权限的角色，信任新账户里的 Lambda execution role，Lambda 代码里 `sts:AssumeRole` 去代入这个管理账户角色（不是在新账户开 delegated administration，而是受信角色+AssumeRole）。
- **委派管理员（Delegated administrator）**：组织可以把 GuardDuty、Security Hub、Config、Access Analyzer、Firewall Manager、IAM Identity Center、CloudFormation StackSets 等服务的日常管理委派给成员账户（例如 Security Tooling account），避免所有操作都挤在管理账户。注册委派管理员本身仍在管理账户完成。

---

### 0.1 Control Tower 与这三类账户的关系（补充）

- **Control Tower 的管理账户**就是 Organizations 的 management account；登录/启用 Control Tower 在这里完成，**不要放业务负载**。
- 启用 Control Tower 时创建/指定的 **Log archive account** 和 **Audit/Security account** 不属于普通应用账户：前者集中接收 CloudTrail/Config 日志，后者常作为 GuardDuty/Security Hub/Config 的委派管理员；应用账户在 Workload OU 下。
- Landing zone 会自动创建基线角色：管理账户侧有 `AWSControlTowerAdmin` 等；注册/创建的成员账户有 `AWSControlTowerExecution` 角色（信任 Control Tower 管理账户），用于把账户纳入管控；不要在业务代码里依赖这个角色做日常部署，日常部署仍应使用你自建的部署角色/流水线 AssumeRole。
- **Control Tower controls（旧称 guardrails）**：预防型 = SCP，检测型 = Config 规则，主动型 = CloudFormation Hooks/Guard。它们作用于 OU/账户，**不替代 SSM 的节点运维**，也不替代应用账户内的部署角色。
- 账户结构图可加一层：`Management account → Control Tower landing zone → Workload OU → Application accounts`；`Security/Audit account` 与 `Log archive account` 放 Core OU；`Service/Shared Services account` 放 CI/CD 与制品。

---

## 1. “service account”的三种含义（考试审题先分清）

### 含义 A：服务/共享服务账户（账户级）
上面的 **Service / Shared Services Account**。它的核心行为是：
- 放 CI/CD、制品、构建、集中网络/日志；
- 需要部署到应用账户时，通过 **sts:AssumeRole** 使用应用账户里的部署角色；
- 应用账户的信任策略里写的是服务账户的角色 ARN（或服务账户 ID + 条件）。
- 典型题：Q29（operations account 管理用户，向 workload account 的 SysAdmin role AssumeRole）、Q125（集中 DevOps account 的 CodeBuild 部署到应用账户 EKS）、Q121/Q463/Q464（跨账户流水线）。

### 含义 B：IAM 服务角色（service role）
不是账户，是某个 AWS 服务/工作负载使用的 IAM 角色：
- **服务角色示例**：CodeBuild service role、Lambda execution role、EC2 instance profile role、CloudFormation service role。
- **信任主体是服务**（principal 是 `codebuild.amazonaws.com` / `lambda.amazonaws.com` / `ec2.amazonaws.com` / `cloudformation.amazonaws.com`），不是具体 AWS 用户。
- **服务关联角色（Service-linked role）**：由 AWS 服务自动创建、绑定服务，名称通常 `AWSServiceRoleFor...`；删除前需要服务不再使用。
- **Organizations trusted access**：管理账户启用某个服务的 trusted access 后，该服务才能在成员账户自动创建/使用服务关联角色（例如 StackSets、Config、GuardDuty、Security Hub）。
- **Q61**：开发者没有权限创建 CloudFormation 模板里的资源 → 在管理/部署账户创建 **CloudFormation service role** 具备资源权限，开发者只需要 `iam:PassRole` 才能把该角色传给 CloudFormation 使用。注意 `iam:PassRole` 必须加条件（如 `iam:PassedToService: cloudformation.amazonaws.com`）防止 privilege escalation。
- **Q434**：CodeBuild 输出加密 → 需要 customer managed KMS key 权限属于 **CodeBuild service role**，并设置 `CODEBUILD_KMS_KEY_ID`；不要把权限错加到 CodePipeline service role。

### 含义 C：Kubernetes ServiceAccount（Kubernetes service account）
- Kubernetes 的 ServiceAccount 是 Pod 在集群里的身份，**不是 AWS 账户**。
- 给 Pod 授 AWS 权限有两种主流方式：
  1. **IRSA（IAM Roles for Service Accounts）**：EKS 集群配置 OIDC provider；IAM role 的 trust policy principal 是 OIDC provider，条件限制 `:sub` 为 `system:serviceaccount:<namespace>:<sa>`；Pod 用 WebIdentity token 换临时凭证。Q298 中 IRSA 方案需要 OIDC provider。
  2. **EKS Pod Identity**：在 EKS 创建 Pod Identity association，把 Kubernetes service account 关联到 IAM role；节点上的 **EKS Pod Identity Agent** add-on 通过 **EKS Auth API** 发凭证；不需要每集群创建 OIDC provider，角色可在多个集群复用，节点 role 要有 Pod Identity 权限（Q319）。
- Pod 拿到角色后可再 `sts:AssumeRole` 到其他账户的角色（例如应用账户的 role 信任服务账户的工具 role）；但 Pod Identity/IRSA 本身不是跨账户账户关系。

---

## 2. AssumeRole 的基本公式：谁信任谁？

### 2.1 角色代入方向：信任策略写在“被代入的角色”所在账户

假设：
- 服务账户：`111111111111`，流水线角色 `CodePipelineServiceRole`；
- 应用账户：`222222222222`，部署角色 `AppDeployRole`。

**应用账户的 `AppDeployRole`** 信任策略（trust policy）允许服务账户的流水线角色代入：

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
      "StringEquals": {
        "aws:PrincipalOrgID": "o-xxxxxxxxxx"
      }
    }
  }]
}
```

**应用账户的 `AppDeployRole`** 权限策略（identity policy）决定“代入后能做什么”，例如部署权限（最小权限）：

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "cloudformation:CreateChangeSet",
      "cloudformation:ExecuteChangeSet",
      "cloudformation:DescribeStacks",
      "s3:GetObject"
    ],
    "Resource": "*"
  }]
}
```

**服务账户里的调用方（CodePipeline service role / 用户组 / Lambda execution role）** 还需要 identity policy 允许 `sts:AssumeRole` 到目标角色 ARN：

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

**三个条件缺一不可**：
1. 目标账户角色存在，且 **trust policy 信任调用方**；
2. 目标角色 identity/permissions policy 允许要执行的动作；
3. 调用方有 **sts:AssumeRole** 权限（若调用方是 IAM 用户/角色，且有 SCP 限制，SCP 也要允许）。

### 2.2 代入后的临时凭证与 CLI

```bash
# 服务账户中的角色/用户调用 AssumeRole
aws sts assume-role \
  --role-arn arn:aws:iam::222222222222:role/AppDeployRole \
  --role-session-name deploy-2026-01-02

# 返回 AccessKeyId / SecretAccessKey / SessionToken（临时凭证）
# 之后每次请求都带这组临时凭证，身份在 CloudTrail 中显示为
# arn:aws:sts::222222222222:assumed-role/AppDeployRole/deploy-2026-01-02
```

也可以在 `~/.aws/config` 配置：

```ini
[profile tools]
region = ap-southeast-1
role_arn = arn:aws:iam::111111111111:role/ToolsAdmin

[profile app-prod]
region = ap-southeast-1
role_arn = arn:aws:iam::222222222222:role/AppDeployRole
source_profile = tools
```

> 注意：角色链式代入（role chaining）默认单次会话上限 1 小时；不要设计无限长的角色链。

### 2.3 跨账户部署的四种典型入口

| 场景 | 谁 AssumeRole 谁 | 还需要什么 |
|---|---|---|
| **CodePipeline 在服务账户，部署到应用账户** | 服务账户的 CodePipeline service role 代入应用账户的部署角色（pipeline action 的 `RoleArn`） | 制品桶 policy 允许目标账户角色读；KMS key policy 允许目标角色 Decrypt（必须 customer managed key，不能用不可改策略的 AWS managed key）；Q121 |
| **CodeBuild 在服务账户，部署到应用账户 EKS/ECS/CFN** | CodeBuild service role 代入应用账户角色 | EKS：在应用账户把该角色 ARN 加到 access entry/aws-auth；ECS/CFN 同理授权；Q125 |
| **Lambda 在新账户创建 Organizations 账户** | 新账户 Lambda execution role 代入**管理账户**创建的角色 | 管理账户角色有 `organizations:CreateAccount`；Q247 |
| **Organizations 管理账户访问成员账户** | 管理账户 IAM 主体代入成员账户 `OrganizationAccountAccessRole` | 账号创建时自动生成；日常建议用 IAM Identity Center 权限集而不是共享根本凭据 |
| **第三方监控 SaaS 读取** | 第三方 AWS 账户/角色代入你的角色 | trust policy 指定第三方 principal + **ExternalId** 防止 confused deputy；最小只读权限 |
| **IAM Identity Center 用户登录** | 用户在 Identity Center 认证，代入 permission set 在目标账户生成的 IAM role | 管理账户注册/委派 Identity Center；permission set 绑定组/用户/OU；Q270 |

### 2.4 跨账户流水线的制品/KMS 链路（Q121、Q464）

**跨账户 CodePipeline 失败，优先检查四层**：

1. **目标账户角色 trust policy**：信任流水线账户的 service role/action role，允许 `sts:AssumeRole`。
2. **目标账户角色权限**：`cloudformation:*`、`codebuild:*`、`ecs:*`、`eks:*` 等部署动作需要的具体动作。
3. **制品桶 policy**：允许目标账户角色 `s3:GetObject`（若 KMS 加密还需 KMS）。
4. **KMS key policy**：若是除 S3 之外还有制品加密，使用 **customer managed KMS key**，key policy 允许目标账户角色 `kms:Decrypt`；AWS managed key `aws/s3` 的 key policy 不能改，无法跨账户授权（Q121）。

**Q464 特例**：pipeline 在 Account A，artifact 由 Account B 的 CodeBuild 产出，下一步由 Account C 的 CodeBuild 消费——**CodePipeline 不能把制品直接从非 pipeline 账户 B 传给非 pipeline 账户 C**，需要在 pipeline account A 增加一个中间动作消费并重新发布制品（或用 A 的制品存储作为载体），不能只给 C 加读取权限。

### 2.5 SCP / 资源策略 / 权限边界 和 AssumeRole 的关系

- **SCP**：限制成员账户内 IAM 主体（含角色）能做什么；**不授予** AssumeRole 权限；管理账户不受 SCP 限制；你不能用 SCP 去限制另一个账户的信任策略。Q174、Q184、Q186。
- **权限边界**：附加到 IAM 用户/角色，只限制这个实体自身的最大权限；不能阻止别人修改一个角色，也不能代替目标账户 trust policy（Q26）。
- **资源策略**：如 S3 bucket policy、KMS key policy、ECR repo policy、Lambda resource policy，直接允许跨账户 principal 访问资源；它与 AssumeRole 可以并存，但**不能假设“有角色权限就不用资源策略”**（Q302、Q239、Q221）。
- **信任策略**：只定义“谁能 assume 这个角色”，不定义 assume 后能做什么；assume 后仍需 identity policy（Q29）。
- **CloudTrail**：AssumeRole 是一次 API 调用，会出现在 CloudTrail；后续调用显示 `assumed-role`；排查“谁调用了 API/谁提权了”要看 CloudTrail（Q320、Q289）。

---

## 3. 服务角色与 PassRole（Q61、Q434）

### 3.1 CloudFormation service role

当开发者有模板部署权限，但没有创建模板内所有资源的权限时：
- 创建一个 **CloudFormation service role**（信任主体 `cloudformation.amazonaws.com`，权限策略只给模板所需资源动作）；
- 开发者角色只需要 `cloudformation:CreateStack/UpdateStack/...` + **`iam:PassRole`** 把该角色 ARN 传给 CloudFormation；
- 调用 `CreateStack/UpdateStack` 时传 `--role-arn`；
- **不要**给开发者 `AdministratorAccess` 或 `cloudformation:*` 来绕过；
- 给 `iam:PassRole` 加资源/条件限制，防止开发者把高权限角色传给其他服务。

### 3.2 服务角色 vs 服务关联角色 vs 账户

| 名称 | 是账户吗 | 谁信任它/信任谁 | 典型 |
|---|---|---|---|
| **Service role** | 否，IAM role | 信任主体通常是 AWS 服务（`codebuild.amazonaws.com` 等） | CodeBuild service role、Lambda execution role、CFN service role |
| **Service-linked role** | 否，IAM role | 由 AWS 服务自动创建/管理，名称 `AWSServiceRoleFor...` | GuardDuty、Security Hub、Config、ECS 自动创建 |
| **OrganizationAccountAccessRole** | 否，成员账户里的 IAM role | 成员账户角色信任管理账户 | 新建成员账户默认存在 |
| **IAM Identity Center role** | 否，账户里由 Identity Center 创建的 role | trust 给 Identity Center 的 SSO 服务；用户经 SSO 登录代入 | `AWSReservedSSO_<permissionSet>_<hash>` |
| **Kubernetes ServiceAccount** | 否，K8s 对象 | 通过 IRSA OIDC 或 Pod Identity 映射到 IAM role | EKS Pod 访问 S3/DynamoDB |

---

## 4. 常见题型与错题映射

| 题干场景 | 正确思路 | 关联题 |
|---|---|---|
| operations 账户集中管理用户，要求管理员访问每个 workload 账户 | 每个 workload 账户建 `SysAdmin` 角色并信任 operations 账户；operations 账户建 IAM 用户/组和允许 `sts:AssumeRole` 到各角色的策略；用户加入组（不要把用户建在每个 workload 账户，不要 Cognito） | Q29 |
| Lambda 从管理账户迁到专用账户，仍要创建 Organizations 账户 | 在**管理账户**建角色（有 `organizations:CreateAccount`），信任新账户的 Lambda execution role；Lambda 代码 `sts:AssumeRole` | Q247 |
| 集中 DevOps 账户 CodeBuild 部署到应用账户 EKS 报 Unauthorized | 应用账户的部署角色信任集中 DevOps 账户 + 允许 `sts:AssumeRole`；配置 EKS 权限/认证映射 | Q125 |
| 跨账户 CodePipeline CloudFormation action Access Denied | 目标账户创建角色信任流水线；改客户托管 KMS key policy 允许目标角色 Decrypt；更新制品桶政策 | Q121 |
| 跨账户工件 B→C 失败 | 制品必须经 pipeline account A 重新发布；给 C 加权限不够 | Q464 |
| 中央账户流水线想只让 pipeline 部署生产、工程师紧急可访问 | DevOps 组只读；工程师单独 permission set 可 AssumeRole pipeline role；SCP 只允许 pipeline role 修改生产资源 | Q391 |
| 新账户/多账户统一部署 IAM 基线 | CloudFormation StackSets service-managed 权限（借助 Organizations 自动创建执行角色）；或者管理账户角色+AssumeRole | Q382、Q63 |
| 开发者能部署 CFN 但没有资源创建权限 | CFN service role 授权资源权限；开发者有 `iam:PassRole` + CFN 调用权限 | Q61 |
| EKS pod 访问 AWS 服务 | Pod Identity（EKS Auth + Agent add-on）或 IRSA（OIDC + trust policy）；不是给节点角色过宽权限 | Q319、Q298 |
| 第三方监控厂商读取指标 | 跨账户 IAM role + ExternalId + 只读权限；信任策略限定第三方 AWS 账户/角色 | 典型第三方 AssumeRole 题 |

---

## 5. 一页速记：账户关系与 AssumeRole 判断

1. **管理账户 = 组织大脑**：创建账户、OU、SCP 根、账单、委派管理员；**不受 SCP 限制**；不放业务负载。
2. **服务账户 = 共享工具层**：CI/CD、制品、构建、共享网络/日志；通过 `sts:AssumeRole` 进入应用账户部署。
3. **应用账户 = 业务工作负载层**：放应用资源；创建 deploy role，trust policy 信任服务账户的角色（或 Identity Center）。
4. **谁信任谁**：trust policy 在**被代入角色**所在账户；调用方账户的角色必须自身被允许 `sts:AssumeRole`；assume 后权限看目标角色 identity policy。
5. **跨账户流水线四件套**：目标账户 trust role + 目标角色权限 + 制品桶 policy + customer managed KMS key policy。
6. **CloudFormation service role** + `iam:PassRole`：让服务角色执行资源创建，调用者不需要资源管理员权限。
7. **Organizations CreateAccount 在管理账户**；成员账户 Lambda 要创建账户 → 代入管理账户受信角色。
8. **SCP 不授权、不挂 IAM 身份、不影响管理账户**；权限边界只限被附加实体；资源策略与 AssumeRole 互补。
9. **Kubernetes service account 不是 AWS 账户**：IRSA 需 OIDC；Pod Identity 需 EKS Auth 可达 + Agent add-on。
10. **临时凭证代替长期 access key**：AssumeRole 得到 STS 临时凭证，CloudTrail 显示 assumed-role，可审计、可回收。

---

## 6. AWS 官方文档依据

- [AWS Organizations 管理账户最佳实践](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_best-practices_mgmt-acct.html)
- [Accessing member accounts / OrganizationAccountAccessRole](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_access.html)
- [IAM: Cross-account roles（AWS accounts）](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html)
- [IAM roles terms and concepts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html)
- [Granting a user permissions to pass a role to an AWS service（iam:PassRole）](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html)
- [CodePipeline cross-account pipelines](https://docs.aws.amazon.com/codepipeline/latest/userguide/pipelines-create-cross-account.html)
- [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)
- [EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)
- [Amazon ECR repository policy examples](https://docs.aws.amazon.com/AmazonECR/latest/userguide/repository-policy-examples.html)
- [IAM policy Principal element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html)
- [IAM: Creating a role for a user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-user.html)
- [CloudFormation StackSets concepts](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html)

---

*配套：`02_易混服务对比_SSM_Config_SCP_CloudFormation.md`、`06_错题选项逐项解析.md`、`07_AWS设计背景与文档索引.md`、主工作簿 `18_AWS设计背景与文档索引`。*
