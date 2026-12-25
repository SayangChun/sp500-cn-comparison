# -*- coding: utf-8 -*-
"""
渲染「最新官方数据与溢价走势」旗舰页签（p10）与相关勘误说明。
纯内嵌数据 + 原生 JS/SVG，无外部 CDN 依赖，适配任意子路径（如 /sp500-cn-comparision/）。
"""
import html
import json


CSS = r"""
.blog-bar{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;
  margin-bottom:14px;padding:9px 16px;background:var(--panel);border:1px solid var(--line);
  border-radius:10px;font-size:12.5px;color:var(--ink3)}
.blog-bar a{font-weight:600;color:var(--blue)}
.lv-banner{background:linear-gradient(135deg,#fff7ed,#fef2f2);border:1px solid #fed7aa;border-left:4px solid #ea580c;
  border-radius:10px;padding:14px 18px;margin:14px 0 18px;line-height:1.75;font-size:13.5px;color:#7c2d12}
.lv-banner b{color:#9a3412}
.lv-banner a{color:#1d4ed8;text-decoration:underline}
.lv-banner.blue{background:#eff6ff;border-color:#bfdbfe;border-left-color:#2563eb;color:#1e3a8a}
.lv-banner.blue b{color:#1e40af}
.lv-subnav{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 14px}
.lv-jump{font-size:12.5px;padding:4px 12px;border:1px solid var(--line);border-radius:999px;
  background:#f8fafc;color:var(--ink2);cursor:pointer;text-decoration:none}
.lv-jump:hover{border-color:var(--blue);color:var(--blue)}
.lv-card-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:12px;margin:12px 0}
.lv-mcard{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:13px 15px;position:relative}
.lv-mcard .nm{font-size:13.5px;font-weight:650;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.lv-mcard .px{font-size:22px;font-weight:700;margin-top:6px;font-variant-numeric:tabular-nums}
.lv-mcard .row2{display:flex;justify-content:space-between;align-items:baseline;margin-top:6px;font-size:12.5px;color:var(--ink2)}
.lv-mcard .prem{font-size:20px;font-weight:700;font-variant-numeric:tabular-nums;color:#c0392b}
.lv-mcard .prem.lo{color:#0d9488}
.lv-mcard .sm{font-size:11.5px;color:var(--ink3);margin-top:4px;line-height:1.5}
.chip.lv-sh{background:#eff4ff;color:#1d4ed8}
.chip.lv-warn{background:#fdf0ee;color:#c0392b}
.chip.lv-limit{background:#fdf5e6;color:#b45309}
.chip.lv-t{background:#f4f0ff;color:#6d28d9}
.lv-toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0 12px;
  background:#fafbfc;border:1px solid var(--line2);border-radius:9px;padding:10px 12px}
.lv-toolbar label{font-size:12.5px;color:var(--ink2);display:inline-flex;align-items:center;gap:5px;cursor:pointer}
.lv-toolbar input[type=text],.lv-toolbar select{font:inherit;font-size:12.5px;padding:5px 9px;
  border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink)}
.lv-btn{border:1px solid var(--line);background:#fff;color:var(--ink2);border-radius:6px;
  padding:5px 11px;font-size:12.5px;cursor:pointer;transition:all .12s}
.lv-btn:hover{border-color:var(--blue);color:var(--blue)}
.lv-btn.on{background:var(--blue);border-color:var(--blue);color:#fff}
.lv-pills{display:inline-flex;gap:3px;background:#eef1f4;padding:3px;border-radius:8px;flex-wrap:wrap}
.lv-pills button{border:none;background:transparent;padding:4px 10px;font-size:12.5px;border-radius:6px;cursor:pointer;color:var(--ink2)}
.lv-pills button.on{background:#fff;color:var(--ink);font-weight:600;box-shadow:0 1px 3px rgba(0,0,0,.1)}
.lv-series-bar{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 6px}
.lv-schip{display:inline-flex;align-items:center;gap:6px;padding:4px 11px;border-radius:999px;
  border:1px solid var(--line);background:#fff;font-size:12.5px;cursor:pointer;user-select:none;color:var(--ink3)}
.lv-schip.on{border-color:currentColor;color:var(--ink);font-weight:600;background:#f8fafc}
.lv-schip .dot2{width:10px;height:10px;border-radius:50%;display:inline-block}
.chart-wrap{position:relative;width:100%;background:#fff;border:1px solid var(--line);border-radius:10px;
  padding:10px 8px 6px;margin-top:8px}
.chart-wrap svg{width:100%;height:auto;display:block;overflow:visible}
#lv-tooltip{position:absolute;display:none;pointer-events:none;background:rgba(17,24,39,.94);color:#fff;
  font-size:12px;line-height:1.65;padding:9px 12px;border-radius:8px;z-index:20;box-shadow:0 4px 14px rgba(0,0,0,.2);
  min-width:190px;font-variant-numeric:tabular-nums}
#lv-daybar{margin:8px 2px 2px;padding:9px 12px;background:#f8fafc;border:1px solid var(--line2);border-radius:8px;
  font-size:12.5px;color:var(--ink2);line-height:1.7;min-height:42px}
#lv-daybar a{color:var(--blue);margin-right:10px;text-decoration:none}
#lv-daybar a:hover{text-decoration:underline}
.lv-dist{display:flex;height:10px;border-radius:4px;overflow:hidden;min-width:120px;background:#eef1f4}
.lv-dist i{display:block;height:100%}
table.lv-table th{cursor:pointer;user-select:none;white-space:nowrap}
table.lv-table th:hover{color:var(--blue)}
table.lv-table td{vertical-align:top;white-space:nowrap}
table.lv-table td.wrapcell{white-space:normal;min-width:230px;line-height:1.55}
table.lv-table th:first-child,table.lv-table td:first-child{position:sticky;left:0;background:#fff;z-index:2;
  box-shadow:2px 0 4px -2px rgba(0,0,0,.08)}
table.lv-table th:first-child{background:#f8fafc;z-index:3}
#lv-stat-table td{white-space:normal}
#lv-stat-table .lv-dist{min-width:110px}
.lv-code{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:11.5px;color:var(--ink3);display:block}
.lv-up{color:#c0392b}.lv-down{color:#0d9488}
.lv-note-inline{font-size:12px;color:var(--ink3);margin-top:4px}
.lv-disclaimer{margin-top:26px;padding:14px 16px;background:#f8fafc;border:1px solid var(--line);
  border-radius:10px;font-size:12.5px;color:var(--ink3);line-height:1.75}
"""


def esc(x):
    return html.escape(str(x if x is not None else "—"))


def fmt_pct(v, nd=2, sign=True):
    if v is None:
        return '<span class="dim">—</span>'
    cls = "lv-up" if v > 0 else ("lv-down" if v < 0 else "")
    s = ("+%." + str(nd) + "f%%") if (sign and v > 0) else ("%." + str(nd) + "f%%")
    return '<span class="%s">%s</span>' % (cls, s % v)


def fmt_num(v, nd=4):
    return "—" if v is None else ("%.*f" % (nd, v))


def build_p0_correction(fd):
    rows = []
    for e in fd.get("err_examples", []):
        ws = ("+%.2f%%" % e["wrong_same_day"]) if e.get("wrong_same_day") is not None else "尚未披露（无法计算）"
        wcls = ' style="color:#c0392b;font-weight:700"' if e.get("wrong_same_day") is not None else ' class="dim"'
        rows.append(
            "<tr><td>%s</td><td>%.3f</td><td>%s</td><td%s>%s</td>"
            "<td data-v=\"%.2f\"><b>+%.2f%%</b></td><td data-v=\"%.2f\">+%.2f%%</td></tr>" % (
                esc(e["date"]), e["close"],
                ("%.4f" % e["nav_same_fsrq"]) if e.get("nav_same_fsrq") else "未披露",
                wcls, ws,
                e.get("aligned") or 0, e.get("aligned") or 0,
                e.get("book") or 0, e.get("book") or 0))
    cc = fd.get("cross_check") or {}
    tpl = (
        '<div class="note" style="background:#fef2f2;border-color:#fecaca;color:#7f1d1d">'
        '<b>⚠ 历史存档与口径勘误（请勿当作当前行情）：</b>本页所有数字停留在 <b>2026-11-19</b>，与最新数据相差一个多月。'
        '此外，本页第 3 节当时的「溢价」采用 <code>A股收盘价(t) ÷ FSRQ=t 单位净值 − 1</code> 计算——'
        '但 QDII 基金 <code>FSRQ=d</code> 的净值对应的是<b>美东 d 日收盘</b>（北京 d+1 日凌晨才结束、当日晚间才披露），'
        'A股 t 日 15:00 收盘时那场美股还没开盘。把当晚美股涨跌放进分母，会在美股大跌日<b>虚增溢价</b>（如 11-19 美东标普跌 2.02%，旧口径把博时 ETF 算成 12.81%，实际对齐昨夜美股收盘的溢价为 10.56%）。'
        '<br><b>请直接使用顶部第一个页签「最新官方数据与溢价走势」。</b>最新净值为 <code>FSRQ=__NAV_ASOF__</code>，历史序列已与第三方参考站交叉核对（__CC_M__/__CC_T__ 天一致，最大差 __CC_D__ pp）。'
        '</div>'
        '<h3 style="color:#991b1b">附：原溢价口径失真对照（以博时 ETF 513500 真实数据复算）</h3>'
        '<div class="tablebox"><table><thead><tr><th>A股日期 t</th><th>当日收盘价</th>'
        '<th>FSRQ=t 单位净值</th><th>原旧口径 P(t)/NAV(t)−1<br><span style="font-weight:400">（混入当夜美股涨跌，不建议使用）</span></th>'
        '<th>对齐昨夜净值 P(t)/NAV(t−1)−1<br><span style="font-weight:400">（本页推荐主口径）</span></th>'
        '<th>账面静态 P(t)/次新净值−1<br><span style="font-weight:400">（近似收盘时 App 显示）</span></th>'
        '</tr></thead><tbody>__ROWS__</tbody></table></div>')
    return (tpl.replace("__NAV_ASOF__", esc(fd.get("nav_asof")))
            .replace("__CC_M__", str(cc.get("matched") or 0))
            .replace("__CC_T__", str(cc.get("total") or 0))
            .replace("__CC_D__", str(cc.get("max_abs_diff_pp") if cc.get("max_abs_diff_pp") is not None else "—"))
            .replace("__ROWS__", "".join(rows)))


