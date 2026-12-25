# -*- coding: utf-8 -*-
"""
把 data/analysis.json 渲染成单文件交互报告 index.html（无外部依赖，可离线打开）。

用法：python scripts/build_site.py
"""
import json
import os
import build_live_panel as blv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "analysis.json")

TPL = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' rx='4' fill='%232563eb'/%3E%3C/svg%3E">
<title>中国标普500标的对比 · 最新官方数据与溢价率走势</title>
<style>
:root{
  --bg:#f6f7f9; --panel:#ffffff; --ink:#1a1d21; --ink2:#4a5058; --ink3:#7c848e;
  --line:#e3e6ea; --line2:#eef1f4;
  --blue:#2563eb; --blue-bg:#eff4ff;
  --green:#0d9488; --green-bg:#e9f7f5;
  --amber:#b45309; --amber-bg:#fdf5e6;
  --red:#c0392b; --red-bg:#fdf0ee;
  --violet:#6d28d9; --violet-bg:#f4f0ff;
  --radius:10px;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:14px;line-height:1.65;
}
.wrap{max-width:1180px;margin:0 auto;padding:32px 22px 80px}
h1{font-size:27px;line-height:1.35;margin:0 0 10px;letter-spacing:-.2px}
h2{font-size:19px;margin:44px 0 6px;letter-spacing:-.1px}
h2 .num{color:var(--ink3);font-weight:600;margin-right:8px;font-variant-numeric:tabular-nums}
h3{font-size:15px;margin:26px 0 8px}
p{margin:9px 0;color:var(--ink2)}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline}
code{background:#eef1f4;padding:1px 5px;border-radius:4px;font-size:12.5px;
  font-family:ui-monospace,SFMono-Regular,Consolas,monospace}
.sub{color:var(--ink3);font-size:13.5px;margin:0 0 4px}
.hero{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:26px 28px;margin-bottom:22px}
.tagrow{display:flex;flex-wrap:wrap;gap:7px;margin-top:14px}
.tag{background:var(--blue-bg);color:var(--blue);border-radius:999px;padding:3px 11px;font-size:12.5px;font-weight:500}
.tag.g{background:var(--green-bg);color:var(--green)}
.tag.a{background:var(--amber-bg);color:var(--amber)}
.tag.v{background:var(--violet-bg);color:var(--violet)}
.lede{font-size:15.5px;color:var(--ink);border-left:3px solid var(--blue);padding-left:14px;margin:16px 0 4px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(228px,1fr));gap:12px;margin:18px 0 6px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:15px 17px}
.card .k{font-size:12.5px;color:var(--ink3);margin-bottom:5px}
.card .v{font-size:22px;font-weight:650;font-variant-numeric:tabular-nums;letter-spacing:-.5px}
.card .d{font-size:12.5px;color:var(--ink3);margin-top:5px;line-height:1.5}
.tabs{display:flex;gap:4px;flex-wrap:wrap;margin:26px 0 0;border-bottom:1px solid var(--line)}
.tab{padding:9px 15px;border:none;background:none;cursor:pointer;font-size:13.5px;color:var(--ink3);
  border-bottom:2px solid transparent;font-family:inherit;font-weight:500}
.tab:hover{color:var(--ink)}
.tab.on{color:var(--blue);border-bottom-color:var(--blue)}
.panel{display:none;padding-top:18px}
.panel.on{display:block}
.tablebox{overflow-x:auto;background:var(--panel);border:1px solid var(--line);border-radius:var(--radius)}
table{border-collapse:collapse;width:100%;font-size:13px;font-variant-numeric:tabular-nums}
th,td{padding:9px 11px;text-align:right;border-bottom:1px solid var(--line2);white-space:nowrap}
th{background:#fafbfc;color:var(--ink2);font-weight:600;font-size:12.5px;position:sticky;top:0;
  cursor:pointer;user-select:none}
