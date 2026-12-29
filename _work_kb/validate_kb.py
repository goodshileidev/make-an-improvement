import sys, json, re

spec = json.load(open(sys.argv[1], encoding="utf-8"))
cert = spec["cert"]
EXPECT = {"CISSP": (8, 8, 14, 16, 22, 7),
          "CISA": (5, 12, 13, 16, 20, 7),
          "软考": (8, 8, 14, 18, 22, 7),
          "HCIE-AI": (12, 7, 14, 18, 24, 7),
          "SAP-C03": (5, 18, 22, 22, 30, 7),
          "DOP-C02": (6, 16, 22, 22, 30, 7),
          "SCS-C03": (6, 16, 22, 22, 30, 7),
          "DEA-C01": (4, 18, 22, 22, 30, 7),
          "AIP-C01": (5, 12, 22, 22, 30, 7)}
exp_sheets, exp_rows, exp_cmp, exp_bas, exp_foc, exp_res = EXPECT[cert]
errs, warns = [], []

def cjk_count(s):
    return sum(1 for ch in s if "一" <= ch <= "鿿")

if len(spec["domains"]) != exp_sheets:
    errs.append(f"domains {len(spec['domains'])} != {exp_sheets}")
if len(spec["knowledge_sheets"]) != exp_sheets:
    errs.append(f"sheets {len(spec['knowledge_sheets'])} != {exp_sheets}")
names = [d["name"] for d in spec["domains"]]
for ks in spec["knowledge_sheets"]:
    if ks["domain"] not in names:
        errs.append(f"unknown domain {ks['domain']}")
    if len(ks["rows"]) != exp_rows:
        errs.append(f"{ks['sheet']}: rows {len(ks['rows'])} != {exp_rows}")

seen = {}
for ks in spec["knowledge_sheets"]:
    for i, r in enumerate(ks["rows"], 1):
        key = r["concept"].strip()
        if key in seen:
            errs.append(f"duplicate concept {key}: {seen[key]} vs {ks['sheet']}#{i}")
        seen[key] = f"{ks['sheet']}#{i}"
        for f in ("module", "concept", "desc", "l5", "terms", "scenario", "exam_tip", "confusion", "priority"):
            if not str(r.get(f, "")).strip():
                errs.append(f"{ks['sheet']}#{i} {key}: empty {f}")
        if r.get("priority") not in ("高", "中", "低"):
            errs.append(f"{ks['sheet']}#{i} {key}: priority {r.get('priority')}")
        for f, lo, hi in (("desc", 45, 170), ("l5", 60, 220), ("exam_tip", 35, 160)):
            n = cjk_count(r.get(f, ""))
            if n < lo:
                warns.append(f"{ks['sheet']}#{i} {key}: {f} only {n} CJK chars")
            elif n > hi:
                warns.append(f"{ks['sheet']}#{i} {key}: {f} {n} CJK chars (long)")
        blob = json.dumps(r, ensure_ascii=False)
        if re.search(r"(\*\*|^#|```|\|.*\|)", blob, re.M):
            errs.append(f"{ks['sheet']}#{i} {key}: markdown in content")

for key, exp in (("comparisons", exp_cmp), ("basics", exp_bas),
                 ("focus", exp_foc), ("resources", exp_res)):
    n = len(spec[key]["rows"])
    if n != exp:
        errs.append(f"{key} {n} != {exp}")

covered = {r["domain"] for r in spec["focus"]["rows"]}
for d in spec["domains"]:
    if d["name"] not in covered:
        warns.append(f"focus missing domain {d['name']}")

URL_ALLOW = {
    "CISSP": {"https://www.isc2.org/certifications/cissp",
              "https://www.isc2.org/certifications/cissp/cissp-exam-outline",
              "https://www.nist.gov/cyberframework",
              "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final",
              "https://owasp.org/www-project-top-ten/",
              "https://www.iso.org/standard/27001"},
    "CISA": {"https://www.isaca.org/credentialing/cisa",
             "https://www.isaca.org/resources/cobit",
             "https://www.isaca.org/resources/itaf",
             "https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final",
             "https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final",
             "https://www.iso.org/standard/27001"},
    "软考": {"https://www.ruankao.org.cn/",
             "https://www.miiteec.org.cn/",
             "https://www.opengroup.org/togaf",
             "https://std.samr.gov.cn/",
             "https://www.iso.org/standard/27001"},
    "SAP-C03": {"https://aws.amazon.com/certification/certified-solutions-architect-professional/",
                "https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html",
                "https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html",
                "https://aws.amazon.com/organizations/",
                "https://aws.amazon.com/controltower/",
                "https://aws.amazon.com/architecture/"},
    "DOP-C02": {"https://aws.amazon.com/certification/certified-devops-engineer-professional/",
                "https://docs.aws.amazon.com/codepipeline/latest/userguide/welcome.html",
                "https://docs.aws.amazon.com/cdk/v2/guide/home.html",
                "https://docs.aws.amazon.com/wellarchitected/latest/operational-excellence-pillar/welcome.html",
                "https://aws.amazon.com/devops/",
                "https://docs.aws.amazon.com/cloudformation/"},
    "SCS-C03": {"https://aws.amazon.com/certification/certified-security-specialty/",
                "https://docs.aws.amazon.com/security/",
                "https://docs.aws.amazon.com/IAM/latest/UserGuide/",
                "https://docs.aws.amazon.com/kms/latest/developerguide/",
                "https://docs.aws.amazon.com/guardduty/latest/ug/",
                "https://aws.amazon.com/security/"},
    "DEA-C01": {"https://aws.amazon.com/certification/certified-data-engineer-associate/",
                "https://docs.aws.amazon.com/aws-certification/latest/data-engineer-associate-01/data-engineer-associate-01.html",
                "https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html",
                "https://docs.aws.amazon.com/redshift/latest/dg/welcome.html",
                "https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html",
                "https://docs.aws.amazon.com/lake-formation/latest/dg/what-is-lake-formation.html",
                "https://docs.aws.amazon.com/streams/latest/dev/introduction.html"},
    "AIP-C01": {"https://aws.amazon.com/certification/certified-generative-ai-developer-professional/",
                "https://docs.aws.amazon.com/aws-certification/latest/ai-professional-01/ai-professional-01.html",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/agents.html",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html",
                "https://docs.aws.amazon.com/bedrock/latest/userguide/model-evaluation.html"},
    "HCIE-AI": {"https://e.huawei.com/cn/talent",
                "https://www.hiascend.com/",
                "https://www.mindspore.cn/",
                "https://www.huaweicloud.com/product/modelarts.html",
                "https://docs.vllm.ai/",
                "https://www.huaweicloud.com/product/pangu.html"},
}
for r in spec["resources"]["rows"]:
    u = r.get("url", "")
    if u and u not in URL_ALLOW[cert]:
        errs.append(f"resource url not in whitelist: {u}")

total = sum(len(s["rows"]) for s in spec["knowledge_sheets"])
print(f"{cert}: rows={total} sheets={len(spec['knowledge_sheets'])} "
      f"cmp={len(spec['comparisons']['rows'])} bas={len(spec['basics']['rows'])} "
      f"foc={len(spec['focus']['rows'])} res={len(spec['resources']['rows'])}")
print(f"errors={len(errs)} warnings={len(warns)}")
for e in errs[:25]:
    print("  E:", e)
for w in warns[:25]:
    print("  W:", w)
sys.exit(1 if errs else 0)
