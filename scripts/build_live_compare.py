# -*- coding: utf-8 -*-
"""
生成「最新滚动快照 vs 上次（三季报 9-30 基准）」的对比数据 data/live_compare.json。

为什么单独做一份：q3_compare.json 记录的是「中报 6-30 → 三季报 9-30」的结构变化，
而本文件记录的是「三季报基准 9-30 → 最新交易日」的滚动变化（收益、溢价、申购状态），
两者口径不同，分开存放避免互相污染。

输出 data/live_compare.json
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda n: json.load(open(os.path.join(ROOT, "data", n), encoding="utf-8"))


def main():
    new = D("score.json")
    old = D("score_20260930.json")
    qc = D("q3_compare.json")
    lt = D("latest.json")

    O = {r["code"]: r for r in old["ranking"]}
    LP = lt["products"]
    SUB = lt.get("subscribe") or {}
    QP = {x["code"]: x for x in qc.get("premium", [])}

    def idx(lst, code):
        for x in lst:
            if x["code"] == code:
                return x
        return {}

    rank_chg, returns, premium = [], [], []
    for r in new["ranking"]:
        c = r["code"]
        o = O.get(c, {})
        mv = o.get("rank", 0) - r["rank"]
        rank_chg.append(dict(
            code=c, short=r["short"],
            old_rank=o.get("rank", 0), new_rank=r["rank"], move=mv,
            old_score=o.get("score", 0), new_score=r["score"],
            delta=r["score"] - o.get("score", 0),
        ))

        op = o.get("periods") or {}
        npd = (LP.get(c) or {}).get("periods") or {}
        returns.append(dict(
            code=c, short=r["short"],
            old_6m=op.get("过去六个月", {}).get("nav"),
            new_6m=npd.get("过去六个月", {}).get("nav"),
            old_1y=op.get("过去一年", {}).get("nav"),
            new_1y=npd.get("过去一年", {}).get("nav"),
            old_3y=op.get("过去三年", {}).get("nav"),
            new_3y=npd.get("过去三年", {}).get("nav"),
            m1=npd.get("过去一个月", {}).get("nav"),
        ))

        e = LP.get(c) or {}
        q = QP.get(c, {})
        if "premium" in e:
            premium.append(dict(
                code=c, short=r["short"],
                p_0630=q.get("p_0630"), p_0930=q.get("p_0930"),
                p_1022=q.get("p_latest"), p_latest=e["premium"],
                p_1y=e.get("premium_1y"),
                adj_latest=e.get("premium_adj_pct"),
                sgzt=(SUB.get(c) or {}).get("sgzt"),
            ))

    out = dict(
        asof=lt["asof"], prev_asof=old["meta"].get("asof"),
        rank_chg=rank_chg, returns=returns, premium=premium,
        subscribe=SUB,
    )
    p = os.path.join(ROOT, "data", "live_compare.json")
    json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    print("基准日 %s (对比 %s)" % (out["asof"], out["prev_asof"]))
    print("\n排名变化:")
    for x in rank_chg:
        mv = "↑%d" % x["move"] if x["move"] > 0 else ("↓%d" % -x["move"] if x["move"] < 0 else "—")
        print("  %-10s %d -> %d  %s" % (x["short"], x["old_rank"], x["new_rank"], mv))
    print("\n溢价四时点:")
    for x in premium:
        f = lambda v: "%6.2f%%" % v if v is not None else "    — "
        print("  %-10s 6/30 %s  9/30 %s  10/22 %s  最新 %s  一年前 %s" % (
            x["short"], f(x["p_0630"]), f(x["p_0930"]), f(x["p_1022"]),
            f(x["p_latest"]), f(x["p_1y"])))
    print("\nsaved -> data/live_compare.json")


if __name__ == "__main__":
    main()