def build_panel_html(fd):
    listed = fd.get("listed", [])
    otc = fd.get("otc", [])
    spx = fd.get("spx", {})
    fx = fd.get("fx", {})
    nav_asof = fd.get("nav_asof")

    # 顶部 5 只场内实时卡片（服务端直出，JS 禁用时也能看）
    cards_html = []
    for x in listed:
        halts = x.get("today_halts") or []
        halt_txt = ""
        if halts:
            hs = halts[0].get("start") or "09:30"
            he = halts[0].get("end")
            halt_txt = ('<div class="sm" style="color:#c0392b">今日停牌 %s–%s 后复牌 · '
                        '<a href="%s" target="_blank" rel="noopener">公告</a></div>') % (
                            hs, he or "—", esc(halts[0]["url"]))
        prem = x.get("prem_rt")
        prem_cls = "prem" if (prem or 0) >= 0 else "prem lo"
        prem_s = ("%.2f%%" % prem) if prem is not None else "—"
        qc = x.get("quote_chg_pct")
        qc_s = ("%.2f%%" % qc if qc < 0 else "+%.2f%%" % qc) if qc is not None else "—"
        nav_s = ("%.4f" % x["nav"]) if x.get("nav") is not None else "—"
        naive_s = ("%.2f%%" % x["prem_naive"]) if x.get("prem_naive") is not None else "—"
        cards_html.append(
            '<div class="lv-mcard">'
            '<div class="nm"><span class="dot" style="background:%s"></span>%s '
            '<span class="chip %s">%s</span></div>'
            '<div class="px">%s <span style="font-size:12px;font-weight:500;color:%s">%s</span></div>'
            '<div class="row2"><span>修正实时溢价</span><span class="%s">%s</span></div>'
            '<div class="sm">最新净值 %s（FSRQ %s）<br>账面静态溢价 %s ｜ 行情 %s（%s）</div>%s'
            '</div>' % (
                esc(x["color"]), esc(x["short"]), "lv-sh" if x["kind"] == "LOF" else "etf", esc(x["kind"]),
                ("%.3f" % x["price"]) if x.get("price") is not None else "—",
                "#0d9488" if (qc or 0) < 0 else "#c0392b", qc_s,
                prem_cls, prem_s, nav_s, esc(x.get("nav_date")),
                naive_s, esc((x.get("quote_time") or "")[11:16]), esc(x.get("market_phase")),
                halt_txt))

    # 场内详表行
    lrows = []
    for x in listed:
        halts = x.get("today_halts") or []
        halt_html = ""
        if halts:
            links = '<a href="%s" target="_blank" rel="noopener">停复牌公告</a>' % esc(halts[0]["url"])
            if halts[0].get("end"):
                halt_html = '<div class="lv-note-inline" style="color:#c0392b">今日 %s–%s 停牌后复牌（%s）</div>' % (
                    esc(halts[0].get("start")), esc(halts[0].get("end")), links)
            else:
                halt_html = '<div class="lv-note-inline" style="color:#c0392b">今日有停复牌公告（%s）</div>' % links
        else:
            rlinks = [a for a in (x.get("risk_ann") or []) if a.get("date") == fd.get("today") and a.get("kind") == "warn"]
            if rlinks:
                halt_html = '<div class="lv-note-inline"><a href="%s" target="_blank" rel="noopener">今日溢价风险提示公告 ↗</a></div>' % esc(rlinks[0]["url"])
        mg, cu = x.get("mgmt_fee"), x.get("cust_fee")
        fee_tot = round(mg + cu, 2) if (mg is not None and cu is not None) else None
        fee_s = ("%.2f%%" % fee_tot) if fee_tot is not None else "—"
        mgc_s = "管 %s 托 %s" % (("%.2f" % mg) if mg is not None else "—", ("%.2f" % cu) if cu is not None else "—")
        nav_s = ("%.4f" % x["nav"]) if x.get("nav") is not None else "—"
        lrows.append(
            "<tr>"
            '<td class="name"><b>%s</b><span class="lv-code">%s · %s</span></td>'
            '<td data-v="%.4f"><b>%s</b><span class="lv-code">%s · %s</span></td>'
            '<td data-v="%.4f">%s</td>'
            '<td data-v="%.1f">%s</td>'
            '<td data-v="%.4f">%s<span class="lv-code">FSRQ %s</span></td>'
            '<td data-v="%.2f">%s</td>'
            '<td data-v="%.2f">%s</td>'
            '<td data-v="%.2f">%s</td>'
            '<td data-v="%.2f">%s</td>'
            '<td data-v="%.2f">%s<span class="lv-code">%s</span></td>'
            '<td data-v="%.2f">%s<span class="lv-code">截至 %s</span></td>'
            '<td class="wrapcell">二级市场实时买卖（非节假日休市时）%s</td>'
            "</tr>" % (
                esc(x["name"]), esc(x["code"]), esc(x["kind"]),
                x.get("price") or 0, ("%.3f" % x["price"]) if x.get("price") is not None else "—", esc(x.get("quote_time")), esc(x.get("market_phase")),
                x.get("quote_chg_pct") or 0, fmt_pct(x.get("quote_chg_pct")),
                (x.get("amount_wan") or 0) / 10000.0, ("%.2f 亿" % ((x.get("amount_wan") or 0) / 10000.0)) if x.get("amount_wan") is not None else "—",
                x.get("nav") or 0, nav_s, esc(x.get("nav_date")),
                x.get("prem_rt") or 0, fmt_pct(x.get("prem_rt")),
                x.get("prem_naive") or 0, fmt_pct(x.get("prem_naive")),
                x.get("prem_last_close_aligned") or 0, fmt_pct(x.get("prem_last_close_aligned")),
                x.get("ret_1y") or 0, fmt_pct(x.get("ret_1y")),
                fee_tot or 0, fee_s, mgc_s,
                x.get("scale_yi") or 0, ("%.2f 亿" % x["scale_yi"]) if x.get("scale_yi") else "—", esc(x.get("scale_date")),
                halt_html))

    # 场外表行
    orows = []
    for x in sorted(otc, key=lambda z: (0 if z["limit_num"] > 0 else 1, z["family"], z["share"])):
        limit_badge = ('<span class="chip lv-limit">%s</span>' % esc(x["rule_status"])) if x["limit_num"] > 0 else (
            '<span class="chip lv-warn">%s</span>' % esc(x["rule_status"]))
        t_badge = ' <span class="chip lv-t">投顾T</span>' if x.get("advisory_only") else ""
        mg = x.get("mgmt_fee")
        cu = x.get("cust_fee")
        s_now = x.get("service_fee_now") if x.get("service_fee_now") is not None else 0.0
        tot_now = round(mg + cu + s_now, 2) if (mg is not None and cu is not None) else None
        fee_line2 = "管%s 托%s 销%.2f" % (("%.2f" % mg) if mg is not None else "—", ("%.2f" % cu) if cu is not None else "—", s_now)
        fee_title = (x.get("fee_note") or "") or "F10 合同名义管理费率+托管费率+销售服务费率；联接基金持有自家目标ETF部分豁免本层管托费"
        if x["code"] == "031837" and tot_now is not None:
            fee_line2 = "优惠销 0.00（标准 0.20）"
            tot_now = 0.56  # 0.36 + 0.20 + 0.00 当前推广期
        tot_s = ("%.2f%%" % tot_now) if tot_now is not None else "—"
        nav_cell_s = ("%.4f" % x["nav"]) if x.get("nav") is not None else "—"
        redeem_cell = esc(x.get("shzt") or "—")
        if x.get("today_holiday_note"):
            hs = x.get("holiday_sources") or []
            hlink = (' <a href="%s" target="_blank" rel="noopener">依据</a>' % esc(hs[0]["url"])) if hs else ""
            redeem_cell += '<div class="lv-note-inline" style="color:#b45309">%s%s</div>' % (esc(x["today_holiday_note"]), hlink)
        newn = x.get("new_rule_notices") or []
        new_html = ""
        if newn:
            new_html = '<div class="lv-note-inline" style="color:#c0392b"><b>检测到更新的业务公告：</b><a href="%s" target="_blank" rel="noopener">%s ↗</a></div>' % (
                esc(newn[0]["url"]), esc(newn[0]["title"]))
        extra = (' <a href="%s" target="_blank" rel="noopener" style="font-size:11.5px">细则</a>' % esc(x["extra_url"])) if x.get("extra_url") else ""
        if x.get("target_prem_rt") is not None:
            tp = x["target_prem_rt"]
            target_html = '%s <b class="lv-up">+%.2f%%</b><span class="lv-code">%s · 仅场内参考</span>' % (
                esc(x.get("target_etf_short")), tp, esc(x.get("target_etf")))
            tval = "%.2f" % tp
        else:
            target_html = '<span class="dim">—</span><span class="lv-code">无单一境内目标ETF</span>'
            tval = "-999"
        status_key = "limit" if x["limit_num"] > 0 else "pause"
        search_txt = (x["short"] + " " + x["code"] + " " + (x.get("full_hint") or "")).lower()
        orows.append(
            '<tr data-share="%s" data-status="%s" data-family="%s" data-text="%s">' % (
                esc(x["share"]), status_key, esc(x["family"]), esc(search_txt))
            + '<td class="name"><b>%s</b>%s<span class="lv-code">%s</span></td>' % (esc(x["short"]), t_badge, esc(x["code"]))
            + '<td data-v="%.4f">%s<span class="lv-code">%s</span></td>' % (x.get("nav") or 0, nav_cell_s, esc(x.get("nav_date")))
            + '<td data-v="%s">%s</td>' % (x["ret_1m"] if x.get("ret_1m") is not None else -9999, fmt_pct(x.get("ret_1m")))
            + '<td data-v="%s">%s</td>' % (x["ret_1y"] if x.get("ret_1y") is not None else -9999, fmt_pct(x.get("ret_1y")))
            + '<td data-v="%.2f" title="%s"><b>%s</b><span class="lv-code">%s</span></td>' % (
                tot_now or 0, esc(fee_title), tot_s, esc(fee_line2))
            + '<td data-v="%s">%s<span class="lv-code">%s</span></td>' % (
                x.get("scale_yi") if x.get("scale_yi") is not None else -1,
                ("%.2f 亿" % x["scale_yi"]) if x.get("scale_yi") else "未披露", esc(x.get("scale_date") or "成立未满季"))
            + '<td data-v="%d" class="wrapcell">%s<span class="lv-code">自 %s 起 ｜ 接口SGZT: %s</span></td>' % (
                x["limit_num"], limit_badge, esc(x.get("eff_date")), esc(x.get("sgzt") or "—"))
            + '<td class="wrapcell" style="min-width:150px">%s</td>' % esc(x.get("sip_rule"))
            + '<td class="wrapcell" style="min-width:210px">%s%s</td>' % (redeem_cell, new_html)
            + '<td data-v="%s">%s</td>' % (tval, target_html)
            + '<td><a href="%s" target="_blank" rel="noopener">公告原文 ↗</a>%s</td>' % (esc(x["ann_url"]), extra)
            + "</tr>")

    # 近 20 条官方溢价风险与停复牌公告汇总
    ann_rows_all = []
    for x in listed:
        for a in (x.get("risk_ann") or []):
            ann_rows_all.append((a["date"], a["id"], x["short"], a["kind"], a["title"], a["url"]))
    ann_rows_all.sort(key=lambda z: (z[0], z[1]), reverse=True)
    seen_ann = set()
    top_anns = []
    for row in ann_rows_all:
        if row[1] in seen_ann:
            continue
        seen_ann.add(row[1])
        top_anns.append(row)
        if len(top_anns) >= 24:
            break
    ann_html = "".join(
        '<tr><td>%s</td><td>%s</td><td>%s</td>'
        '<td style="text-align:left;white-space:normal"><a href="%s" target="_blank" rel="noopener">%s ↗</a></td></tr>' % (
            esc(d), esc(short), '<span class="chip lv-warn">停复牌</span>' if kind == "halt" else '<span class="chip lv-limit">风险提示</span>',
            esc(url), esc(title)) for d, _, short, kind, title, url in top_anns)

    cc = fd.get("cross_check") or {}
    data_json = json.dumps(fd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    # 动态横幅文案（随每次自动更新重算，绝不把某一天的节假日/停复牌事实写死成永久状态）
    today_d = fd.get("today") or ""
    hol_codes = [x for x in otc if x.get("today_holiday_note")]
    resumes = sorted({x.get("holiday_resume") for x in hol_codes if x.get("holiday_resume")})
    us_closed = fd.get("us_market_status") in ("closed_holiday", "closed")
    if hol_codes:
        resume_txt = ("（预计恢复日：%s）" % " / ".join(resumes)) if resumes else ""
        li1 = (
            "<li><b>境外市场时点与节假日暂停（今日 %s）：</b>美东最近已收盘交易日为 <b>%s</b>，标普500 收于 <b>%s</b>"
            "（较最新净值日 %s 收盘变动 <b>%+.3f%%</b>）。最新已披露单位净值为 <b>FSRQ=%s</b>"
            "（QDII 净值通常在美股收盘次日晚间披露，存在一天以上披露时滞属正常）。"
            "按基金公司公告，今日有 <b>%d/16</b> 只场外人民币份额因境外节假日休市暂停场外申购/定投与赎回%s；"
            "恢复后，原本就暂停申购的份额仍维持原限购规则（详见 C 节每行赎回列与公告链接）。</li>"
        ) % (esc(today_d), esc(spx.get("last_date")), esc("%.2f" % spx["last_close"]) if spx.get("last_close") else "—",
             esc(nav_asof), (spx.get("spx_chg_since_nav_pct") or 0), esc(nav_asof),
             len(hol_codes), esc(resume_txt))
    else:
        li1 = (
            "<li><b>境外市场时点与净值披露（今日 %s）：</b>最新已披露单位净值为 <b>FSRQ=%s</b>；美东最近已收盘交易日为 <b>%s</b>"
            "（标普500 收于 <b>%s</b>，较净值日收盘变动 <b>%+.3f%%</b>）。今日未从已抓取的节假日公告中检出覆盖今天的新增休市暂停；"
            "若美股正在盘中，今夜尚未收盘的现货涨跌不计入「按最近美股收盘」估算净值，请结合 ES 期货涨跌参考。</li>"
        ) % (esc(today_d), esc(nav_asof), esc(spx.get("last_date")),
             esc("%.2f" % spx["last_close"]) if spx.get("last_close") else "—", (spx.get("spx_chg_since_nav_pct") or 0))

    halt_today_desc = []
    warn_today_names = []
    for x in listed:
        if x.get("today_halts"):
            hs = x["today_halts"][0]
            halt_today_desc.append("%s（%s，%s–%s%s）" % (
                x["short"], x["code"], hs.get("start") or "09:30", hs.get("end") or "待定",
                " 已复牌" if hs.get("end") else ""))
        has_today_risk = any(a.get("date") == today_d for a in (x.get("risk_ann") or []))
        if has_today_risk and not x.get("today_halts"):
            warn_today_names.append(x["short"])
    dyn_parts = []
    if halt_today_desc:
        dyn_parts.append("今日公告停复牌：" + "、".join(halt_today_desc))
    if warn_today_names:
        dyn_parts.append("今日另发溢价风险提示：" + "、".join(warn_today_names))
    dyn_txt = ("；".join(dyn_parts)) if dyn_parts else "截至本次抓取未检出今日新发停复牌公告（盘中仍可能临时新增，以基金公司最新公告为准）"
    prem_vals = [x["prem_rt"] for x in listed if x.get("prem_rt") is not None]
    li2 = (
        "<li><b>场内 5 只在 A股二级市场交易（与一级申赎额度分开看）：</b>%s。当前修正实时/收盘溢价区间约 <b>%.2f%% ~ %.2f%%</b>（各卡片附行情时间戳与阶段）。"
        "注意：<b>一级市场申购暂停/限额</b>只影响大额套利机构，<b>不等于散户二级市场不能买</b>——参考站把这两件事混成了一列。</li>"
    ) % (esc(dyn_txt), min(prem_vals) if prem_vals else 0, max(prem_vals) if prem_vals else 0)

    if us_closed:
        anchor_note = "当前美股现货处于休市/非盘中状态，分母锚点就是最近已收盘的美股（无今夜未开盘现货变量），比「未扣昨夜美股的账面静态溢价」更贴近此刻资产价值（差值来自净值日之后美股收盘涨跌与汇率变动）。"
    else:
        anchor_note = "若美股正在盘中，估算净值以最近已收盘现货为锚，未计入今夜尚未收盘的现货波动（期货实时涨跌已在下方列出供参考）；若处于美股盘后/休市时段，分母即最新已收盘锚点。"

    html_doc = """
<p class="sub">数据基准：官方最新已披露单位净值 <b>FSRQ=__NAV_ASOF__</b> · 场内行情时间戳见各卡片/表格（A股当前为 <b>__APHASE__</b>） ·
本模块数据生成于 <b>__GEN__</b>（由脚本定时抓取官方源自动重算，核心数据无变化不重发）。</p>
__WARN_HTML__

<div class="lv-banner">
  <b>📌 当前最新官方状态（先看这三条，避免被第三方网站的旧字段误导）：</b>
  <ol style="margin:6px 0 0;padding-left:20px">
    __LI1__
    __LI2__
    <li><b>场外「基线可买窗口」（非今日临时休市口径，T 类属投顾专属）：</b>
    天弘 D（022523）限 <b>100 元/日</b>、<b>天弘 T（031530）限 1,000 元/日</b>（11-30 新设、12-01 起限额，投顾业务专属）、
    摩根 A（017641）<b>代销限额 1 元/日、直销暂停</b>。其中 T 类只对基金投顾业务投资者开放，普通账户无法直接申购；博时 T（031837，12-07 新设，管费 0.36%）12-15 短暂开放申购后已于 12-16 再次暂停。</li>
  </ol>
  <div style="margin-top:6px;font-size:12px">代表性官方规则公告直达（各份额当天最新公告见下方表格内链接）：
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202612171832825313_1.pdf" target="_blank" rel="noopener">摩根 12-18 规则公告</a> ·
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202609181829580336_1.pdf" target="_blank" rel="noopener">天弘 9-18 限额公告</a> ·
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202611301832171556_1.pdf" target="_blank" rel="noopener">天弘 T 增设与限额表</a> ·
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202612091832500240_1.pdf" target="_blank" rel="noopener">博时年度节假日表</a> ·
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202612211832952754_1.pdf" target="_blank" rel="noopener">易方达 12-25 休市提示</a> ·
    <a href="https://pdf.dfcfw.com/pdf/H2_AN202612201832924218_1.pdf" target="_blank" rel="noopener">国泰 12-24~25 休市提示</a>
  </div>
</div>

<div class="lv-subnav">
  <a class="lv-jump" href="#lv-sec-prem" data-jump="lv-sec-prem">① 溢价率历史走势（重点）</a>
  <a class="lv-jump" href="#lv-sec-rt" data-jump="lv-sec-rt">② 场内实时行情与溢价</a>
  <a class="lv-jump" href="#lv-sec-otc" data-jump="lv-sec-otc">③ 场外基金信息与限购</a>
  <a class="lv-jump" href="#lv-sec-ann" data-jump="lv-sec-ann">④ 官方溢价风险公告</a>
  <a class="lv-jump" href="#lv-sec-method" data-jump="lv-sec-method">⑤ 口径与来源核对</a>
</div>

<h2 id="lv-sec-rt" style="margin-top:22px"><span class="num">A</span>场内实时行情与当前溢价（5 只：4 ETF + 1 LOF）</h2>
<div class="lv-card-grid">__LIVE_CARDS__</div>
<div class="tablebox"><table class="lv-table" id="lv-t-listed">
<thead><tr>
  <th>产品</th><th>最新价 / 行情时间</th><th>今日涨跌</th><th>成交额(亿)</th>
  <th>最新单位净值(FSRQ)</th>
  <th>实时修正溢价<br><span class="dim" style="font-weight:400">对齐最近美股收盘</span></th>
  <th>账面静态溢价<br><span class="dim" style="font-weight:400">现价÷最新净值(未扣昨夜美股)</span></th>
  <th>昨收对齐溢价<br><span class="dim" style="font-weight:400">参考站同口径快照</span></th>
  <th>近1年净值收益</th><th>管+托年费</th><th>规模(份额)</th><th style="text-align:left">二级交易与今日官方动态</th>
</tr></thead><tbody>__LISTED_ROWS__</tbody></table></div>
<p class="lv-note-inline">「实时修正溢价」公式：估算净值 = 最新净值 ×（最近已收盘美股标普500 ÷ 净值日 SPX 收盘）×（最新 USD/CNY ÷ 净值日 USDCNY 收盘），现价 ÷ 估算净值 − 1。
__ANCHOR_NOTE__ ES 期货最新 <b>__ES_PRICE__</b>（较昨结 __ES_CHG__%，报价时间 __ES_TIME__，__ES_STATE__），USD/CNY 最新 <b>__FX_NOW__</b>（__FX_TIME__）。点击表头可排序。</p>

<h2 id="lv-sec-prem"><span class="num">B</span>溢价率历史走势（场内 5 只可多选对比，官方净值+收盘价自算）</h2>
<div class="note blue" style="margin-top:8px">
  <b>默认口径（推荐）：收盘价 ÷ 昨夜美股收盘对应净值（FSRQ 严格早于当日的最近单位净值）− 1</b>。
  它把分母精确对齐到 A股收盘前最近一场已结束的美股（美东 t−1 收盘，对应 FSRQ=t−1），不含当夜尚未发生的美股涨跌；
  代表「收盘价相对昨夜资产锚点的溢价」，日内美股期货波动未扣除。上方当前实时修正溢价与历史收盘曲线的口径不同，特意分开展示、不混接成一条假曲线。
</div>
<div class="lv-series-bar" id="lv-series-bar"></div>
<div class="lv-toolbar">
  <div class="lv-pills" id="lv-range-pills">
    <button data-r="3m">近3月</button><button data-r="6m">近6月</button>
    <button data-r="1y" class="on">近1年</button><button data-r="3y">近3年</button>
    <button data-r="5y">近5年</button><button data-r="all">全部</button>
  </div>
  <div class="lv-pills" id="lv-metric-pills">
    <button data-m="a" class="on">对齐昨夜净值（主口径）</button>
    <button data-m="b">账面静态（披露滞后口径）</button>
  </div>
  <label><input type="checkbox" id="lv-show-halt" checked> 标记停复牌事件</label>
</div>
<div class="chart-wrap" id="lv-chart-wrap">
  <div id="lv-chart"></div>
  <div id="lv-tooltip"></div>
</div>
<div id="lv-daybar"></div>

<h3 style="margin-top:22px">所选区间统计（随产品、口径、时间范围实时重算）</h3>
<div class="tablebox"><table class="lv-table" id="lv-stat-table">
<thead><tr>
  <th style="text-align:left">产品</th><th>区间末值</th><th>均值</th><th>中位数</th>
  <th>区间最高</th><th>区间最低</th><th>末值历史分位</th>
  <th style="text-align:left">区间分布（&lt;0% / 0–3% / 3–6% / 6–10% / ≥10%）</th>
</tr></thead><tbody id="lv-stat-body"></tbody></table></div>
<p class="lv-note-inline">分布色带从左到右：折价 &lt;0%（绿）→ 0–3%（蓝）→ 3–6%（琥珀）→ 6–10%（橙红）→ ≥10%（深红）。仅为中性区间划分，不代表「合理」或买卖建议。</p>

<h3 style="margin-top:22px">每日数据明细（单只查看，含收盘价与所用对齐净值）</h3>
<div class="lv-toolbar">
  <label>查看产品 <select id="lv-detail-code">__DETAIL_OPTIONS__</select></label>
  <span class="dim" style="font-size:12px" id="lv-detail-info"></span>
</div>
<div class="tablebox"><table class="lv-table" id="lv-detail-table">
<thead><tr>
  <th>交易日 t</th><th>A股收盘价</th><th>对齐净值<br><span class="dim" style="font-weight:400">FSRQ 严格早于 t</span></th>
  <th>对齐净值日期</th><th>对齐溢价率（主口径）</th><th>账面静态溢价率</th>
</tr></thead><tbody id="lv-detail-body"></tbody></table></div>
<div style="margin:10px 0"><button class="lv-btn" id="lv-more-btn">加载更多（每次 +50 条）</button></div>

<h2 id="lv-sec-otc"><span class="num">C</span>场外基金信息与限购（16 只人民币份额，含 2026-11/12 新设 T 类）</h2>
<div class="note">
  <b>为什么参考站和你的旧额度表会看错：</b>
  ① 场外按基金净值申赎，<b>自身没有二级市场溢价率</b>（参考站场外行的「溢价率」本来就是空值）；下表「关联场内溢价」只针对有明确目标 ETF 的联接基金和 LOF 展示，帮助理解「如果买不进场外、转去场内买目标 ETF 要付多少溢价」，<b>不表示联接净值承担了这笔溢价</b>（已用日净值回归验证：联接净值与目标 ETF 净值相关性约 1.000，与场内价相关性仅 0.05–0.13）。
  ② 参考站把 161125 只归成场外、漏了场内 LOF 交易与溢价；又把非标普500市值加权的油气/消费/生物科技/信息科技/等权重/标普100 混进「标普500」分类。
  ③ 费率列为 F10 合同名义年费（管理+托管+销售服务），联接基金投自家目标 ETF 部分豁免本层管托费（中报穿透综合费率见「参与率与费率」页签）。份额规模按份额类别披露（截止 2026-09-30），T 类因成立不足一季暂未披露规模。
</div>
<div class="lv-toolbar" id="lv-otc-filter">
  <input type="text" id="lv-q" placeholder="搜索名称 / 代码（如 摩根、031530）" style="min-width:230px">
  <select id="lv-f-share"><option value="">全部份额类别</option><option>A</option><option>C</option><option>D</option><option>E</option><option value="T">T（投顾专属）</option></select>
  <select id="lv-f-status"><option value="">全部常规申购状态</option><option value="limit">仅基线有限额（非暂停）</option><option value="pause">基线暂停申购</option></select>
  <select id="lv-f-family"><option value="">全部基金公司</option><option>摩根</option><option>博时</option><option>易方达</option><option>天弘</option><option>华夏</option><option>国泰</option></select>
  <button class="lv-btn" id="lv-reset-filter">重置</button>
  <span class="dim" style="font-size:12px" id="lv-filter-count"></span>
</div>
<div class="tablebox"><table class="lv-table" id="lv-t-otc">
<thead><tr>
  <th>基金 / 代码</th><th>最新单位净值</th><th>近1月收益</th><th>近1年收益</th>
  <th title="F10 管理费率+托管费率+当前销售服务费率；鼠标悬停查看说明">管托销年费合计</th>
  <th>份额规模</th><th style="text-align:left">常规申购规则（公告口径）</th><th style="text-align:left">定投规则</th>
  <th style="text-align:left">赎回（含今日休市叠加提示）</th><th>关联场内实时溢价</th><th style="text-align:left">官方依据</th>
</tr></thead><tbody id="lv-otc-body">__OTC_ROWS__</tbody></table></div>
<p class="lv-note-inline">「近1月/近1年收益」按累计净值复权口径滚动计算（截至 FSRQ=__NAV_ASOF__），成立时间不足的窗口显示「—」（如 12-07 生效的博时 T、11-30 增设的天弘 T），不用几天涨幅冒充月度收益。</p>

<h2 id="lv-sec-ann"><span class="num">D</span>官方溢价风险提示与停复牌公告（最近更新）</h2>
<p>来源：天天基金公告中心（基金公司公告 PDF 原文直链）。当 QDII 场内溢价持续偏高时，基金公司会密集发布溢价风险提示、甚至申请开盘停牌 1 小时警示风险；这也是观察「溢价是否过热」的官方一手信号。</p>
<div class="tablebox"><table><thead><tr><th>公告日期</th><th>基金</th><th>类型</th><th style="text-align:left">公告标题（点击查看 PDF 原文）</th></tr></thead>
<tbody>__ANN_ROWS__</tbody></table></div>

<h2 id="lv-sec-method"><span class="num">E</span>数据来源、时点对齐与交叉核对</h2>
<div class="tablebox"><table>
<thead><tr><th style="text-align:left">数据项</th><th style="text-align:left">来源</th><th style="text-align:left">时点 / 口径说明</th></tr></thead>
<tbody>
<tr><td style="text-align:left">单位净值、申购/赎回状态</td><td style="text-align:left">天天基金官方净值披露接口 <code>api.fund.eastmoney.com/f10/lsjz</code> 与 <code>pingzhongdata</code>（带防 CDN 旧缓存参数），并用 lsjz 最新记录回补</td><td style="text-align:left">最新 <code>FSRQ=__NAV_ASOF__</code>。<code>FSRQ=d</code> 对应美东 d 日收盘。接口 <code>SHZT=开放赎回</code> 是常规合同状态，<b>不含节假日临时暂停</b>，故本页额外叠加官方节假日公告。</td></tr>
<tr><td style="text-align:left">场内价格、成交额、行情时间</td><td style="text-align:left">腾讯行情 <code>qt.gtimg.cn</code>（时间取第 30 字段交易所行情时间，不用服务器接收时间）+ 腾讯不复权日 K</td><td style="text-align:left">盘中实时价带具体时分秒；历史曲线只用 <code>&lt; 今天</code> 的已完成交易日收盘价，不把盘中价混进日频历史。</td></tr>
<tr><td style="text-align:left">标普500 收盘点位与汇率</td><td style="text-align:left">标普500 日线：东方财富 <code>100.SPX</code>，与腾讯 <code>usINX</code> 交叉核对一致（__SPX_LAST__）；汇率：在岸 USDCNY（腾讯 <code>whUSDCNY</code>）</td><td style="text-align:left">净值日 SPX 收盘到最近已收盘 SPX 的变化 + 即期汇率变化折算估算净值。在岸即期汇率与各家基金估值汇率可能有零点零几个百分点差异。</td></tr>
<tr><td style="text-align:left">费率、规模、成立日、业绩基准</td><td style="text-align:left">天天基金 F10 基本概况（<code>jbgk</code>），新产品费率与 T 类规则核对基金产品资料概要及增设公告 PDF</td><td style="text-align:left">规模截至 __SCALE_DATE__（季报披露值，非实时估值规模）；博时 T 推广期销售服务费 0% 截至 2026-12-31。</td></tr>
<tr><td style="text-align:left">限购 / 定投规则</td><td style="text-align:left">基金公司公告 PDF 原文逐份核读（见每行「公告原文」链接）+ 脚本每次运行自动检查是否有更晚的新限购/恢复公告（有则红色置顶提醒）</td><td style="text-align:left">基线规则均已精确到生效日期与限额（含直销/代销差异、单账户单日累计与拒绝规则）。参考站的 <code>purchase_limit</code>、静态网页交易状态缓存滞后或混淆一级/二级市场，未直接采用。</td></tr>
<tr><td style="text-align:left">参考站交叉核对</td><td style="text-align:left"><a href="https://www.ibyteai.cn/funds?trading_type=0&amp;keyword=%E6%A0%87%E6%99%AE500" target="_blank" rel="noopener">ibyteai（定满仓）基金库</a> —— 仅作抽样比对</td><td style="text-align:left">本页自算的「收盘价÷严格早于当日的最近 FSRQ 净值」序列，与 ibyteai 513500 近 1 年序列核对：<b>__CC_MATCH__/__CC_TOTAL__ 天完全一致，最大差 __CC_DIFF__ pp</b>。参考站列表页的 <code>premium_rate</code> 实为最近一个已完成交易日的收盘对齐值（本页「昨收对齐溢价」列与之同口径），并非盘中实时值；其「跟踪误差」列未注明窗口口径，本页不予采用。</td></tr>
<tr><td style="text-align:left">明确排除的非目标产品</td><td style="text-align:left" colspan="2">美元份额（017642/017643、003718/012861、018066、013425/013499：币种不同不混入人民币收益横比）；标普500等权重（096001）、标普油气（159518/513350）、标普消费（159529）、标普生物科技（159502）、易方达标普信息科技（161128）、长信标普100等权重（519981）、标普A股红利（562060）等非「标普500市值加权」指数（尽管参考站分类把它们归在 category_id=2「标普500」下）。</td></tr>
</tbody></table></div>

<div class="lv-disclaimer">
  <b>免责声明</b>：以上内容基于公开数据和量化分析，仅供参考，不构成投资建议。市场有风险，投资需谨慎。任何投资决策应结合个人风险承受能力、资金状况和投资目标独立判断，必要时咨询持牌专业机构。过往表现不预示未来收益。<br>
  本页所列溢价率为按公开净值与行情口径计算的参考值，与交易所实时 IOPV、券商 App 盘口口径或可能存在小幅差异；QDII 额度与限购规则随时可能由基金管理人调整，下单前请以基金公司最新公告及销售机构页面校验为准。
</div>
"""

    options_html = "".join('<option value="%s">%s（%s）</option>' % (x["code"], esc(x["short"]), esc(x["code"])) for x in listed)
    warns = fd.get("warnings") or []
    warn_html = ""
    if warns:
        warn_html = ('<div class="note" style="background:#fffbeb;border-color:#fde68a;color:#92400e">'
                     '<b>数据健康提示：</b>本轮部分数据源响应超时，以下字段已沿用上次成功快照（未填 0、未编造），下次定时运行会自动重试恢复：'
                     '<ul style="margin:4px 0 0;padding-left:18px">' + "".join("<li>%s</li>" % esc(w) for w in warns) + "</ul></div>")

    html_doc = (html_doc
                .replace("__WARN_HTML__", warn_html)
                .replace("__LI1__", li1)
                .replace("__LI2__", li2)
                .replace("__ANCHOR_NOTE__", anchor_note)
                .replace("__NAV_ASOF__", esc(nav_asof))
                .replace("__APHASE__", esc(fd.get("a_share_phase")))
                .replace("__GEN__", esc(fd.get("generated_at")))
                .replace("__SPX_LAST__", ("%.2f" % spx.get("last_close")) if spx.get("last_close") else "—")
                .replace("__SPX_LAST_DATE__", esc(spx.get("last_date")))
                .replace("__SPX_CHG__", ("%.3f" % spx.get("spx_chg_since_nav_pct")) if spx.get("spx_chg_since_nav_pct") is not None else "0")
                .replace("__ES_PRICE__", ("%.2f" % (fd.get("es_futures") or {}).get("price")) if (fd.get("es_futures") or {}).get("price") else "—")
                .replace("__ES_CHG__", ("+%.2f%%" % (fd.get("es_futures") or {}).get("chg_pct")) if (fd.get("es_futures") or {}).get("chg_pct") is not None else "—")
                .replace("__ES_TIME__", esc((fd.get("es_futures") or {}).get("quote_time") or "—"))
                .replace("__ES_STATE__", "当前报价在 20 分钟内、期货活跃交易中" if (fd.get("es_futures") or {}).get("active") else "报价已静止，当前美股/期货休市或非交易时段")
                .replace("__FX_NOW__", ("%.4f" % fx.get("price")) if fx.get("price") else "—")
                .replace("__FX_TIME__", esc(fx.get("time") or "—"))
                .replace("__SCALE_DATE__", esc(listed[0].get("scale_date") if listed else "—"))
                .replace("__LIVE_CARDS__", "".join(cards_html))
                .replace("__LISTED_ROWS__", "".join(lrows))
                .replace("__DETAIL_OPTIONS__", options_html)
                .replace("__OTC_ROWS__", "".join(orows))
                .replace("__ANN_ROWS__", ann_html)
                .replace("__CC_MATCH__", str(cc.get("matched") or 0))
                .replace("__CC_TOTAL__", str(cc.get("total") or 0))
                .replace("__CC_DIFF__", str(cc.get("max_abs_diff_pp") if cc.get("max_abs_diff_pp") is not None else "—")))
    return html_doc


PANEL_JS = r"""
<script>
window.__FUND_DATA__ = __DATA_JSON__;
(function(){
  var D = window.__FUND_DATA__;
  if (!D || !D.history) return;
  var listed = D.listed || [];
  var byCode = {};
  listed.forEach(function(x){ byCode[x.code] = x; });

  // 平滑页内跳转（不触发浏览器原生锚点闪烁）
  document.querySelectorAll('[data-jump]').forEach(function(a){
    a.addEventListener('click', function(ev){
      ev.preventDefault();
      var el = document.getElementById(a.getAttribute('data-jump'));
      if (el) el.scrollIntoView({behavior:'smooth', block:'start'});
    });
  });

  // 表格排序（场内 & 场外）
  function bindSort(tableId){
    var tb = document.getElementById(tableId);
    if (!tb || !tb.tBodies.length) return;
    var ths = tb.querySelectorAll('thead th');
    Array.prototype.forEach.call(ths, function(th, idx){
      th.addEventListener('click', function(){
        var body = tb.tBodies[0];
        var rows = Array.prototype.slice.call(body.rows);
        var dir = th.dataset.dir === 'asc' ? -1 : 1;
        Array.prototype.forEach.call(ths, function(o){ delete o.dataset.dir; });
        th.dataset.dir = dir === 1 ? 'asc' : 'desc';
        rows.sort(function(a, b){
          var ca = a.cells[idx], cb = b.cells[idx];
          if (!ca || !cb) return 0;
          var va = ca.getAttribute('data-v'), vb = cb.getAttribute('data-v');
          var na = va !== null ? parseFloat(va) : NaN;
          var nb = vb !== null ? parseFloat(vb) : NaN;
          if (!isNaN(na) && !isNaN(nb)) return (na - nb) * dir;
          return ca.textContent.localeCompare(cb.textContent, 'zh-CN') * dir;
        });
        rows.forEach(function(r){ body.appendChild(r); });
      });
    });
  }
  bindSort('lv-t-listed');
  bindSort('lv-t-otc');

  // 场外筛选
  function applyOtcFilter(){
    var q = (document.getElementById('lv-q').value || '').trim().toLowerCase();
    var sh = document.getElementById('lv-f-share').value;
    var st = document.getElementById('lv-f-status').value;
    var fm = document.getElementById('lv-f-family').value;
    var rows = document.querySelectorAll('#lv-otc-body tr');
    var shown = 0;
    Array.prototype.forEach.call(rows, function(r){
      var ok = true;
      if (q && (r.getAttribute('data-text') || '').indexOf(q) < 0) ok = false;
      if (sh && r.getAttribute('data-share') !== sh) ok = false;
      if (st && r.getAttribute('data-status') !== st) ok = false;
      if (fm && r.getAttribute('data-family') !== fm) ok = false;
      r.style.display = ok ? '' : 'none';
      if (ok) shown++;
    });
    document.getElementById('lv-filter-count').textContent = '显示 ' + shown + ' / ' + rows.length + ' 只';
  }
  ['lv-q','lv-f-share','lv-f-status','lv-f-family'].forEach(function(id){
    document.getElementById(id).addEventListener('input', applyOtcFilter);
    document.getElementById(id).addEventListener('change', applyOtcFilter);
  });
  document.getElementById('lv-reset-filter').addEventListener('click', function(){
    document.getElementById('lv-q').value = '';
    document.getElementById('lv-f-share').value = '';
    document.getElementById('lv-f-status').value = '';
    document.getElementById('lv-f-family').value = '';
    applyOtcFilter();
  });
  applyOtcFilter();

  // 溢价历史走势状态
  var state = { selected: ['513500','513650','159655','159612','161125'], range: '1y', metric: 'a', showHalt: true };
  var detailState = { code: '513500', shown: 30 };
  var dates = D.history.dates || [];
  var nDates = dates.length;

  function renderSeriesBar(){
    var bar = document.getElementById('lv-series-bar');
    bar.innerHTML = listed.map(function(x){
      var on = state.selected.indexOf(x.code) >= 0;
      return '<span class="lv-schip ' + (on ? 'on' : '') + '" data-code="' + x.code + '" style="' + (on ? 'color:' + x.color : '') + '">'
        + '<i class="dot2" style="background:' + (on ? x.color : '#cbd5e1') + '"></i>' + x.short + '</span>';
    }).join('');
    Array.prototype.forEach.call(bar.querySelectorAll('.lv-schip'), function(el){
      el.addEventListener('click', function(){
        var c = el.getAttribute('data-code');
        var i = state.selected.indexOf(c);
        if (i >= 0) {
          if (state.selected.length > 1) state.selected.splice(i, 1);
        } else {
          state.selected.push(c);
        }
        renderAllChart();
      });
    });
  }

  function windowStartIdx(){
    var r = state.range;
    if (r === 'all') return 0;
    var daysBack = {'3m':92,'6m':183,'1y':365,'3y':1096,'5y':1826}[r] || 365;
    var endIso = dates[nDates - 1] || '2026-12-24';
    var dt = new Date(endIso + 'T00:00:00Z');
    dt.setUTCDate(dt.getUTCDate() - daysBack);
    var cut = dt.toISOString().slice(0, 10);
    var lo = 0, hi = nDates - 1, ans = 0;
    while (lo <= hi) {
      var mid = (lo + hi) >> 1;
      if (dates[mid] >= cut) { ans = mid; hi = mid - 1; } else { lo = mid + 1; }
    }
    return ans;
  }

  // 停复牌事件索引：date -> {codes:[], items:[]}
  var haltMap = {};
  listed.forEach(function(x){
    (x.risk_ann || []).forEach(function(a){
      if (a.kind !== 'halt') return;
      if (!haltMap[a.date]) haltMap[a.date] = [];
      haltMap[a.date].push({code: x.code, short: x.short, title: a.title, url: a.url});
    });
  });

  function escHtml(s){
    return String(s == null ? '' : s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');
  }

  function renderChart(){
    var wrap = document.getElementById('lv-chart');
    var i0 = windowStartIdx();
    var subDates = dates.slice(i0);
    var N = subDates.length;
    var metric = state.metric;
    var W = 980, H = 390, L = 58, R = 22, T = 34, B = 46;
    var pw = W - L - R, ph = H - T - B;
    var vmin = Infinity, vmax = -Infinity;
    state.selected.forEach(function(c){
      var arr = (D.history.series[c] || {})[metric] || [];
      for (var i = i0; i < nDates; i++) {
        var v = arr[i];
        if (v !== null && v !== undefined) {
          if (v < vmin) vmin = v;
          if (v > vmax) vmax = v;
        }
      }
    });
    if (!isFinite(vmin)) { vmin = 0; vmax = 1; }
    var pad = (vmax - vmin) * 0.08 || 1;
    vmin -= pad; vmax += pad;
    // 刻度取整
    var rawStep = (vmax - vmin) / 4;
    var mag = Math.pow(10, Math.floor(Math.log(rawStep) / Math.LN10));
    var norm = rawStep / mag;
    var step = (norm >= 5 ? 5 : (norm >= 2.5 ? 2.5 : (norm >= 2 ? 2 : 1))) * mag;
    var y0 = Math.floor(vmin / step) * step, y1 = Math.ceil(vmax / step) * step;
    if (y1 === y0) y1 = y0 + step;
    vmin = y0; vmax = y1;

    function xPos(i){ return L + (N <= 1 ? 0 : i * pw / (N - 1)); }
    function yPos(v){ return T + (vmax - v) * ph / (vmax - vmin); }

    var svg = [];
    svg.push('<svg viewBox="0 0 ' + W + ' ' + H + '" id="lv-svg" xmlns="http://www.w3.org/2000/svg" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif">');
    // 网格与 y 轴标签
    for (var yv = vmin; yv <= vmax + step * 0.01; yv += step) {
      var yy = yPos(yv);
      var isZero = Math.abs(yv) < step * 0.05;
      svg.push('<line x1="' + L + '" y1="' + yy.toFixed(1) + '" x2="' + (W - R) + '" y2="' + yy.toFixed(1) + '" stroke="' + (isZero ? '#94a3b8' : '#e6e9ef') + '" stroke-width="' + (isZero ? 1.2 : 1) + '" ' + (isZero ? 'stroke-dasharray="4,3"' : '') + '/>');
      var lbl = (Math.abs(yv) < 1e-9 ? '0' : (yv > 0 ? '+' : '') + yv.toFixed(step < 1 ? 1 : 0)) + '%';
      svg.push('<text x="' + (L - 8) + '" y="' + (yy + 4).toFixed(1) + '" text-anchor="end" font-size="11" fill="#6b7280">' + lbl + '</text>');
    }
    // x 轴刻度（约 7 个）
    var tickCount = Math.min(7, N);
    var seenLbl = {};
    for (var ti = 0; ti < tickCount; ti++) {
      var idx = tickCount <= 1 ? 0 : Math.round(ti * (N - 1) / (tickCount - 1));
      var ds = subDates[idx] || '';
      var lblX = state.range === '3m' || state.range === '6m' ? ds.slice(5) : ds.slice(0, 7);
      if (tickCount >= 6 && state.range === '3m') lblX = ds.slice(5);
      var xx = xPos(idx);
      svg.push('<line x1="' + xx.toFixed(1) + '" y1="' + (H - B) + '" x2="' + xx.toFixed(1) + '" y2="' + (H - B + 4) + '" stroke="#94a3b8"/>');
      svg.push('<text x="' + xx.toFixed(1) + '" y="' + (H - B + 20) + '" text-anchor="middle" font-size="11" fill="#6b7280">' + lblX + '</text>');
    }
    svg.push('<line x1="' + L + '" y1="' + (H - B) + '" x2="' + (W - R) + '" y2="' + (H - B) + '" stroke="#cbd5e1"/>');

    // 停复牌事件标记（顶部小菱形行 + 细点线，按当日是否有选中基金停复牌绘制，避免过密：只在图上画前 40 个间隔均匀的点？改为只画竖向浅红细虚线，仅画「有重大停复牌公告」且数量<=80时；若太多则只画最近 30 个事件日并在图注说明）
    var haltIndices = [];
    if (state.showHalt) {
      for (var k = i0; k < nDates; k++) {
        var hd = dates[k];
        var items = haltMap[hd] || [];
        var hasSel = items.some(function(it){ return state.selected.indexOf(it.code) >= 0; });
        if (hasSel) haltIndices.push(k);
      }
      // 控制标记密度：最多画 45 条浅虚线（等距抽样）+ 顶部小三角，详情通过光标详情栏完整列出
      var stride = Math.max(1, Math.ceil(haltIndices.length / 45));
      for (var hi2 = 0; hi2 < haltIndices.length; hi2 += stride) {
        var ix = haltIndices[hi2];
        var lx = xPos(ix - i0);
        svg.push('<line x1="' + lx.toFixed(1) + '" y1="' + T + '" x2="' + lx.toFixed(1) + '" y2="' + (H - B) + '" stroke="#fca5a5" stroke-width="0.8" stroke-dasharray="2,4" opacity="0.55"/>');
        svg.push('<path d="M ' + lx.toFixed(1) + ' ' + (T - 5) + ' L ' + (lx + 4).toFixed(1) + ' ' + (T - 11) + ' L ' + (lx - 4).toFixed(1) + ' ' + (T - 5) + ' Z" fill="#ef4444" opacity="0.85"/>');
      }
      if (haltIndices.length > 45) {
        svg.push('<text x="' + (W - R) + '" y="13" text-anchor="end" font-size="10.5" fill="#94a3b8">停复牌事件较密，竖虚线已抽样显示，完整明细见光标日期栏与下方公告表</text>');
      }
    }

    // 折线
    state.selected.forEach(function(c){
      var meta = byCode[c] || {};
      var arr = (D.history.series[c] || {})[metric] || [];
      var pts = [];
      for (var i = i0; i < nDates; i++) {
        var v = arr[i];
        if (v !== null && v !== undefined) {
          pts.push(xPos(i - i0).toFixed(1) + ',' + yPos(v).toFixed(1));
        }
      }
      if (pts.length) {
        svg.push('<polyline fill="none" stroke="' + (meta.color || '#2563eb') + '" stroke-width="1.7" stroke-linejoin="round" points="' + pts.join(' ') + '"/>');
      }
    });

    // 光标辅助元素（初始隐藏）
    svg.push('<g id="lv-cross" style="display:none">'
      + '<line id="lv-cross-line" y1="' + T + '" y2="' + (H - B) + '" stroke="#475569" stroke-width="1" stroke-dasharray="3,3"/>'
      + '<g id="lv-cross-dots"></g></g>');
    svg.push('<rect id="lv-hit" x="' + L + '" y="' + T + '" width="' + pw + '" height="' + ph + '" fill="transparent"/>');
    svg.push('</svg>');
    wrap.innerHTML = svg.join('');

    function showAt(globalIdx, clientX){
      globalIdx = Math.max(i0, Math.min(nDates - 1, globalIdx));
      var ds = dates[globalIdx];
      var svgEl = document.getElementById('lv-svg');
      var rect = svgEl.getBoundingClientRect();
      var scaleX = W / rect.width;
      var localIdx = globalIdx - i0;
      var cx = xPos(localIdx);
      document.getElementById('lv-cross').style.display = '';
      var cl = document.getElementById('lv-cross-line');
      cl.setAttribute('x1', cx); cl.setAttribute('x2', cx);
      var dots = [];
      var tipRows = [];
      state.selected.forEach(function(c){
        var s = D.history.series[c] || {};
        var v = s[metric][globalIdx];
        var meta = byCode[c] || {};
        if (v !== null && v !== undefined) {
          var yy = yPos(v);
          dots.push('<circle cx="' + cx.toFixed(1) + '" cy="' + yy.toFixed(1) + '" r="3.6" fill="#fff" stroke="' + meta.color + '" stroke-width="2"/>');
          tipRows.push('<div style="display:flex;justify-content:space-between;gap:14px"><span><i style="display:inline-block;width:7px;height:7px;border-radius:50%;background:' + meta.color + ';margin-right:5px"></i>' + escHtml(meta.short) + '</span><b>' + (v >= 0 ? '+' : '') + v.toFixed(2) + '%</b></div>');
        }
      });
      document.getElementById('lv-cross-dots').innerHTML = dots.join('');

      var wrapBox = document.getElementById('lv-chart-wrap').getBoundingClientRect();
      var tip = document.getElementById('lv-tooltip');
      tip.innerHTML = '<div style="font-weight:600;margin-bottom:4px">' + ds + '（收盘）</div>' + tipRows.join('');
      tip.style.display = 'block';
      var pxInWrap = (cx * scaleX) + (rect.left - wrapBox.left) + 14;
      var tw = tip.offsetWidth || 210;
      if (pxInWrap + tw > wrapBox.width - 10) pxInWrap = pxInWrap - tw - 28;
      tip.style.left = Math.max(4, pxInWrap) + 'px';
      tip.style.top = '16px';

      // 下方当日详情栏（含净值/收盘价与官方停复牌链接）
      var firstC = state.selected[0];
      var s0 = D.history.series[firstC] || {};
      var closeAll = [];
      state.selected.forEach(function(c){
        var s = D.history.series[c] || {};
        closeAll.push((byCode[c] || {}).short + ' 收 ' + (s.c[globalIdx] != null ? Number(s.c[globalIdx]).toFixed(3) : '—'));
      });
      var evs = (haltMap[ds] || []).filter(function(it){ return state.selected.indexOf(it.code) >= 0; });
      var evHtml = evs.length ? '<br><span style="color:#b45309">当日官方停复牌公告（共 ' + evs.length + ' 条，链接点击看 PDF）：</span><br>' +
        evs.slice(0, 8).map(function(e){
          return '<a href="' + escHtml(e.url) + '" target="_blank" rel="noopener">' + escHtml(e.short + '：' + e.title) + ' ↗</a>';
        }).join(' ') + (evs.length > 8 ? '<span class="dim">…其余 ' + (evs.length - 8) + ' 条见下方公告表</span>' : '') : '';
      var navInfo = s0.nd[globalIdx] ? (' ｜ 主口径净值基准 FSRQ=' + s0.nd[globalIdx]) : '';
      document.getElementById('lv-daybar').innerHTML = '<b>' + ds + '</b> ｜ ' + escHtml(closeAll.join('，')) + navInfo + evHtml;
    }

    function hideCross(){
      var g = document.getElementById('lv-cross');
      if (g) g.style.display = 'none';
      document.getElementById('lv-tooltip').style.display = 'none';
    }

    var hit = document.getElementById('lv-hit');
    hit.addEventListener('mousemove', function(ev){
      var r = hit.getBoundingClientRect();
      var frac = (ev.clientX - r.left) / r.width;
      frac = Math.max(0, Math.min(1, frac));
      var localIdx = Math.round(frac * (N - 1));
      showAt(i0 + localIdx, ev.clientX);
    });
    hit.addEventListener('mouseleave', hideCross);
    hit.addEventListener('touchstart', function(ev){
      if (ev.touches && ev.touches[0]) {
        var r = hit.getBoundingClientRect();
        var frac = Math.max(0, Math.min(1, (ev.touches[0].clientX - r.left) / r.width));
        showAt(i0 + Math.round(frac * (N - 1)), ev.touches[0].clientX);
      }
    }, {passive:true});

    // 默认详情栏展示最新交易日
    if (nDates > 0) {
      var lastIdx = nDates - 1;
      var lastD = dates[lastIdx];
      var summary = listed.map(function(x){
        var s = D.history.series[x.code];
        var v = s.a[lastIdx];
        return x.short + ' <b>' + (v != null ? '+' + v.toFixed(2) + '%' : '—') + '</b>';
      }).join(' · ');
      var evLast = haltMap[lastD] || [];
      var evTxt = evLast.length ? (' ｜ 当日有 ' + evLast.length + ' 条停复牌类公告（鼠标移入图表可点链接，或查看下方「官方溢价风险提示与停复牌公告」表）') : '';
      document.getElementById('lv-daybar').innerHTML = '最新已完成交易日 <b>' + lastD + '</b> 收盘对齐溢价：' + summary + evTxt + '<br><span class="dim" style="font-size:11.5px">提示：鼠标移入图表可查看任意交易日详情及当日停复牌官方公告链接；上方「实时修正溢价」卡片为今日盘中值，未混入下方历史收盘曲线。</span>';
    }
  }

  function fmtStat(v){
    return v == null ? '—' : ((v >= 0 ? '+' : '') + v.toFixed(2) + '%');
  }

  function renderStats(){
    var i0 = windowStartIdx();
    var metric = state.metric;
    var body = document.getElementById('lv-stat-body');
    var htmlRows = [];
    state.selected.forEach(function(c){
      var meta = byCode[c] || {};
      var arr = (D.history.series[c] || {})[metric] || [];
      var vals = [], dts = [];
      for (var i = i0; i < nDates; i++) {
        if (arr[i] !== null && arr[i] !== undefined) { vals.push(arr[i]); dts.push(dates[i]); }
      }
      if (!vals.length) return;
      var lastV = vals[vals.length - 1];
      var sum = vals.reduce(function(a,b){return a+b;}, 0);
      var mean = sum / vals.length;
      var sv = vals.slice().sort(function(a,b){return a-b;});
      var median = sv.length % 2 ? sv[(sv.length - 1) >> 1] : (sv[sv.length / 2 - 1] + sv[sv.length / 2]) / 2;
      var maxV = Math.max.apply(null, vals), minV = Math.min.apply(null, vals);
      var maxD = dts[vals.indexOf(maxV)], minD = dts[vals.indexOf(minV)];
      var le = vals.filter(function(v){ return v <= lastV + 1e-9; }).length;
      var pctRank = le / vals.length * 100;
      var bins = [0,0,0,0,0];
      vals.forEach(function(v){
        if (v < 0) bins[0]++;
        else if (v < 3) bins[1]++;
        else if (v < 6) bins[2]++;
        else if (v < 10) bins[3]++;
        else bins[4]++;
      });
      var cols = ['#0d9488','#3b82f6','#f59e0b','#ef4444','#991b1b'];
      var tips = [];
      for (var b = 0; b < 5; b++) {
        var pctB = bins[b] / vals.length * 100;
        tips.push(bins[b] + '天(' + pctB.toFixed(1) + '%)');
      }
      var bar = '<div class="lv-dist" title="' + escHtml(tips.join(' / ')) + '">';
      for (var b2 = 0; b2 < 5; b2++) {
        var pctB2 = bins[b2] / vals.length * 100;
        if (pctB2 > 0) bar += '<i style="width:' + pctB2.toFixed(2) + '%;background:' + cols[b2] + '"></i>';
      }
      bar += '</div><div style="font-size:11px;color:#6b7280;margin-top:3px">'
        + bins[0] + ' / ' + bins[1] + ' / ' + bins[2] + ' / ' + bins[3] + ' / ' + bins[4] + ' 天（共 ' + vals.length + ' 天）</div>';
      htmlRows.push('<tr><td style="text-align:left"><span class="dot" style="background:' + meta.color + '"></span><b>' + escHtml(meta.short) + '</b></td>'
        + '<td data-v="' + lastV.toFixed(2) + '"><b>' + fmtStat(lastV) + '</b></td>'
        + '<td data-v="' + mean.toFixed(2) + '">' + fmtStat(mean) + '</td>'
        + '<td data-v="' + median.toFixed(2) + '">' + fmtStat(median) + '</td>'
        + '<td data-v="' + maxV.toFixed(2) + '">' + fmtStat(maxV) + '<span class="lv-code">' + maxD + '</span></td>'
        + '<td data-v="' + minV.toFixed(2) + '">' + fmtStat(minV) + '<span class="lv-code">' + minD + '</span></td>'
        + '<td data-v="' + pctRank.toFixed(1) + '">' + pctRank.toFixed(1) + '%</td>'
        + '<td>' + bar + '</td></tr>');
    });
    body.innerHTML = htmlRows.join('');
  }

  function renderDetail(resetCount){
    if (resetCount) detailState.shown = 30;
    var c = detailState.code;
    detailState.code = document.getElementById('lv-detail-code').value || c;
    c = detailState.code;
    var i0 = windowStartIdx();
    var s = D.history.series[c] || {};
    var rows = [];
    for (var i = nDates - 1; i >= i0; i--) {
      if (s.c[i] !== null && s.c[i] !== undefined) rows.push(i);
    }
    var shown = rows.slice(0, detailState.shown);
    var htmlRows = shown.map(function(i){
      var av = s.a[i], bv = s.b[i];
      return '<tr><td>' + dates[i] + '</td><td>' + Number(s.c[i]).toFixed(3) + '</td>'
        + '<td>' + (s.n[i] != null ? Number(s.n[i]).toFixed(4) : '—') + '</td>'
        + '<td>' + (s.nd[i] || '—') + '</td>'
        + '<td><b>' + (av != null ? (av >= 0 ? '+' : '') + av.toFixed(2) + '%' : '—') + '</b></td>'
        + '<td>' + (bv != null ? (bv >= 0 ? '+' : '') + bv.toFixed(2) + '%' : '—') + '</td></tr>';
    });
    document.getElementById('lv-detail-body').innerHTML = htmlRows.join('');
    document.getElementById('lv-detail-info').textContent = '当前图表时间范围内共 ' + rows.length + ' 个交易日，已显示 ' + Math.min(shown.length, rows.length) + ' 条';
    document.getElementById('lv-more-btn').style.display = shown.length < rows.length ? '' : 'none';
  }

  function renderAllChart(){
    renderSeriesBar();
    renderChart();
    renderStats();
    renderDetail(true);
  }

  Array.prototype.forEach.call(document.querySelectorAll('#lv-range-pills button'), function(b){
    b.addEventListener('click', function(){
      Array.prototype.forEach.call(document.querySelectorAll('#lv-range-pills button'), function(o){ o.classList.remove('on'); });
      b.classList.add('on');
      state.range = b.getAttribute('data-r');
      renderAllChart();
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('#lv-metric-pills button'), function(b){
    b.addEventListener('click', function(){
      Array.prototype.forEach.call(document.querySelectorAll('#lv-metric-pills button'), function(o){ o.classList.remove('on'); });
      b.classList.add('on');
      state.metric = b.getAttribute('data-m');
      renderAllChart();
    });
  });
  document.getElementById('lv-show-halt').addEventListener('change', function(e){
    state.showHalt = e.target.checked;
    renderChart();
  });
  document.getElementById('lv-detail-code').addEventListener('change', function(){
    renderDetail(true);
  });
  document.getElementById('lv-more-btn').addEventListener('click', function(){
    detailState.shown += 50;
    renderDetail(false);
  });

  renderAllChart();
})();
</script>
"""


def build_script(fd):
    data_json = json.dumps(fd, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return PANEL_JS.replace("__DATA_JSON__", data_json)
