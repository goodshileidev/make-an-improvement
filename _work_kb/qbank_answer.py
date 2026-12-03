"""SAP-C02（ExamTopics 版）题目的答案选取：PDF 给出的答案经常与社区投票不一致，以社区投票为主。"""


def top_vote(q):
    return max(q["votes"], key=lambda v: v["pct"]) if q and q.get("votes") else None


def pick_answer(q):
    """返回 (答案, 依据)。依据：vote / pdf（投票个数与「选几项」不符时退回 PDF 答案）/ pdf-novote。"""
    tv, need = top_vote(q), q.get("need", 1)
    if tv and len(tv["answer"]) == need:
        return tv["answer"], "vote"
    if len(q["answer"]) == need:
        return q["answer"], "pdf" if tv else "pdf-novote"
    return (tv["answer"], "vote") if tv else (q["answer"], "pdf-novote")
