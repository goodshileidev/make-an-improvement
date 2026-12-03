#!/bin/zsh
# 用法：rebuild_aws.sh <spec.json> <输出目录> <证书标题> [题库work目录] [题库来源说明]
# 例：rebuild_aws.sh sap_c03.json ../AWS-SAP-C03 "AWS SAP-C03" ../AWS-SAP-C03/_work "《AWS SAP-C03》"
# 流程：校验 → 主工作簿 → (题库合并) → 拆分 → 校验拆分 → README → (题目-考点索引) → 缩放 200%
# 依赖：python3 -m venv ../.venv && ../.venv/bin/pip install openpyxl
set -e
SPEC=$1; OUT=$2; TITLE=$3; WORK=${4:-}; SOURCE=${5:-}
cd "$(dirname "$0")"
PY=../.venv/bin/python
python3 -I validate_kb.py "$SPEC"
CERT=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['cert'])" "$SPEC")
MAIN="$OUT/AWS_${CERT}_五层知识体系与备考知识库.xlsx"
$PY build_kb.py "$SPEC" "$MAIN"
BUNDLE=""
if [[ -n "$WORK" ]]; then
  python3 -I qbank_bundle.py "$SPEC" "$WORK" "$SOURCE"
  BUNDLE="$WORK/qbank_bundle.json"
fi
rm -rf "$OUT/知识库拆分"
$PY split_generic.py "$MAIN" "$OUT/知识库拆分" "$BUNDLE"
$PY verify_split.py "$MAIN" "$OUT/知识库拆分"
$PY make_split_readme.py "$MAIN" "$OUT/知识库拆分" "$TITLE"
python3 -I make_readme.py "$SPEC" "$OUT"
if [[ -n "$BUNDLE" ]]; then
  $PY make_qindex.py "$BUNDLE" "$OUT/知识库拆分" "$TITLE"
fi
python3 -I set_zoom.py "$MAIN" "$OUT/知识库拆分"
