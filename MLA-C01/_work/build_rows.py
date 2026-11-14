import sys, json, openpyxl

SRC = sys.argv[1]
OUT = sys.argv[2]
SHEETS = ["01_数据准备", "02_模型开发", "03_部署与编排", "04_监控与安全", "05_服务对比", "06_ML基础", "07_考试重点", "08_范围与资料"]
GROUP_COLS = {"考试领域", "领域权重", "知识模块"}

wb = openpyxl.load_workbook(SRC)
data = []
for name in SHEETS:
    ws = wb[name]
    rows = list(ws.iter_rows(values_only=True))
    header = [str(c).strip() if c is not None else "" for c in rows[0]]
    for i, r in enumerate(rows[1:], start=2):
        if all(c is None or str(c).strip() == "" for c in r):
            continue
        fields = {}
        for h, v in zip(header, r):
            if h and v is not None and str(v).strip() != "":
                fields[h] = str(v).strip()
        data.append({"sheet": name, "row": i, "header": header, "fields": fields,
                     "title": fields.get("AWS服务/技术") or fields.get("对比主题") or fields.get("概念/算法") or fields.get("重点主题") or fields.get("资料名称/说明") or f"第{i}行"})
json.dump(data, open(OUT, "w"), ensure_ascii=False, indent=1)
for d in data:
    print(d["sheet"], d["row"], d["title"])
print("rows", len(data))