th:first-child,td:first-child{text-align:left;position:sticky;left:0;background:var(--panel);z-index:1}
th:first-child{background:#fafbfc;z-index:2}
tbody tr:hover td{background:#fafbfc}
tbody tr:hover td:first-child{background:#fafbfc}
td.name{font-weight:600}
td .code{color:var(--ink3);font-weight:400;font-size:11.5px;margin-left:5px;font-family:ui-monospace,monospace}
.hi{color:var(--green);font-weight:650}
.lo{color:var(--red);font-weight:650}
.dim{color:var(--ink3)}
.bar{position:relative;height:8px;background:#eef1f4;border-radius:4px;min-width:64px;overflow:hidden}
.bar>i{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:var(--blue)}
.bar.g>i{background:var(--green)}
.bar.a>i{background:#d99a2b}
.chip{display:inline-block;padding:1px 7px;border-radius:5px;font-size:11.5px;font-weight:500}
.chip.etf{background:var(--blue-bg);color:var(--blue)}
.chip.link{background:var(--green-bg);color:var(--green)}
.chip.fof{background:var(--amber-bg);color:var(--amber)}
.chip.direct{background:var(--violet-bg);color:var(--violet)}
.chip.ew{background:#eef1f4;color:var(--ink2)}
.note{background:var(--amber-bg);border:1px solid #f0dcb4;border-radius:var(--radius);
  padding:13px 16px;margin:14px 0;font-size:13px;color:#6b4a10}
.note b{color:#7a4d05}
.note.blue{background:var(--blue-bg);border-color:#d3e0fb;color:#1e3a8a}
.note.blue b{color:#1e40af}
.note.gray{background:#f2f4f6;border-color:var(--line);color:var(--ink2)}
.note.gray b{color:var(--ink)}
ul,ol{color:var(--ink2);padding-left:22px;margin:9px 0}
li{margin:5px 0}
.legend{display:flex;gap:16px;flex-wrap:wrap;font-size:12.5px;color:var(--ink3);margin:9px 0 0}
.legend span{display:flex;align-items:center;gap:6px}
.dot{width:9px;height:9px;border-radius:3px;display:inline-block}
details{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:11px 15px;margin:8px 0}
details summary{cursor:pointer;font-weight:600;font-size:13.5px;color:var(--ink)}
details p,details li{font-size:13px}
.rawtext{background:#fafbfc;border:1px solid var(--line2);border-radius:7px;padding:10px 12px;
  font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:11.5px;color:var(--ink2);
  max-height:210px;overflow:auto;white-space:pre-wrap;word-break:break-all;line-height:1.7}
footer{margin-top:56px;padding-top:20px;border-top:1px solid var(--line);color:var(--ink3);font-size:12.5px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:14px}
.mini{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);padding:14px 16px}
.mini .t{font-weight:650;font-size:13.5px;margin-bottom:3px}
.mini .s{font-size:12.5px;color:var(--ink3)}
.pf-card{background:var(--panel);border:1px solid var(--line);border-radius:var(--radius);
  padding:16px 18px;margin-bottom:14px}
.pf-head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;
  flex-wrap:wrap;margin-bottom:10px}
.pf-head .nm{font-size:15px;font-weight:650}
.pf-head .sc{font-size:12.5px;color:var(--ink3)}
.pf-line{font-size:13px;color:var(--ink2);line-height:1.75;margin:5px 0}
.pf-line b{color:var(--ink);font-weight:600}
.pf-two{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:12px;margin-top:10px}
.pf-box{border-radius:7px;padding:9px 11px;font-size:12.5px;line-height:1.65}
.pf-box.pro{background:var(--green-bg);color:#0f5f57}
.pf-box.con{background:var(--red-bg);color:#8c3125}
.pf-box ul{margin:4px 0 0;padding-left:18px}
.pf-one{background:var(--blue-bg);border-left:3px solid var(--blue);padding:8px 12px;
  border-radius:5px;font-size:13px;color:#1e3a8a;margin-top:10px;line-height:1.6}
__LIVE_CSS__
</style>
</head>
<body>
<div class="wrap">

<div class="blog-bar">
  <span><a href="../">&larr; 返回 SayangChun 个人博客</a></span>
  <span>固定子站地址：<code>/sp500-cn-comparision/</code> · 官方数据定时更新</span>
</div>

<div class="hero">
  <p class="sub">__HERO_SUB__</p>
  <h1>中国境内跟踪标普 500 的标的：最新官方数据、溢价走势与穿透对比</h1>
  <p class="lede">默认首屏为<b>最新官方净值、实时行情、基金限购与溢价率历史走势</b>（自动定时更新）；
  下方历史页签保留中报穿透、三季报区间与深度剖析（均已标注各自固定基准日）。</p>
  <div class="tagrow">
    <span class="tag">最新模块：4 只场内 ETF + 1 只 LOF + 16 只场外人民币份额</span>
    <span class="tag g">溢价率历史序列官方复算</span>
    <span class="tag a">中报穿透 10 只 A 类主份额</span>
    <span class="tag v">数据源：基金公司公告 PDF / 官方净值披露 / 交易所行情</span>
  </div>
  <p class="sub" style="margin-top:12px">收录口径：仅<b>市值加权的纯标普 500 指数</b>产品。
  标普 500 等权重、标普 100 等权重、标普行业/主题指数（红利低波、油气、消费、生物科技等）均不收录。</p>
</div>

<h2><span class="num">01</span>关键发现</h2>
<div class="cards">
  <div class="card">
    <div class="k">期末参与率（穿透后）区间</div>
    <div class="v">__PEN_MIN__% – __PEN_MAX__%</div>
    <div class="d">场外产品没有一只真正做到 100%。最高的 <b>__PEN_TOP__</b> 为 __PEN_TOPV__%，
    最低的 <b>__PEN_BOT__</b> 只有 __PEN_BOTV__%。</div>
  </div>
  <div class="card">
    <div class="k">半年基准收益率最大口径差</div>
    <div class="v">__BENCH_SPREAD__ pp</div>
    <div class="d">同样是标普 500，博时 ETF 写 <b>6.60%</b>（NTR），国泰/南方 ETF 写 <b>6.16%</b>，
    纯指数口径本身就差 0.44pp；含 95/5 现金的场外产品最低只有 5.86%。跨基金的"超额收益"不能直接横比。</div>
  </div>
  <div class="card">
    <div class="k">费率误区实例</div>
    <div class="v">0.60% → __FEE_GAP__%</div>
    <div class="d">博时联接 A 页面上写管理费 0.60%，但按目标 ETF 权重加权后，
    综合管托为 <b>__FEE_COMP__%</b>。</div>
  </div>
  <div class="card">
    <div class="k">场内溢价调整后的参与率</div>
    <div class="v">96.4% – 98.4%</div>
    <div class="d">四只 ETF 期末均处溢价状态。按场内价买入，真正买到指数敞口的钱
    只有 96%–98%。</div>
  </div>
</div>

<h2><span class="num">02</span>方法论：从纳指 100 映射到标普 500</h2>
<p>本项目的分析框架来自 B 站 <a href="https://www.bilibili.com/video/BV1rdet6MEXA" target="_blank">@林怀瑾LHJ《同样跟踪纳斯达克 100，为什么国泰场外在前列？》</a>
（BV1rdet6MEXA，2026-09-19）。他把"为什么国泰纳指 100 长期稳居场外前列"拆成了三件事，本项目把同一套方法套到标普 500 上：</p>
<div class="tablebox"><table>
<thead><tr><th style="text-align:left">纳指 100 版（视频）</th><th style="text-align:left">标普 500 版（本项目）</th></tr></thead>
<tbody>
<tr><td style="text-align:left"><b>参与率</b>＝股票占比＋股指期货名义敞口。国泰：股票 80.96% ＋ 期货 19.10% ≈ 100%</td>
    <td style="text-align:left">同口径。国泰标普500ETF：权益 90.31% ＋ 期货 9.45% ＝ <b>99.76%</b>；场外最好的华夏联接穿透后 <b>95.07%</b></td></tr>
<tr><td style="text-align:left">期货公允价值被暂收款抵销为 0，<b>名义敞口要看「合约市值」</b></td>
    <td style="text-align:left">同。四只 ETF 合计持有 ES/HWAU 等标普 500 期货合约市值 __FUT_TOTAL__ 亿元</td></tr>
<tr><td style="text-align:left">南方：期末参与率 97.84%，但按收益反推半年平均只有约 93.5%——规模半年从 86.6 亿冲到 141.8 亿，建仓节奏拉低了平均仓位</td>
    <td style="text-align:left">加了「反推平均参与率＝半年净值增长率 ÷ 基准隐含指数收益」一列，用来识别同样的建仓摊薄</td></tr>
<tr><td style="text-align:left">费率误区：联接基金页面写 0.65% 不代表只收 0.65%，华泰柏瑞按 ETF 权重加权后实际约 0.97%</td>
    <td style="text-align:left">同。博时联接 A 页面 0.60%，加权综合 <b>__FEE_COMP__%</b>；天弘 QDII-FOF 持的是别人家 ETF，<b>无法豁免</b>，双重收费</td></tr>
<tr><td style="text-align:left">结论：长期业绩不来自花哨操作，而来自"有没有真的拿到指数那部分钱"</td>
    <td style="text-align:left">同，且标普 500 还多一层：<b>QDII 额度紧张导致场内 ETF 常年溢价</b>，买场内/买联接都要额外付这笔钱</td></tr>
</tbody></table></div>

  <div class="tabs">
  <button class="tab on" data-t="p10">最新官方数据与溢价走势</button>
  <button class="tab" data-t="p0">历史快照（11-19，含勘误）</button>
  <button class="tab" data-t="p8">三季报更新（9-30）</button>
  <button class="tab" data-t="p9">逐只深度剖析（11-16）</button>
  <button class="tab" data-t="p7">量化打分（历史口径）</button>
  <button class="tab" data-t="p1">参与率与费率（中报）</button>
  <button class="tab" data-t="p2">收益与跟踪缺口（中报）</button>
  <button class="tab" data-t="p3">基准口径对照</button>
  <button class="tab" data-t="p4">规模变化（中报）</button>
  <button class="tab" data-t="p5">中报溢价表（口径说明）</button>
  <button class="tab" data-t="p6">原始数据与出处</button>
</div>

<div class="panel on" id="p10">
__LIVE_PANEL__
</div>

<div class="panel" id="p0">
__P0_CORRECTION__
  <p>收益与溢价滚动至最新交易日 <b>2026-11-19</b>；参与率 / 费率 / 规模仍取 2026 中报与三季报
  （季报不披露期货合约市值与费率附注，无法重算）。对比基准为上一期 <b>2026-09-30</b> 三季报快照。</p>

  <div class="note blue">
    <b>一句话结论：排名几乎没变，但买入性价比明显变差。</b>前四名仍是四只场内 ETF，顺序不变；
    第 6、7 位与第 9、10 位再次互换，都是组内分差很小的对调。真正的变化在两处：
    <b>近一月市场回调约 7%</b>，所有产品半年收益由正转负；<b>场内溢价不降反升</b>，
    四只 ETF 从季末 7.7%–10.2% 冲到 <b>11.26%–12.81%</b>，为历史高位区间——
    现在买场内 ETF，买入瞬间就先损失约 11%–13% 的敞口。
  </div>

  <h3>1. 排名变化：前四不动，两组对调</h3>
  <div class="tablebox"><table id="tl1">
  <thead><tr><th>产品</th><th>上次（9-30）</th><th>本次（11-19）</th><th>名次</th>
  <th>上次得分</th><th>本次得分</th><th>Δ分</th></tr></thead>
  <tbody>__ROWS_L1__</tbody></table></div>
  <div class="note gray">
    分数变化看着大（部分产品 ±10 分以上），主因是<b>收益口径不同</b>：上次用三季报官方区间收益
    （截至 9-30，半年还是 +14%），本次用日净值滚动窗口（截至 11-19，半年 −5%）。
    <b>跨口径的绝对分数不可直接比较，看排名更稳妥。</b>参与率、费率、规模的口径两期一致。
  </div>

  <h3>2. 收益：近一月全线回调约 7%</h3>
  <div class="tablebox"><table id="tl2">
  <thead><tr><th>产品</th><th>近一月</th><th>半年<br><span class="dim" style="font-weight:400">9-30 → 11-19</span></th>
  <th>一年</th><th>三年</th></tr></thead>
  <tbody>__ROWS_L2__</tbody></table></div>
  <div class="note gray">
    半年 / 一年 / 三年列为两期各自口径下的净值增长率，跨期比较仅供参考；近一月为本次快照新增的滚动窗口。
    市场短期涨跌不改变长期结构判断，三年维度各组相对次序基本稳定。
  </div>

  <h3>3. 溢价：续创高位，买入摩擦加大</h3>
  <div class="tablebox"><table id="tl3">
  <thead><tr><th>ETF</th><th>6/30</th><th>9/30</th><th>10/22</th><th>11/19</th>
  <th>一年前</th><th>有效参与率<br>(11/19)</th><th>申购状态</th></tr></thead>
  <tbody>__ROWS_L3__</tbody></table></div>
  <div class="note">
    <b>四只 ETF 溢价均高于一年前 6.8–8.6 个百分点</b>，说明这不是季末偶然，而是 QDII 额度紧张下的持续现象。
    按 11-19 场内价买入，真正买到标普 500 敞口的资金只有 <b>88.45%–89.81%</b>。
    实操上：能申赎场外联接的，优先场外；必须买场内的，先看当日实时溢价，避免在溢价高点上车。
  </div>

  <div class="note gray">
    <b>口径与出处：</b>净值与溢价来自天天基金历史净值接口与腾讯行情日 K（截至 2026-11-19）；
    参与率 / 费率取 2026 中报，规模 / 持仓取 2026 三季报；申购状态取各基金 11-19 净值公告。
  </div>
</div>

<div class="panel" id="p8">
  <p>数据基准日 <b>2026-09-30</b>，来源为各基金 <b>2026 年第 3 季度报告</b>（10-27 披露）。
  参与率 / 费率仍沿用 2026 中报口径——<b>季报不披露期货合约市值，也不披露费率附注</b>。</p>

  <div class="note blue">
    <b>一句话结论：排名几乎没变。</b>前四名还是四只场内 ETF，只有第 6、7 位互换
    （博时联接 ↑1、国泰联接 ↓1）。真正变化的是三件事：<b>季末溢价冲高</b>（博时 ETF 一度到 10.21%）、
    <b>国泰联接规模继续缩水</b>（1.92 亿 → 1.85 亿）、<b>单季收益场外反超场内</b>
    （天弘 FOF 1.09% vs 场内 0.87%–0.93%）。
  </div>

  <h3>1. 排名变化：只有 6/7 位互换</h3>
  <div class="tablebox"><table id="t9">
  <thead><tr><th>产品</th><th>上次（10-22）</th><th>本次（9-30）</th><th>名次</th>
  <th>上次得分</th><th>本次得分</th><th>Δ分</th></tr></thead>
  <tbody>__ROWS_Q1__</tbody></table></div>

  <h3>2. 规模变化（6/30 → 9/30）</h3>
  <div class="tablebox"><table id="t10">
  <thead><tr><th>产品</th><th>2026-06-30</th><th>2026-09-30</th><th>变化</th>
  <th style="text-align:left">幅度</th></tr></thead>
  <tbody>__ROWS_Q2__</tbody></table></div>

  <h3>3. 持仓占比变化与参与率口径</h3>
  <div class="note">
    <b>季报的口径缺口：</b>中报的「期末基金持有的期货合约情况」表里有<b>合约市值</b>（名义敞口），
    但季报的衍生品投资表<b>只有公允价值</b>（当日无负债结算下恒为 0），
    <b>合约市值完全不披露</b>。所以季报只能看到权益 / 基金投资占比，
    <b>无法按中报口径重算参与率</b>——下表第 7 列仍是中报数字。
  </div>
  <div class="tablebox"><table id="t11">
  <thead><tr><th>产品</th><th>权益<br>6/30</th><th>权益<br>9/30</th><th>基金投资<br>6/30</th>
  <th>基金投资<br>9/30</th><th>期货<br>6/30</th><th>季报是否<br>持有期货</th>
  <th>中报穿透后<br>参与率</th></tr></thead>
  <tbody>__ROWS_Q3__</tbody></table></div>

  <h3>4. 溢价：季末冲高后回落</h3>
  <p>四只 QDII ETF 的溢价在 9-30 季末集体冲高（7.7%–10.2%），到 10-22 已回落约 1–2 个百分点。
  <b>季度末是溢价的高发时点</b>，这段时间买入场内 ETF 最吃亏。</p>
  <div class="tablebox"><table id="t12">
  <thead><tr><th>ETF</th><th>6/30</th><th>9/30</th><th>10/22</th>
  <th>有效参与率<br>(9/30)</th><th>申购状态</th></tr></thead>
  <tbody>__ROWS_Q4__</tbody></table></div>

  <h3>5. 单季收益（2026 Q3）</h3>
  <p>三季度标普 500 只涨约 1%，四只场内 ETF 单季 0.87%–0.93%，而场外 0.83%–1.09%——
  <b>这一个季度场外反超了场内</b>，说明短期排名波动很大，不宜据此调仓。</p>
  <div class="tablebox"><table id="t13">
  <thead><tr><th>产品</th><th>Q3 净值增长率</th><th>Q3 基准</th><th>①−③</th></tr></thead>
  <tbody>__ROWS_Q5__</tbody></table></div>

  <h3>6. 窗口稳健性（用三季报数据重算）</h3>
  <div class="tablebox"><table id="t14">
  <thead><tr><th>产品</th><th>基准<br><span class="dim" style="font-weight:400">3y50+1y30+6m20</span></th>
  <th>只看三年</th><th>只看一年</th><th>只看半年</th><th>名次跨度</th>
  <th style="text-align:left">结论</th></tr></thead>
  <tbody>__ROWS_Q6__</tbody></table></div>
  <div class="note">
    <b>博时 ETF 最稳</b>（四种窗口都在 1–2 名）。<b>摩根 A 跨度最大（1–6）</b>——
    它近一年 8.95% 全场最高，但近三年 60.21% 只排第 6，属于"最近一年才起来"的类型。
    国泰联接同样跨度 5（5–10 名）。
  </div>

  <div class="note gray">
    <b>方法说明：</b>期末净资产按份额类别求和（A/C/E 分开披露）；收益取季报 3.2.1 的官方区间
    （过去三个月/六个月/一年/三年），口径与报告一致；溢价 = 2026-09-30 收盘价 ÷ 单位净值；
    费率沿用中报（季报无费率附注）。10 只产品的 9-30 单位净值已与季报「期末基金份额净值」核对一致。
  </div>
</div>

<div class="panel" id="p9">
__PROFILE_PANEL__
</div>

<div class="panel" id="p7">
  <p>五个维度加权打分，满分 100。<b>限购额度未计入评分</b>——按需求只看基金本身的质量；
  申购状态只在最后一列做标注，供实操参考。</p>

  <div class="tablebox"><table id="t7">
  <thead><tr>
    <th>#</th><th>产品</th><th>类型</th><th>总分</th>
    <th>长期收益兑现<br><span class="dim" style="font-weight:400">/40</span></th>
    <th>真实敞口<br><span class="dim" style="font-weight:400">/20</span></th>
    <th>持有成本<br><span class="dim" style="font-weight:400">/20</span></th>
    <th>规模与稳定<br><span class="dim" style="font-weight:400">/12</span></th>
    <th>买入摩擦<br><span class="dim" style="font-weight:400">/8</span></th>
    <th>三年</th><th>一年</th><th>半年</th>
    <th>综合费率</th><th>穿透后参与率</th>
    <th>排名区间<br><span class="dim" style="font-weight:400">稳健性</span></th>
    <th>申购状态<br><span class="dim" style="font-weight:400">仅标注</span></th>
  </tr></thead><tbody>__ROWS_P7__</tbody></table></div>
  __SUB_CAPTION__

  <div class="note blue">
    <b>分数怎么读：</b>分数是<b>组内相对分</b>，不是绝对质量。某个维度上组内最好的得满分、最差的得 0 分，
    再按权重加权。所以 0 分只代表"在这 10 只里最差"，不代表"很差"。
  </div>

  <h3>评分维度与权重</h3>
  <div class="tablebox"><table>
  <thead><tr><th style="text-align:left">维度</th><th>权重</th><th style="text-align:left">指标</th><th style="text-align:left">归一化方式</th></tr></thead>
  <tbody>
    <tr><td style="text-align:left"><b>长期收益兑现</b></td><td>40</td>
        <td style="text-align:left">净值增长率：<b>三年 50% + 一年 30% + 半年 20%</b>，各自年化后加权</td>
        <td style="text-align:left">组内 min-max</td></tr>
    <tr><td style="text-align:left"><b>真实敞口</b></td><td>20</td>
        <td style="text-align:left">穿透后参与率（联接层 × 目标 ETF 参与率 + 本层期货名义敞口）</td>
        <td style="text-align:left">组内 min-max</td></tr>
    <tr><td style="text-align:left"><b>持有成本</b></td><td>20</td>
        <td style="text-align:left">加权综合费率（目标 ETF 费率 + 本层费率 × 非 ETF 权重）</td>
        <td style="text-align:left">组内 min-max（反向）</td></tr>
    <tr><td style="text-align:left"><b>规模与稳定</b></td><td>12</td>
        <td style="text-align:left">规模 7 分（≥20 亿 7 分 / 5–20 亿 5.5 分 / 1–5 亿 4 分 / &lt;1 亿 2 分，档内线性）
        ＋ 稳定 5 分（半年规模变化 ±100% 扣光）</td>
        <td style="text-align:left">分档绝对分</td></tr>
    <tr><td style="text-align:left"><b>买入摩擦</b></td><td>8</td>
        <td style="text-align:left">场内：1 ÷ (1 + 期末溢价率)；场外无溢价 = 满分</td>
        <td style="text-align:left">绝对刻度</td></tr>
  </tbody></table></div>

  <div class="note gray">
    <b>为什么收益维度只用净值增长率、不用"超额收益"？</b>
    因为这些产品<b>跟踪同一个指数、处在同一区间、同一币种</b>，净值增长率本身就完全可比；
    而各家的"业绩比较基准"口径并不统一（半年基准收益从 __BENCH_MIN__% 到 __BENCH_MAX__%），
    用 ①−③ 反而会把口径差异算成基金能力，不公平。
  </div>

  <h3>稳健性检验：换一套权重，排名会不会变？</h3>
  <p>用三组替代权重重算，给出每只产品在不同权重下的排名区间。<b>区间越窄，说明结论越不依赖权重的主观设定。</b></p>
  <div class="tablebox"><table id="t8">
  <thead><tr><th>产品</th><th>基准权重排名</th><th>收益优先</th><th>成本优先</th><th>结构优先</th><th>排名区间</th><th style="text-align:left">结论</th></tr></thead>
  <tbody>__ROWS_P8__</tbody></table></div>
  <div class="legend">
    <span>收益优先 = 收益 55 / 敞口 15 / 成本 15 / 规模 10 / 摩擦 5</span>
    <span>成本优先 = 收益 25 / 敞口 15 / 成本 40 / 规模 12 / 摩擦 8</span>
    <span>结构优先 = 收益 30 / 敞口 35 / 成本 20 / 规模 10 / 摩擦 5</span>
  </div>

  <h3>使用这几张表之前，请先看这四条</h3>
  <div class="grid2">
    <div class="mini">
      <div class="t">① 只对"长期持有"有意义</div>
      <div class="s">评分用的是 A 类份额（长期持有费率更优）。若持有期在 1–2 年内，
      C 类（免申购费、按日计提销售服务费）通常更划算，排名需要重算。</div>
    </div>
    <div class="mini">
      <div class="t">② 场内 ETF 与场外联接不是同一类工具</div>
      <div class="s">场内需要证券账户、按实时价成交、可 T+0；场外用基金账户、按净值确认、有申赎费。
      分数高不等于适合你——取决于你用什么账户、怎么交易。</div>
    </div>
    <div class="mini">
      <div class="t">③ 半年数据噪声很大</div>
      <div class="s">国泰联接 A 半年 6.90% 高于它自己持有的国泰 ETF（6.27%），这在数学上不该发生，
      说明短期净值受估值口径影响，<b>不要用半年排名做决定</b>。所以三年占 50% 权重。</div>
    </div>
    <div class="mini">
      <div class="t">④ 溢价是动态的</div>
      <div class="s">买入摩擦维度用的是 2026-09-30 的溢价快照。场内 QDII ETF 的溢价随额度和行情波动，
      实际下单前应看当日实时溢价率。9-30 季末四只 ETF 溢价冲高到 7.7%–10.2%，10-22 已回落到 6.8%–8.2%。</div>
    </div>
  </div>
</div>

<div class="panel" id="p1">
  <p><b>参与率</b>衡量的是"基金净资产里有多少真的暴露在指数上"。名义参与率只算本层持仓；
  <b>穿透后参与率</b>再乘一层目标 ETF 自己的参与率——因为 ETF 自己也不是满仓。</p>
  <div class="tablebox"><table id="t1">
  <thead><tr>
    <th>产品</th><th>类型</th><th>权益</th><th>目标基金</th><th>期货(名义)</th>
    <th>直接参与率</th><th>穿透后参与率</th><th>vs 基准权重</th>
    <th>本层管托</th><th>加权综合费率</th>
  </tr></thead><tbody>__ROWS_P1__</tbody></table></div>
  <div class="legend">
    <span><i class="dot" style="background:var(--blue)"></i>场内 ETF</span>
    <span><i class="dot" style="background:var(--green)"></i>场外 ETF 联接</span>
    <span><i class="dot" style="background:#d99a2b"></i>场外 QDII-FOF / LOF</span>
    <span><i class="dot" style="background:var(--violet)"></i>场外直投</span>
  </div>
  <div class="note blue">
    <b>怎么读这张表：</b>「穿透后参与率」低于 100% 的部分，就是没有拿到指数收益的钱。
    场外产品普遍在 94%–95%，意味着在上涨行情里天然少赚 5 个点左右的指数涨幅；
    而这 5 个点里，一部分是合同允许的 5% 现金仓位（基准权重 95%），
    另一部分（如国泰联接 94.57% vs 基准 95%）则是实实在在的跑输。
  </div>
</div>

<div class="panel" id="p2">
  <p>把「穿透后参与率 × 基准隐含指数收益」当作<b>理论收益</b>，与实际净值增长率相减，得到<b>跟踪缺口</b>。
  缺口理论上应该接近该产品的年化综合费率的一半。</p>
  <div class="note">
    <b>重要口径警示：</b>各基金业绩比较基准的口径并不统一（含息/价格、估值汇率/人民币汇率、95% 或 100% 指数），
    半年基准收益从 __BENCH_MIN__% 到 __BENCH_MAX__% 不等，跨度 __BENCH_SPREAD__ 个百分点。
    因此下表的「理论收益」「缺口」用了两个统一口径分别计算（__R_HIGH__% 与 __R_LOW__%），
    请当作区间看，不要当点估计。
  </div>
  <div class="tablebox"><table id="t2">
  <thead><tr>
    <th>产品</th><th>净值增长率(A)</th><th>自己基准</th><th>①−③</th>
    <th>基准隐含指数</th><th>理论收益<br><span class="dim" style="font-weight:400">@__R_HIGH__%</span></th>
    <th>缺口 pp</th><th>理论收益<br><span class="dim" style="font-weight:400">@__R_LOW__%</span></th>
    <th>缺口 pp</th><th>反推平均参与率</th><th>期末−反推</th>
  </tr></thead><tbody>__ROWS_P2__</tbody></table></div>
  <div class="note gray">
    <b>「反推平均参与率」＝ 半年净值增长率 ÷ 基准隐含指数收益</b>，它包含全部成本，
    所以正常情况应该低于期末参与率，差值就是期内平均仓位偏低 + 各种隐性成本。
    这个指标在视频里被用来抓"规模快速膨胀摊薄仓位"的问题。
  </div>
</div>

<div class="panel" id="p3">
  <p>所有产品都声称跟踪标普 500，但业绩比较基准的写法差别很大。中报原文摘录如下（这是本项目所有收益口径的来源）：</p>
  <div class="tablebox"><table id="t3">
  <thead><tr><th>产品</th><th style="text-align:left">中报原文基准定义</th><th>指数权重</th><th>半年基准收益</th><th>反推指数收益</th></tr></thead>
  <tbody>__ROWS_P3__</tbody></table></div>
  <div class="note">
    <b>三点差异：</b>
    <ol>
      <li><b>含息与否：</b>博时 ETF 明确写 <code>NTR（Net Total Return，净总收益）</code>，
      其余多数只写"标普 500 指数收益率"。含息与价格指数半年能差 0.3–0.5 个百分点。</li>
      <li><b>汇率口径：</b>"经估值汇率调整"与"经人民币汇率调整"并存，估值时点不同会产生差异。</li>
      <li><b>指数权重：</b>场内 ETF 用 100% 指数，场外联接 / QDII-FOF 普遍用 95% 指数 + 5% 活期存款。</li>
    </ol>
  </div>
</div>

<div class="panel" id="p4">
  <p>规模变化是理解"参与率为什么不是 100%"的关键：半年内规模快速膨胀的产品，
  期内平均仓位会被建仓节奏拉低。</p>
  <div class="tablebox"><table id="t4">
  <thead><tr><th>产品</th><th>期初净资产</th><th>期末净资产</th><th>半年变化</th><th style="text-align:left">变化幅度</th></tr></thead>
  <tbody>__ROWS_P4__</tbody></table></div>
</div>

<div class="panel" id="p5">
  <p>场内 ETF 的<b>收盘价</b>与<b>份额净值</b>不是一回事。QDII 额度紧张时，场内价格会长期高于净值。
  <b>重要更正（2026-12-25 复核）</b>：早先此处写「联接基金按目标 ETF 收盘价估值，溢价进出联接净值」，该猜测已被日净值回归证伪——
  联接净值与目标 ETF <b>单位净值</b>日收益相关性约 <b>1.000</b>，与场内收盘价相关性仅 0.05–0.13，联接按目标 ETF 净值传导，不直接吃也不承担场内溢价。</p>
  <div class="tablebox"><table id="t5">
  <thead><tr><th>ETF</th><th>期初收盘价</th><th>期初净值</th><th>期初溢价</th>
  <th>期末收盘价</th><th>期末净值</th><th>期末溢价</th><th>半年价格涨幅</th><th>半年净值涨幅</th>
  <th>溢价调整后参与率</th></tr></thead>
  <tbody>__ROWS_P5__</tbody></table></div>
  <div class="note">
    <b>口径提醒（已按 FSRQ 日期对齐规则重写）：</b>本表期初/期末溢价为「同日收盘价 ÷ 同日 FSRQ 单位净值」的历史中报截面口径。
    由于 <code>FSRQ=T</code> 净值对应<b>美东 T 日收盘</b>（北京 T+1 日凌晨才产生），它并不是 A股 T 日收盘时已经存在的净值；
    用「A股 T 日收盘价 ÷ 严格早于 T 的最近 FSRQ 净值」才能对齐昨夜美股收盘。最新对齐序列与实时修正溢价请见首个页签「最新官方数据与溢价走势」。
  </div>
</div>

<div class="panel" id="p6">
  <p>每一项指标的原始出处。PDF 全文可通过 <code>python scripts/fetch_reports.py</code> 重新下载。</p>
  __RAW_BLOCKS__
</div>

<h2><span class="num">03</span>未能解释的部分</h2>
<p>按视频作者的提醒，指数基金的残余差异往往来自中报看不到的东西。以下四项本项目无法从公开中报中确证，如实列出：</p>
<div class="grid2">
  <div class="mini">
    <div class="t">① 联接基金阶段性跑赢自家目标 ETF（已排除「收盘价估值」假说）</div>
    <div class="s">国泰联接 A 半年 <b>6.90%</b>，其目标 ETF 同期 <b>6.27%</b>；华夏联接 A <b>6.81%</b> vs 华夏 ETF <b>6.51%</b>。
    经 2026-12-20 日净值回归核查：联接净值与目标 ETF <b>净值</b>相关性约 1.000（与场内价仅 0.05–0.13），
    说明联接按目标 ETF <b>净值</b>估值，并未把场内价格溢价计入净值。阶段性偏离更可能来自目标 ETF 投资比例（≥90% 而非 100%）、
    本层现金与期货头寸差异、申赎现金流冲击及净值披露/估值时点微差。</div>
  </div>
  <div class="mini">
    <div class="t">② 基准口径差 0.44pp</div>
    <div class="s">博时 ETF 基准半年 6.60%，国泰/南方 ETF 只有 6.16%。
    可能与 NTR / 价格指数、估值汇率 / 人民币汇率、以及指数收益的起止时点有关，
    但中报只给结论不给计算明细，无法拆分。</div>
  </div>
  <div class="mini">
    <div class="t">③ 缺口与综合费率对不上</div>
    <div class="s">博时联接 A 半年缺口约 0.15pp（年化 0.30%），但其加权综合费率为 0.86%／年。
    差额可能来自期内日均仓位高于期末、现金利息收入、期货展期收益，以及口径问题。</div>
  </div>
  <div class="mini">
    <div class="t">④ 参与率只有期末一个时点</div>
    <div class="s">中报只披露 6 月 30 日的持仓。规模半年翻倍的产品，期内平均参与率可能显著低于期末值，
    用期末值做理论收益会低估缺口。「反推平均参与率」是间接替代，但同样混入了费率与口径误差。</div>
  </div>
</div>

<h2><span class="num">04</span>复现</h2>
<div class="tablebox"><table>
<thead><tr><th style="text-align:left">步骤</th><th style="text-align:left">命令</th><th style="text-align:left">产出</th></tr></thead>
<tbody>
<tr><td style="text-align:left">1. 下载定期报告</td><td style="text-align:left"><code>python scripts/fetch_reports.py</code></td><td style="text-align:left"><code>data/reports_index.json</code>、<code>data/pdf/*.pdf</code></td></tr>
<tr><td style="text-align:left">2. 解析中报</td><td style="text-align:left"><code>python scripts/parse_reports.py</code></td><td style="text-align:left"><code>data/raw_reports.json</code></td></tr>
<tr><td style="text-align:left">3. 抓行情与净值</td><td style="text-align:left"><code>python scripts/fetch_quotes.py</code></td><td style="text-align:left"><code>data/quotes_cache.json</code>、<code>data/nav_per_share.json</code></td></tr>
<tr><td style="text-align:left">4. 穿透计算</td><td style="text-align:left"><code>python scripts/analyze.py</code></td><td style="text-align:left"><code>data/analysis.json</code></td></tr>
<tr><td style="text-align:left">5. 生成报告</td><td style="text-align:left"><code>python scripts/build_site.py</code></td><td style="text-align:left"><code>index.html</code></td></tr>
</tbody></table></div>
<div class="note gray">
  依赖：<code>pypdf</code>。数据源全部为公开接口：天天基金
  <code>api.fund.eastmoney.com</code> / <code>pdf.dfcfw.com</code>、腾讯行情 <code>web.ifzq.gtimg.cn</code>。
  净值增长率与场内价格已用独立接口交叉验证一致。
</div>

<footer>
  <p><b>最新模块数据来源</b>：基金公司公告 PDF 原文（限购/定投/停复牌/年度节假日安排）、天天基金官方净值披露接口（FSRQ 净值）、
  F10 基本概况（费率/份额规模/成立日）、腾讯行情（场内实时价、日 K 与 USD/CNY）、东方财富与腾讯交叉核对的标普500指数日线。
  参考站 ibyteai 仅作序列抽样比对。页面地址：https://sayangchun.github.io/sp500-cn-comparision/</p>
  <p><b>历史页签数据来源</b>：结构指标与区间收益取自各基金 2026 年第 3 季度报告（截至 2026-09-30）；
  费率与中报穿透沿用 2026 年中期报告（季报不披露费率附注与期货合约市值）；历史快照页（11-19）仅作存档，已附口径勘误。
  方法论参考：B 站 @林怀瑾LHJ《同样跟踪纳斯达克 100，为什么国泰场外在前列？》（BV1rdet6MEXA）。</p>
  <p>最新模块数据生成时间：__GEN__ ｜ 历史中报/季报基准日：2026-06-30 / 2026-09-30</p>
  <p style="margin-top:10px"><b>免责声明</b>：以上内容基于公开数据和量化分析，仅供参考，不构成投资建议。市场有风险，投资需谨慎。
  任何投资决策应结合个人风险承受能力、资金状况和投资目标独立判断，必要时咨询持牌专业机构。过往表现不预示未来收益。</p>
</footer>

</div>
<script>
function activateTab(id, updateHash){
  var target=document.getElementById(id);
  if(!target || !target.classList.contains('panel')) return;
  document.querySelectorAll('.tab').forEach(function(x){x.classList.remove('on')});
  document.querySelectorAll('.panel').forEach(function(x){x.classList.remove('on')});
  var btn=document.querySelector('.tab[data-t="'+id+'"]');
  if(btn) btn.classList.add('on');
  target.classList.add('on');
  if(updateHash && window.history && history.replaceState){
    history.replaceState(null,'','#'+id);
  }
}
document.querySelectorAll('.tab').forEach(function(b){
  b.addEventListener('click',function(){activateTab(b.dataset.t,true);});
});
if(window.location.hash){
  var hid=window.location.hash.slice(1);
  if(document.getElementById(hid) && document.getElementById(hid).classList.contains('panel')) activateTab(hid,false);
}
// 表头点击排序
document.querySelectorAll('table').forEach(function(tb){
  var ths=tb.querySelectorAll('thead th');
  ths.forEach(function(th,idx){
    th.addEventListener('click',function(){
      var body=tb.tBodies[0];
      var rows=Array.prototype.slice.call(body.rows);
      var dir=th.dataset.dir==='asc'?-1:1;
      th.dataset.dir=dir===1?'asc':'desc';
      var num=function(tr){
        var c=tr.cells[idx]; if(!c) return 0;
        var v=c.getAttribute('data-v');
        if(v!==null&&v!==undefined&&v!=='') return parseFloat(v);
        var m=c.textContent.replace(/[,%＋+]/g,'').match(/-?\d+(\.\d+)?/);
        return m?parseFloat(m[0]):0;
      };
      rows.sort(function(a,b){return (num(a)-num(b))*dir});
      rows.forEach(function(r){body.appendChild(r)});
    });
  });
});
</script>
__LIVE_SCRIPT__
</body>
</html>
"""


def pct(x, nd=2, sign=False):
    if x is None:
        return "—"
    s = ("{:." + str(nd) + "f}").format(x)
    return ("+" + s if sign and x > 0 else s) + "%"


def yi(x):
    return "—" if x is None else "{:.2f}".format(x / 1e8)


def chip(kind):
    m = {"场内ETF": ("etf", "场内ETF"), "场外ETF联接": ("link", "联接"),
         "场外QDII-FOF": ("fof", "QDII-FOF"), "场外QDII-LOF": ("fof", "QDII-LOF"),
         "场外QDII直投": ("direct", "QDII直投")}
    c, t = m.get(kind, ("ew", kind))
    return '<span class="chip %s">%s</span>' % (c, t)


def bar(v, lo, hi, cls=""):
    p = 0 if hi == lo else max(0, min(100, (v - lo) / (hi - lo) * 100))
    return ('<div class="bar %s"><i style="width:%.1f%%"></i></div>' % (cls, p))


def build_profile_panel():
    """渲染 data/fund_profiles.json 成「逐只深度剖析」页签。"""
    pf = json.load(open(os.path.join(ROOT, "data", "fund_profiles.json"), encoding="utf-8"))
    funds = pf["funds"]
    h = []
    h.append('<div class="note blue"><b>前面的页签回答「哪只分数高」，这一页回答「分数是怎么来的」。</b>'
             '每只基金从经理、操作、追踪纯度、成本让利、规模流动性、溢价、对持有人态度 8 个维度穿透。'
             '事实来自 2025 年报与 2026 三季报，判断单独标注。数据基准日 2026-09-30，深度剖析更新于 2026-11-16。</div>')

    h.append('<h3>五个被表面数字掩盖的发现</h3>')
    h.append('<div class="note gray"><b>1. 参与率最低的摩根 A，跟踪精度其实排第二。</b>'
             '摩根参与率 94.03% 垫底，但相对自己基准年度偏离仅 -0.13pp；博时 ETF 参与率 99.77% 却偏离 -0.93pp'
             '（因其基准是含息 NTR，口径最严）。参与率衡量「钱进场没有」，偏离衡量「跟得准不准」，是两件事。</div>')
    h.append('<div class="note gray"><b>2. 长期差距来自结构，不是操作。</b>'
             '天弘 FOF 参与率 95.19% 场外最高，但持别人家 ETF 无法豁免费用，双重收费致三年收益垫底；'
             '易方达 LOF 实测跟踪误差 0.14% 全场最扎实，却因 1.00% 最高费率被拖累。</div>')
    h.append('<div class="note gray"><b>3. 经理稳定性不等于业绩，但决定「谁在盯」。</b>'
             '博时万琼 11 年、天弘胡超 7 年零变更；南方 2025 年原经理离任、增聘两位（含三个月共管期）、'
             '易方达 2025 年老将换新人。'
             '国泰艾小军同时管 17+ 只、国泰联接苗梦羽管 15+ 只，是精细化管理现实约束。</div>')
    h.append('<div class="note gray"><b>4. 主动降费的只有两家。</b>'
             '博时（ETF + 联接）2025-01-27、天弘 FOF 2025-02-13 均把托管费从 0.25% 降到 0.20%；'
             '其余八只无降费记录。这是真金白银的让利。</div>')
    h.append('<div class="note"><b>5. 溢价是基金控制不了、但你必须付的成本。</b>'
             '9-30 四只 ETF 溢价 7.72%–10.21%，博时最高；国泰已暂停申购，溢价无法通过套利抹平。'
             '基金再好，按 10% 溢价买入也等于先亏近一成。</div>')

    h.append('<h3>逐只拆解（按综合排名）</h3>')
    for i, f in enumerate(funds, 1):
        m, op, pu, co, sc, pr, at, ve = (
            f["manager"], f["operation"], f["purity"], f["cost"],
            f["scale"], f["premium"], f["attitude"], f["verdict"])
        h.append('<div class="pf-card">')
        h.append('<div class="pf-head"><span class="nm">%d. %s <span class="code">%s</span></span>'
                 '<span class="sc">综合第 %d 名 · %.2f 分 · %s</span></div>'
                 % (i, f["short"], f["code"], f["rank"], f["score"], f["kind"]))
        h.append('<div class="pf-line"><b>经理</b>　%s ｜ 任职 %s（%.1f 年）｜ 从业 %s ｜ %s</div>'
                 % (m.get("name", "—"), m.get("since", "—"), m.get("tenure_y", 0),
                    m.get("experience_y", "—"), m.get("role", "—")))
        h.append('<div class="pf-line"><b>变动</b>　%s</div>' % m.get("change_note", "—"))
        h.append('<div class="pf-line"><b>在管</b>　%s</div>' % m.get("concurrent", "—"))
        h.append('<div class="pf-line"><b>判断</b>　%s</div>' % m.get("assessment", "—"))
        h.append('<div class="pf-line"><b>操作</b>　%s；%s</div>'
                 % (op.get("replication", "—"), op.get("futures", "—")))
        if op.get("securities_lending"):
            h.append('<div class="pf-line"><b>出借</b>　%s</div>' % op["securities_lending"])
        if op.get("cash_drag"):
            h.append('<div class="pf-line"><b>现金</b>　%s</div>' % op["cash_drag"])
        h.append('<div class="pf-line"><b>纯度</b>　%s ｜ %s</div>'
                 % (pu.get("participation", "—"), pu.get("bench_kind", "—")))
        h.append('<div class="pf-line"><b>偏离</b>　%s；%s</div>'
                 % (pu.get("bench_2025", "—"), pu.get("gap_3y", "—")))
        h.append('<div class="pf-line"><b>判断</b>　%s</div>' % pu.get("assessment", "—"))
        h.append('<div class="pf-line"><b>成本</b>　管理 %.2f%% + 托管 %.2f%% = 综合 %.2f%%%s</div>'
                 % (co.get("mgmt", 0), co.get("cust", 0), co.get("total", 0),
                    ("；" + co["fee_cut"]) if co.get("fee_cut") else ""))
        h.append('<div class="pf-line"><b>规模</b>　%s 亿（%s）｜ %s</div>'
                 % (sc.get("nav_yi", "—"), sc.get("asof", "—"), sc.get("note", "—")))
        prem = pr.get("note") or "无显著溢价"
        if pr.get("p_0930"):
            prem += "（6/30 %+.2f%% → 9/30 %+.2f%% → 10/22 %+.2f%%）" % (
                pr["p_0630"], pr["p_0930"], pr["p_1022"])
        h.append('<div class="pf-line"><b>溢价</b>　%s</div>' % prem)
        h.append('<div class="pf-line"><b>态度</b>　%s</div>' % at.get("assessment", "—"))
        h.append('<div class="pf-line"><b>分红/降费/申购</b>　%s ｜ %s ｜ %s</div>'
                 % (at.get("dividend", "—"), at.get("fee_cut", "—"), at.get("subscribe", "—")))
        pros = "".join("<li>%s</li>" % x for x in ve.get("pros", []))
        cons = "".join("<li>%s</li>" % x for x in ve.get("cons", []))
        h.append('<div class="pf-two"><div class="pf-box pro"><b>优势</b><ul>%s</ul></div>'
                 '<div class="pf-box con"><b>短板</b><ul>%s</ul></div></div>' % (pros, cons))
        h.append('<div class="pf-one"><b>综合判断：</b>%s<br><b>适合</b>：%s ｜ <b>不适合</b>：%s</div>'
                 % (ve.get("one", ""), ve.get("fit", "—"), ve.get("unfit", "—")))
        h.append('</div>')
    return "\n".join(h)


def main():
    d = json.load(open(DATA, encoding="utf-8"))
    meta, P = d["meta"], d["products"]
    rows = list(P.values())

    main_rows = [r for r in rows if r["index"] == "标普500"]
    etf = [r for r in main_rows if r["kind"] == "场内ETF"]
    off = [r for r in main_rows if r["where"] == "场外"]

    # ---- 01 卡片 ----
    off_sorted = sorted(off, key=lambda r: -r["penetrated_pct"])
    pen_min, pen_max = off_sorted[-1], off_sorted[0]
    bj = [r for r in rows if r["code"] == "050025"][0]

    # ---- p1 参与率与费率 ----
    order = (sorted(etf, key=lambda r: -r["penetrated_pct"])
             + sorted(off, key=lambda r: -r["penetrated_pct"]))
    r1 = []
    for r in order:
        d1 = r["direct_pct"]
        d2 = r["penetrated_pct"]
        vs = r["vs_bench_weight_pp"]
        r1.append(
            "<tr>"
            '<td class="name">%s<span class="code">%s</span></td>'
            "<td>%s</td><td>%s</td><td>%s</td><td>%s</td>"
            '<td data-v="%.4f">%s</td><td data-v="%.4f"><b>%.2f%%</b></td>'
            '<td data-v="%.4f" class="%s">%s</td>'
            '<td data-v="%.4f">%.2f%%</td><td data-v="%.4f">%.2f%%</td></tr>' % (
                r["short"], r["code"], chip(r["kind"]),
                pct(r["equity_pct"]) if r["equity_pct"] else "—",
                pct(r["fund_pct"]) if r["fund_pct"] else "—",
                pct(r["futures_pct"]) if r["futures_pct"] else "—",
                d1, pct(d1), d2, d2, vs,
                "hi" if vs > 0.05 else ("lo" if vs < -0.05 else "dim"),
                ("+" if vs > 0 else "") + "%.2f" % vs,
                r["own_fee"], r["own_fee"], r["comprehensive_fee"], r["comprehensive_fee"]))

    # ---- p2 收益与缺口 ----
    order2 = (sorted(etf, key=lambda r: -r["nav_6m"])
              + sorted(off, key=lambda r: -r["nav_6m"]))
    r2 = []
    for r in order2:
        em = r["end_minus_avg_pp"]
        r2.append(
            "<tr>"
            '<td class="name">%s<span class="code">%s</span></td>'
            '<td data-v="%.4f"><b>%.2f%%</b></td><td data-v="%.4f">%.2f%%</td>'
            '<td data-v="%.4f" class="%s">%s</td><td data-v="%.4f">%.2f%%</td>'
            '<td data-v="%.4f">%.2f%%</td><td data-v="%.4f" class="%s">%s</td>'
            '<td data-v="%.4f">%.2f%%</td><td data-v="%.4f" class="%s">%s</td>'
            '<td data-v="%.4f">%.2f%%</td><td data-v="%.4f" class="%s">%s</td></tr>' % (
                r["short"], r["code"], r["nav_6m"], r["nav_6m"], r["bench_6m"], r["bench_6m"],
                r["diff_6m"], "hi" if r["diff_6m"] > 0 else "lo",
                ("+" if r["diff_6m"] > 0 else "") + "%.2f" % r["diff_6m"],
                r["r_index_own"], r["r_index_own"],
                r["theory_high"], r["theory_high"],
                r["gap_high"], "hi" if r["gap_high"] < 0 else "dim",
                ("+" if r["gap_high"] > 0 else "") + "%.2f" % r["gap_high"],
                r["theory_low"], r["theory_low"],
                r["gap_low"], "hi" if r["gap_low"] < 0 else "dim",
                ("+" if r["gap_low"] > 0 else "") + "%.2f" % r["gap_low"],
                r["implied_high"], r["implied_high"], em,
                "lo" if em < 0 else "dim", ("+" if em > 0 else "") + "%.2f" % em))

    # ---- p3 基准口径 ----
    r3 = []
    for r in sorted(rows, key=lambda x: -x["bench_6m"]):
        bd = (r["bench_def"] or "—").replace("业绩比较基准为", "").replace("业绩比较基准", "")
        r3.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                  '<td style="text-align:left;white-space:normal;min-width:340px">%s</td>'
                  '<td data-v="%.2f">%.0f%%</td><td data-v="%.4f"><b>%.2f%%</b></td>'
                  '<td data-v="%.4f">%.2f%%</td></tr>'
                  % (r["short"], r["code"], bd, r["bench_weight"] * 100, r["bench_weight"] * 100,
                     r["bench_6m"], r["bench_6m"], r["r_index_own"], r["r_index_own"]))

    # ---- p4 规模 ----
    r4 = []
    for r in sorted(rows, key=lambda x: -(x["scale_chg_pct"] or -999)):
        c = r["scale_chg_pct"] or 0
        r4.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                  '<td data-v="%.0f">%s</td><td data-v="%.0f">%s</td>'
                  '<td data-v="%.4f" class="%s">%s</td>'
                  '<td style="text-align:left">%s</td></tr>'
                  % (r["short"], r["code"], r["nav_begin"] or 0, yi(r["nav_begin"]),
                     r["nav_end"] or 0, yi(r["nav_end"]), c,
                     "hi" if c > 0 else "lo", ("+" if c > 0 else "") + "%.1f%%" % c,
                     bar(c, -40, 70, "g" if c > 0 else "a")))

    # ---- p5 溢价 ----
    r5 = []
    for r in sorted(etf, key=lambda x: -(x.get("premium_end") or -99)):
        q = r.get("quote") or {}
        if not q.get("price_begin"):
            continue
        r5.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                  '<td>%.3f</td><td>%.4f</td><td data-v="%.4f"><b>%s</b></td>'
                  '<td>%.3f</td><td>%.4f</td><td data-v="%.4f"><b>%s</b></td>'
                  '<td data-v="%.4f">%s</td><td data-v="%.4f">%s</td>'
                  '<td data-v="%.4f"><b>%s</b></td></tr>'
                  % (r["short"], r["code"],
                     q["price_begin"], q["nav_begin"], q.get("premium_begin", 0),
                     pct(q.get("premium_begin"), 2, True),
                     q["price_end"], q["nav_end"], q.get("premium_end", 0),
                     pct(q.get("premium_end"), 2, True),
                     q["price_chg_pct"], pct(q["price_chg_pct"], 2, True),
                     r["nav_6m"], pct(r["nav_6m"], 2, True),
                     r.get("premium_adj_pct", 0), pct(r.get("premium_adj_pct"))))

    # ---- p6 原始数据 ----
    blocks = []
    for r in sorted(rows, key=lambda x: x["code"]):
        cls = r["all_classes"] or {}
        cls_txt = "；".join("%s：净值 %s%% / 基准 %s%%" % (k, v["nav_6m"], v["bench_6m"])
                           for k, v in cls.items())
        inner = [
            "<p><b>资产组合</b>（占净值）：权益 %s、基金投资 %s、现金 %s、期货名义敞口 %s</p>"
            % (pct(r["equity_pct"]), pct(r["fund_pct"]), pct(r["cash_pct"]), pct(r["futures_pct"])),
            "<p><b>穿透说明</b>：%s</p>" % (r["penetration_note"] or "—"),
            "<p><b>费率</b>：本层管理费 %s%% + 托管费 %s%%；%s。豁免标记：管理费 %s／托管费 %s</p>"
            % (r["mgmt"], r["cust"], r["fee_note"],
               "有" if r["mgmt_waiver"] else "无", "有" if r["cust_waiver"] else "无"),
            "<p><b>各份额半年收益</b>：%s</p>" % (cls_txt or "—"),
        ]
        if r["mgmt_note"]:
            inner.append("<p><b>管理费附注原文</b></p><div class='rawtext'>%s</div>" % r["mgmt_note"])
        if r["cust_note"]:
            inner.append("<p><b>托管费附注原文</b></p><div class='rawtext'>%s</div>" % r["cust_note"])
        if r["raw_futures"]:
            inner.append("<p><b>期货合约原文</b></p><div class='rawtext'>%s</div>" % r["raw_futures"])
        if r["raw_portfolio"]:
            inner.append("<p><b>资产组合原文</b></p><div class='rawtext'>%s</div>" % r["raw_portfolio"])
        if r.get("underlying"):
            ul = "；".join("%s（占净值 %.2f%%，费率 %.4f%%）" % (u["name"], u["weight"], u["fee"])
                          for u in r["underlying"])
            inner.append("<p><b>底层持仓</b>：%s</p>" % ul)
        blocks.append("<details><summary>%s · %s <span class='dim'>（%s）</span></summary>%s</details>"
                      % (r["short"], r["code"], r["pdf"], "".join(inner)))

    fut_total = sum(r["futures_mv"] or 0 for r in rows) / 1e8

    # ---- p7 推荐排名（量化打分） ----
    score = json.load(open(os.path.join(ROOT, "data", "score.json"), encoding="utf-8"))
    try:
        subs = json.load(open(os.path.join(ROOT, "data", "subscribe_status.json"),
                              encoding="utf-8"))
    except Exception:                       # noqa: BLE001
        subs = {}

    def sub_label(code):
        s = (subs.get(code) or {}).get("sgzt")
        if not s:
            return '<span class="dim">—</span>'
        if s == "场内买入":
            return '<span class="chip etf">场内买入</span>'
        if s == "暂停申购":
            return '<span class="chip ew" style="background:#fdf0ee;color:#c0392b">暂停申购</span>'
        if "限制" in s:
            return '<span class="chip fof">%s</span>' % s
        return '<span class="chip ew">%s</span>' % s

    SUBKEY = {"513500": "513500", "159612": "159612", "159655": "159655", "513650": "513650",
              "050025": "050025", "161125": "161125", "007721": "007721",
              "017028": "017028", "017641": "017641", "018064": "018064"}

    DIMS = [("长期收益兑现", "return", 40), ("真实敞口", "exposure", 20),
            ("持有成本", "cost", 20), ("规模与稳定", "scale", 12), ("买入摩擦", "friction", 8)]

    def sbar(val, full):
        p = max(0.0, min(100.0, val / full * 100.0))
        return ('<div class="bar g"><i style="width:%.1f%%"></i></div>'
                '<span class="dim" style="font-size:11.5px">%.1f</span>' % (p, val))

    r7 = []
    for r in score["ranking"]:
        b = r["score_breakdown"]
        rk = r["rank"]
        badge = ('<b style="color:var(--green)">%d</b>' % rk if rk <= 4
                 else ('<b>%d</b>' % rk if rk <= 7 else '<span class="dim">%d</span>' % rk))
        dim_cells = "".join(
            '<td data-v="%.2f">%s</td>' % (b[name], sbar(b[name], full))
            for name, _key, full in DIMS)
        r7.append(
            "<tr>"
            '<td data-v="%d">%s</td>'
            '<td class="name">%s<span class="code">%s</span></td>'
            "<td>%s</td>"
            '<td data-v="%.2f"><b>%.2f</b></td>'
            "%s"
            '<td data-v="%.2f">%.2f%%</td><td data-v="%.2f">%.2f%%</td>'
            '<td data-v="%.2f">%.2f%%</td>'
            '<td data-v="%.3f">%.2f%%</td><td data-v="%.2f">%.2f%%</td>'
            '<td data-v="%d">%d–%d%s</td>'
            "<td>%s</td></tr>" % (
                rk, badge, r["short"], r["code"], chip(r["kind"]), r["score"], r["score"],
                dim_cells,
                r["r3"] or 0, r["r3"] or 0, r["r1"] or 0, r["r1"] or 0,
                r["r6"], r["r6"], r["fee"], r["fee"], r["penetrated"], r["penetrated"],
                r["rank_max"], r["rank_min"], r["rank_max"],
                "" if r["rank_stable"] else " ⚠",
                sub_label(SUBKEY.get(r["code"], r["code"]))))

    r8 = []
    for r in score["ranking"]:
        alt = r.get("alt_ranks", {})
        stable = r["rank_stable"]
        r8.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                  '<td data-v="%d"><b>%d</b></td>'
                  '<td data-v="%d">%d</td><td data-v="%d">%d</td><td data-v="%d">%d</td>'
                  '<td data-v="%d">%d–%d</td>'
                  '<td style="text-align:left" class="%s">%s</td></tr>'
                  % (r["short"], r["code"], r["rank"], r["rank"],
                     alt.get("收益优先", 0), alt.get("收益优先", 0),
                     alt.get("成本优先", 0), alt.get("成本优先", 0),
                     alt.get("结构优先", 0), alt.get("结构优先", 0),
                     r["rank_max"], r["rank_min"], r["rank_max"],
                     "hi" if stable else "lo",
                     "权重不敏感，结论稳" if stable else "对权重敏感，需谨慎"))

    # ---- p8 三季报更新 ----
    qc_path = os.path.join(ROOT, "data", "q3_compare.json")
    qc = (json.load(open(qc_path, encoding="utf-8")) if os.path.exists(qc_path)
          else {"rank_chg": [], "scale": [], "hold": [], "premium": [], "quarter": []})
    try:
        latest = json.load(open(os.path.join(ROOT, "data", "latest.json"),
                                encoding="utf-8"))
    except Exception:                       # noqa: BLE001
        latest = {"products": {}, "subscribe": {}}
    LP = latest.get("products") or {}
    wr2 = json.load(open(os.path.join(ROOT, "data", "window_robust.json"),
                         encoding="utf-8"))
    lc_path = os.path.join(ROOT, "data", "live_compare.json")
    lc = (json.load(open(lc_path, encoding="utf-8")) if os.path.exists(lc_path)
          else {"rank_chg": [], "returns": [], "premium": []})

    def idx(lst, code):
        for x in lst:
            if x["code"] == code:
                return x
        return {}

    # ---- p0 最新跟踪 ----
    def lpct(v):
        return ("%+.2f%%" % v) if v is not None else "—"

    # 1. 排名
    ll1 = []
    for x in sorted(lc["rank_chg"], key=lambda z: z["new_rank"]):
        mv = x["move"]
        mcls = "hi" if mv > 0 else ("lo" if mv < 0 else "dim")
        mtxt = ("↑%d" % mv) if mv > 0 else (("↓%d" % -mv) if mv < 0 else "—")
        d = x["delta"]
        ll1.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td data-v="%d">%d</td><td data-v="%d"><b>%d</b></td>'
                   '<td data-v="%d" class="%s"><b>%s</b></td>'
                   '<td data-v="%.2f">%.2f</td><td data-v="%.2f"><b>%.2f</b></td>'
                   '<td data-v="%.2f" class="%s">%+.2f</td></tr>'
                   % (x["short"], x["code"], x["old_rank"], x["old_rank"],
                      x["new_rank"], x["new_rank"], mv, mcls, mtxt,
                      x["old_score"], x["old_score"], x["new_score"], x["new_score"],
                      d, "hi" if d > 0 else ("lo" if d < 0 else "dim"), d))

    # 2. 收益
    ll2 = []
    for x in sorted(lc["returns"], key=lambda z: -(z.get("new_3y") or -999)):
        cell = lambda v, cls="": ('<td data-v="%.2f" class="%s"><b>%s</b></td>'
                                  % (v, cls, lpct(v))) if v is not None else '<td class="dim">—</td>'
        m = x.get("m1")
        ll2.append('<tr><td class="name">%s<span class="code">%s</span></td>%s'
                   '%s%s%s%s</tr>'
                   % (x["short"], x["code"],
                      ('<td data-v="%.2f" class="lo"><b>%s</b></td>' % (m, lpct(m))) if m is not None else '<td class="dim">—</td>',
                      cell(x.get("new_6m")), cell(x.get("new_1y")), cell(x.get("new_3y")),
                      cell(x.get("old_3y"))))

    # 3. 溢价
    ll3 = []
    for x in sorted(lc["premium"], key=lambda z: -(z.get("p_latest") or -99)):
        f = lambda v: lpct(v)
        adj = x.get("adj_latest")
        ll3.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td>%s</td><td>%s</td><td>%s</td>'
                   '<td data-v="%.2f"><b>%s</b></td><td>%s</td>'
                   '<td data-v="%.2f">%s</td><td>%s</td></tr>'
                   % (x["short"], x["code"], f(x["p_0630"]), f(x["p_0930"]),
                      f(x["p_1022"]), x["p_latest"], f(x["p_latest"]),
                      f(x["p_1y"]), adj, ("%.2f%%" % adj) if adj is not None else "—",
                      sub_label(x["code"])))

    # 1. 排名变化（三季报历史）
    rq1 = []
    for r in score["ranking"]:
        x = idx(qc["rank_chg"], r["code"])
        if not x:
            continue
        mv = x["move"]
        mcls = "hi" if mv > 0 else ("lo" if mv < 0 else "dim")
        mtxt = ("↑%d" % mv) if mv > 0 else (("↓%d" % -mv) if mv < 0 else "—")
        d = x["delta"]
        rq1.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td data-v="%d">%d</td><td data-v="%d"><b>%d</b></td>'
                   '<td data-v="%d" class="%s"><b>%s</b></td>'
                   '<td data-v="%.2f">%.2f</td><td data-v="%.2f"><b>%.2f</b></td>'
                   '<td data-v="%.2f" class="%s">%+.2f</td></tr>'
                   % (r["short"], r["code"], x["old_rank"], x["old_rank"],
                      x["new_rank"], x["new_rank"], mv, mcls, mtxt,
                      x["old_score"], x["old_score"], x["new_score"], x["new_score"],
                      d, "hi" if d > 0 else ("lo" if d < 0 else "dim"), d))

    # 2. 规模
    rq2 = []
    for r in sorted(score["ranking"], key=lambda z: -(idx(qc["scale"], z["code"]).get("chg_pct") or -999)):
        x = idx(qc["scale"], r["code"])
        if not x:
            continue
        c = x["chg_pct"] or 0
        rq2.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td data-v="%.0f">%.1f 亿</td><td data-v="%.0f">%.1f 亿</td>'
                   '<td data-v="%.2f" class="%s"><b>%+.1f%%</b></td>'
                   '<td style="text-align:left">%s</td></tr>'
                   % (r["short"], r["code"], x["nav_0630"], x["nav_0630"] / 1e8,
                      x["nav_0930"], x["nav_0930"] / 1e8, c,
                      "hi" if c > 0 else "lo", c, bar(c, -10, 20, "g" if c > 0 else "a")))

    # 3. 持仓
    rq3 = []
    for r in score["ranking"]:
        x = idx(qc["hold"], r["code"])
        if not x:
            continue
        f = lambda v: ("%.2f%%" % v) if v else "—"
        rq3.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>'
                   '<td class="%s">%s</td><td data-v="%.2f"><b>%.2f%%</b></td></tr>'
                   % (r["short"], r["code"], f(x["eq_0630"]), f(x["eq_0930"]),
                      f(x["fund_0630"]), f(x["fund_0930"]), f(x["fut_0630"]),
                      "dim" if x["holds_futures"] else "hi",
                      "持有" if x["holds_futures"] else "未持有",
                      x["penetrated_0630"], x["penetrated_0630"]))

    # 4. 溢价四时点
    rq4 = []
    for r in sorted(score["ranking"], key=lambda z: -(idx(qc["premium"], z["code"]).get("p_0930") or -99)):
        x = idx(qc["premium"], r["code"])
        if not x:
            continue
        f = lambda v: ("%+.2f%%" % v) if v is not None else "—"
        rq4.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td>%s</td><td data-v="%.2f"><b>%s</b></td><td>%s</td>'
                   '<td data-v="%.2f"><b>%.2f%%</b></td><td>%s</td></tr>'
                   % (r["short"], r["code"], f(x["p_0630"]), x["p_0930"], f(x["p_0930"]),
                      f(x["p_latest"]), x["adj_0930"], x["adj_0930"],
                      sub_label(r["code"])))

    # 5. 单季
    rq5 = []
    for r in sorted(score["ranking"], key=lambda z: -(idx(qc["quarter"], z["code"]).get("q3") or -99)):
        x = idx(qc["quarter"], r["code"])
        if not x or x.get("q3") is None:
            continue
        d = x.get("q3_diff") or 0
        rq5.append('<tr><td class="name">%s<span class="code">%s</span></td>'
                   '<td data-v="%.2f"><b>%.2f%%</b></td><td data-v="%.2f">%.2f%%</td>'
                   '<td data-v="%.2f" class="%s">%+.2f</td></tr>'
                   % (r["short"], r["code"], x["q3"], x["q3"],
                      x.get("q3_bench") or 0, x.get("q3_bench") or 0,
                      d, "hi" if d > 0 else "lo", d))

    # 6. 窗口稳健性
    rq6 = []
    vn2 = wr2["variants"]
    for r in score["ranking"]:
        d = wr2["ranks"].get(r["code"]) or {}
        vals = [d.get(n, 0) for n in vn2]
        span = max(vals) - min(vals)
        rq6.append('<tr><td class="name">%s<span class="code">%s</span></td>%s'
                   '<td data-v="%d" class="%s"><b>%d</b></td>'
                   '<td style="text-align:left" class="%s">%s</td></tr>'
                   % (r["short"], r["code"],
                      "".join('<td data-v="%d">%d</td>' % (v, v) for v in vals),
                      span, "hi" if span <= 1 else ("lo" if span >= 4 else "dim"), span,
                      "hi" if span <= 1 else ("lo" if span >= 4 else "dim"),
                      "窗口不敏感" if span <= 1 else
                      ("对窗口高度敏感 ⚠" if span >= 4 else "略有浮动")))

    fd_path = os.path.join(ROOT, "data", "funds_premium.json")
    fd = json.load(open(fd_path, encoding="utf-8")) if os.path.exists(fd_path) else None
    if fd:
        live_html = blv.build_panel_html(fd)
        p0_corr = blv.build_p0_correction(fd)
        live_js = blv.build_script(fd)
        hero_sub = ("最新官方数据模块：<b>净值 FSRQ %s</b> · 场内行情与实时修正溢价更新至 <b>%s</b> · "
                    "场外限购规则核至基金公司最新公告 ｜ 历史穿透：中报 / 三季报"
                    % (fd.get("nav_asof"), fd.get("generated_at")))
        gen_str = fd.get("generated_at")
        live_css = blv.CSS
    else:
        live_html = '<div class="note">未找到 <code>data/funds_premium.json</code>，请先运行 <code>python scripts/official_data.py</code>。</div>'
        p0_corr, live_js, hero_sub, gen_str, live_css = "", "", "历史报告（尚未接入最新官方数据模块）", "2026-12-25", ""

    sub_dates = sorted({(v or {}).get("fetched_at", "")[:16] for v in (subs or {}).values() if v.get("fetched_at")})
    sub_caption = ('<p class="dim" style="font-size:12.5px">本页打分为历史三季报口径组内相对分，请勿跨期直接比分数；'
                   '末列「申购状态」已同步至最新净值披露快照（%s）。</p>' % "、".join(sub_dates[-2:])) if sub_dates else ""

    # 把页签与全部面板移到 Hero 正下方（首屏即见最新模块），中报方法论 01–04 收进折叠附录
    intro_start = TPL.index('<h2><span class="num">01</span>关键发现</h2>')
    tabs_start = TPL.index('  <div class="tabs">')
    p3_idx = TPL.index('<h2><span class="num">03</span>')
    footer_idx = TPL.index('<footer>')
    tpl_ordered = (
        TPL[:intro_start]
        + TPL[tabs_start:p3_idx]
        + "\n<details style='margin-top:32px'><summary>中报历史方法论与复现背景"
          "（固定基准 2026-06-30 中报 / 09-30 季报：关键发现 / 方法论 / 未能解释的部分 / 复现步骤，点击展开）</summary>\n"
        + TPL[intro_start:tabs_start]
        + TPL[p3_idx:footer_idx]
        + "\n</details>\n"
        + TPL[footer_idx:]
    )

    html = (tpl_ordered
            .replace("__LIVE_CSS__", live_css)
            .replace("__HERO_SUB__", hero_sub)
            .replace("__LIVE_PANEL__", live_html)
            .replace("__P0_CORRECTION__", p0_corr)
            .replace("__LIVE_SCRIPT__", live_js)
            .replace("__SUB_CAPTION__", sub_caption)
            .replace("__N__", str(len(rows)))
            .replace("__TOP1__", score["ranking"][0]["short"])
            .replace("__TOP1_SCORE__", "%.2f" % score["ranking"][0]["score"])
            .replace("__GAP__", "%.0f" % (score["ranking"][3]["score"]
                                          - score["ranking"][4]["score"]))
            .replace("__PEN_MIN__", "%.2f" % pen_min["penetrated_pct"])
            .replace("__PEN_MAX__", "%.2f" % pen_max["penetrated_pct"])
            .replace("__PEN_TOP__", pen_max["short"]).replace("__PEN_TOPV__", "%.2f" % pen_max["penetrated_pct"])
            .replace("__PEN_BOT__", pen_min["short"]).replace("__PEN_BOTV__", "%.2f" % pen_min["penetrated_pct"])
            .replace("__FEE_GAP__", "%.2f" % bj["comprehensive_fee"])
            .replace("__FEE_COMP__", "%.2f" % bj["comprehensive_fee"])
            .replace("__FUT_TOTAL__", "%.2f" % fut_total)
            .replace("__BENCH_MIN__", "%.2f" % min(r["bench_6m"] for r in rows))
            .replace("__BENCH_MAX__", "%.2f" % max(r["bench_6m"] for r in rows))
            .replace("__BENCH_SPREAD__", "%.2f" % (max(r["bench_6m"] for r in rows)
                                                   - min(r["bench_6m"] for r in rows)))
            .replace("__R_HIGH__", "%.2f" % meta["r_index_high"])
            .replace("__R_LOW__", "%.2f" % meta["r_index_low"])
            .replace("__ROWS_L1__", "".join(ll1))
            .replace("__ROWS_L2__", "".join(ll2))
            .replace("__ROWS_L3__", "".join(ll3))
            .replace("__ROWS_Q1__", "".join(rq1))
            .replace("__ROWS_Q2__", "".join(rq2))
            .replace("__ROWS_Q3__", "".join(rq3))
            .replace("__ROWS_Q4__", "".join(rq4))
            .replace("__ROWS_Q5__", "".join(rq5))
            .replace("__ROWS_Q6__", "".join(rq6))
            .replace("__ROWS_P7__", "".join(r7))
            .replace("__ROWS_P8__", "".join(r8))
            .replace("__ROWS_P1__", "".join(r1))
            .replace("__ROWS_P2__", "".join(r2))
            .replace("__ROWS_P3__", "".join(r3))
            .replace("__ROWS_P4__", "".join(r4))
            .replace("__ROWS_P5__", "".join(r5))
            .replace("__RAW_BLOCKS__", "".join(blocks))
            .replace("__PROFILE_PANEL__", build_profile_panel())
            .replace("__GEN__", gen_str))
    out = os.path.join(ROOT, "index.html")
    open(out, "w", encoding="utf-8").write(html)
    print("saved -> index.html  (%.1f KB)" % (len(html.encode("utf-8")) / 1024))


if __name__ == "__main__":
    main()
