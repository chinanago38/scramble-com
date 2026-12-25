#!/usr/bin/env python3
"""トップの一番上の「実況タイムライン」（2026-12-25）。
元は手元のデータだけ：data/js_scramble.json（公表の一覧）・tools/m2026.json（2026年度の月別）・data.py（2025年度）。ここからは外へ読みに行かない。
build.py が作り直すたびに入れる（js.yml の毎日の作り直しで消えない）。
公開中のページだけに入れる時：python tools/jikkyo.py <本番から取った index.html>（印の間だけを書き換える）"""
import datetime, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import YEARS, COUNTRY, MONTHS, M2025, M2026, M2026_ASOF_DATE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://xn--pckta2g7cl0c.com"
S, E = "<!--SCJ:start-->", "<!--SCJ:end-->"
esc = html.escape
W = "月火水木金土日"
Z = str.maketrans("０１２３４５６７８９", "0123456789")

def jd(d):
    x = datetime.date.fromisoformat(d)
    return f"{x.year}年{x.month}月{x.day}日（{W[x.weekday()]}）"

def md(d):
    x = datetime.date.fromisoformat(d)
    return f"{x.month}月{x.day}日"

def c(n):
    return f"{n:,}"

PUB = json.load(open(os.path.join(ROOT, "tools", "m2026.json"), encoding="utf-8"))
ITEMS = [i for i in json.load(open(os.path.join(ROOT, "data", "js_scramble.json"), encoding="utf-8"))["items"]
         if i.get("date", "") >= "2025-04-01" and "緊急発進" in i["title"]]
M = M2026
L = len(M["合計"]) - 1          # 最新の月の位置（0＝4月）
LM = MONTHS[L]
PREF = {"北空": "北部", "中空": "中部", "西空": "西部", "南西空": "南西"}

def sm(t, k, n):
    return sum(t[k][:n])

def row_text(i):
    """公表1件ごとの (札, 文, サイト内のリンク, リンクの文)"""
    title = i["title"].translate(Z)
    d = i["date"]
    y, m = int(d[:4]), int(d[5:7])
    fy = y if m >= 4 else y - 1            # 公表した年度
    mm = re.search(r"月間.*?（令和(\d+)年(\d+)月）", title)
    if mm:
        dm = int(mm.group(2))
        dfy = 2018 + int(mm.group(1)) - (0 if dm >= 4 else 1)
        k = (dm - 4) % 12
        t = M2026 if dfy == 2026 else M2025 if dfy == 2025 else None
        head = f"{dm}月分の回数"
        if t is None or k >= len(t["合計"]):
            return head, f"統合幕僚監部が、{dm}月分の月間緊急発進状況を公表しました。回数は公式の資料で確かめてください。", "/latest/", "最新の回数"
        other = t["合計"][k] - t["中国"][k] - t["ロシア"][k]
        x = (f"{dm}月の緊急発進は{c(t['合計'][k])}回。対象は中国機{t['中国'][k]}回・ロシア機{t['ロシア'][k]}回" + (f"・その他{other}回" if other else "") +
             f"。方面隊では南西{t['南西空'][k]}・西部{t['西空'][k]}・北部{t['北空'][k]}・中部{t['中空'][k]}回。")
        return head, x, ("/latest/" if dfy == 2026 else "/data/"), ("月ごとの表" if dfy == 2026 else "2025年度の月別")
    dfy = fy if not re.search(r"2025年度（令和7年度）", title) else 2025
    g = re.search(r"(\d{4})年度", title)
    if g:
        dfy = int(g.group(1))
    elif "令和6年度" in title:
        dfy = 2024
    t = M2026 if dfy == 2026 else M2025 if dfy == 2025 else None
    if "上半期" in title:
        n = 6
        head = f"{dfy}年度の上半期"
    elif "3四半期" in title:
        n = 9
        head = f"{dfy}年度の4〜12月"
    elif "1四半期" in title or "１四半期" in i["title"]:
        n = 3
        head = f"{dfy}年度の4〜6月"
    else:
        n = 12
        head = f"{dfy}年度の1年間"
    if n == 12 and dfy in YEARS:
        cc = COUNTRY.get(dfy)
        x = f"{dfy}年度の緊急発進は{c(YEARS[dfy][0])}回（南西航空方面隊{YEARS[dfy][4]}回）。"
        if cc:
            x += f"対象は中国機{cc[0]}回・ロシア機{cc[1]}回などです（推定を含む）。"
        return head, x, "/data/", "年度ごとの推移"
    if t and len(t["合計"]) >= n:
        x = f"{head[7:]}の緊急発進は合計{c(sm(t, '合計', n))}回（中国機{sm(t, '中国', n)}回・ロシア機{sm(t, 'ロシア', n)}回）。"
        if dfy == 2026 and n == 6:
            x += "公表資料は、ロシアの情報収集機の飛行、中国の情報収集機の飛行、中国とロシアの爆撃機の共同飛行を特徴に挙げています。"
        return head, x, ("/latest/" if dfy == 2026 else "/data/"), ("月ごとの表" if dfy == 2026 else "年度ごとの推移")
    return head, f"統合幕僚監部が、{head}の緊急発進の実施状況を公表しました。", "/data/", "年度ごとの推移"

def thumb(u):
    return u.replace("/1280px-", "/500px-")

# 行の写真（Wikimedia Commons・使ってよい物だけ）。発表の日の写真ではないので「イメージ」と書く
PHOTOS = {
    0: ("9/9a/JASDF_equipment_F-15J_%2811%29.jpg", "File:JASDF_equipment_F-15J_(11).jpg", "F-15J戦闘機", "航空自衛隊", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
    2: ("1/13/JASDF_equipment_F-15J_%282%29.jpg", "File:JASDF_equipment_F-15J_(2).jpg", "洋上を飛ぶF-15J", "航空自衛隊", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
    4: ("1/1b/Two_JASDF_F-15J_take_off_in_formation.JPEG", "File:Two_JASDF_F-15J_take_off_in_formation.JPEG", "編隊で離陸するF-15J（過去の撮影）", "SSGT. JAMES R. FERGUSON, USAF", "パブリックドメイン", ""),
    6: ("c/c4/JASDF_F-15J%2852-8951%29_take_off_at_Komatsu_Air_Base_September_13%2C_2022_02.jpg", "File:JASDF_F-15J(52-8951)_take_off_at_Komatsu_Air_Base_September_13,_2022_02.jpg", "小松基地を離陸するF-15J（2022年9月）", "Hunini", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    8: ("e/e3/JASDF_equipment_F-15J_%283%29.jpg", "File:JASDF_equipment_F-15J_(3).jpg", "F-15J戦闘機", "航空自衛隊", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/"),
}

def photo(n):
    p = PHOTOS.get(n)
    if not p:
        return ""
    path, page, alt, who, lic, lu = p
    name = path.rsplit("/", 1)[1]
    src = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{path}/500px-{name}"
    l = f'<a href="{lu}" rel="noopener license" target="_blank">{lic}</a>' if lu else lic
    return (f'<figure class="jk-ph"><img src="{src}" alt="{esc(alt)}" width="500" height="333" loading="lazy" decoding="async">'
            f'<figcaption>イメージ：{esc(alt)}。この発表の日の写真ではありません。写真：{esc(who)}・{l}・<a href="https://commons.wikimedia.org/wiki/{page}" rel="noopener" target="_blank">Commons</a></figcaption></figure>')

def rows():
    out = []
    for n, i in enumerate(ITEMS[:24]):
        head, x, link, lt = row_text(i)
        out.append(f'<li id="scj-{i["date"]}-{n}"><time datetime="{i["date"]}">{jd(i["date"])}公表</time><b>{esc(head)}</b><span class="scj-x">{esc(x)}</span>{photo(n)}'
                   f'<span class="scj-a"><a href="{esc(i["url"])}" rel="noopener" target="_blank">公式の資料（PDF）</a><a href="{link}">{lt}</a></span></li>')
    return out

CSS = """<style>
#scj{margin:18px 0 26px;text-align:left}#scj *{box-sizing:border-box}#scj h2{font-size:1.3rem;line-height:1.45;margin:26px 0 10px;border:0;padding:0;background:none;color:#0c2545}
#scj .scj-hero{border-radius:26px;padding:20px 18px 22px;background:radial-gradient(120% 90% at 90% 0,#2b6cb0 0,#12335c 48%,#081a33 100%);color:#fff;box-shadow:0 18px 40px -22px #081a33}
#scj .scj-hero p{color:#fff;margin:0;line-height:1.6}#scj .scj-k{font-weight:800;font-size:.95rem;color:#ffd87a!important}#scj .scj-h{font-size:clamp(1.35rem,6vw,2.1rem);font-weight:900;margin:4px 0 2px!important;line-height:1.35!important}
#scj .scj-big{font-size:clamp(3rem,15vw,4.6rem);font-weight:900;line-height:1.1!important}#scj .scj-big small{font-size:.3em;margin-left:4px}
#scj .scj-g{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 0}#scj .scj-g span{display:block;flex:1 1 92px;border-radius:16px;background:rgba(255,255,255,.14);padding:6px 8px;text-align:center;font-size:.86rem}#scj .scj-g b{display:block;font-size:1.5rem;line-height:1.3}
#scj .scj-lb{margin-top:12px!important;font-size:.86rem;font-weight:700}
#scj .scj-no{margin-top:12px!important;padding:10px 12px;border-radius:16px;background:#fff;color:#0c2545!important;font-weight:700;font-size:.95rem}
#scj .scj-go{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}#scj .scj-go a{display:inline-flex;align-items:center;min-height:44px;padding:4px 16px;border-radius:99px;background:rgba(255,255,255,.16);box-shadow:inset 0 0 0 1px rgba(255,255,255,.55);color:#fff;font-weight:700;text-decoration:none}
#scj ol{list-style:none;margin:0;padding:0 0 0 18px;border-left:3px solid #9cc3ea}#scj ol li{position:relative;list-style:none;margin:0 0 14px;padding:12px 14px;border-radius:18px;background:#fff;color:#13233f;box-shadow:0 10px 26px -18px rgba(12,37,69,.6),inset 0 0 0 1px #dbe7f4}
#scj ol li:before{content:"";position:absolute;left:-26px;top:18px;width:11px;height:11px;border-radius:50%;background:#1c63b0;box-shadow:0 0 0 3px #dcebfa}
#scj li time{display:block;font-size:.85rem;font-weight:700;color:#3d5474}#scj li b{display:block;font-size:1.05rem;color:#0c2545}#scj .scj-x{display:block;line-height:1.75}
#scj .scj-a{display:flex;flex-wrap:wrap;gap:4px 16px}#scj .scj-a a{display:inline-flex;align-items:center;min-height:44px;font-weight:700;color:#12579b}
#scj figure{margin:8px 0 2px;max-width:420px}#scj figure img{display:block;width:100%;height:auto;border-radius:14px}#scj figcaption{font-size:.75rem;line-height:1.5;color:#44546a;margin-top:3px}
#scj summary{display:flex;align-items:center;justify-content:center;min-height:48px;border-radius:99px;background:#e6f0fb;color:#0c2545;font-weight:800;cursor:pointer;margin:0 0 14px}
#scj .scj-t{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:12px}#scj .scj-c{border-radius:20px;background:#fff;color:#13233f;padding:10px 12px;box-shadow:0 10px 26px -18px rgba(12,37,69,.6),inset 0 0 0 1px #dbe7f4}
#scj .scj-c table{width:100%;min-width:0;border-collapse:collapse;font-size:.95rem;table-layout:fixed}#scj .scj-c th,#scj .scj-c td{padding:6px 4px;border:0;border-bottom:1px solid #dbe7f4;text-align:right;color:#13233f;background:none}#scj .scj-c th:first-child,#scj .scj-c td:first-child{text-align:left;width:44%}#scj caption{font-weight:800;text-align:left;color:#0c2545;padding:0 0 4px}
#scj .scj-n{border-radius:20px;background:#fff6dc;color:#3b2c00;padding:12px 16px}#scj .scj-n p{margin:0 0 8px;color:#3b2c00}#scj .scj-n p:last-child{margin:0}
#scj-vote{scroll-margin-top:80px}
</style>"""

def table(title, names, keys):
    tot = sum(M["合計"])
    b = "".join(f"<tr><td>{n}</td><td>{c(M[k][L]) if k in M else 0}回</td><td>{c(sum(M.get(k, [0])))}回</td></tr>" for n, k in zip(names, keys))
    return (f'<div class="scj-c"><table><caption>{title}</caption><tr><th scope="col">区分</th><th scope="col">{LM}</th><th scope="col">4月〜{LM}</th></tr>{b}'
            f'<tr><td><b>合計</b></td><td><b>{c(M["合計"][L])}回</b></td><td><b>{c(tot)}回</b></td></tr></table></div>')

def block():
    other = M["合計"][L] - M["中国"][L] - M["ロシア"][L]
    R = rows()
    first, rest = "".join(R[:10]), "".join(R[10:])
    mpub = PUB["published"]
    days = "、".join(f"{md(i['date'])}（{int(re.search(r'年(\d+)月）', i['title'].translate(Z)).group(1))}月分）"
                    for i in reversed(ITEMS) if "月間" in i["title"] and i["date"] >= "2026-05-01" and re.search(r"年(\d+)月）", i["title"].translate(Z)))
    nxt = f"{int(LM[:-1]) % 12 + 1}月分"
    return f"""{S}{CSS}<section id="scj" class="jkc-log">
<div class="scj-hero">
<p class="scj-k">最新の公式の発表（統合幕僚監部）</p>
<p class="scj-h">{jd(mpub)}公表<br>{LM}の緊急発進（スクランブル）</p>
<p class="scj-big">{c(M["合計"][L])}<small>回</small></p>
<p class="scj-lb">どこの国の機へ（推定を含む）</p>
<p class="scj-g"><span>中国機<b>{M["中国"][L]}回</b></span><span>ロシア機<b>{M["ロシア"][L]}回</b></span><span>その他<b>{other}回</b></span></p>
<p class="scj-lb">どの方面の部隊が発進したか（航空方面隊別）</p>
<p class="scj-g"><span>南西<b>{M["南西空"][L]}回</b></span><span>西部<b>{M["西空"][L]}回</b></span><span>北部<b>{M["北空"][L]}回</b></span><span>中部<b>{M["中空"][L]}回</b></span></p>
<p class="scj-no">いま飛んでいる機体の位置や、今日発進があったかどうかは、このページでは分かりません（リアルタイムの位置は分かりません）。載せているのは公式に発表された回数だけで、数字は{md(M2026_ASOF_DATE)}現在の速報値です。</p>
<p class="scj-go"><a href="#scj-log">実況タイムライン</a><a href="#scj-tables">回数の表</a><a href="#scj-vote">投票とコメント</a><a href="/latest/">月ごとの詳しい表</a></p>
</div>
<h2 id="scj-log">スクランブル発進の速報タイムライン（公表ごとに1行・新しい順）</h2>
<ol>{first}</ol>
<details><summary>それより前の発表を開く（あと{len(R) - 10}件）</summary><ol>{rest}</ol></details>
<p><a href="/jikkyo/feed.xml">このタイムラインの更新を受け取る（RSS）</a></p>
<h2 id="scj-tables">今月分と今年度の回数</h2>
<p>「今月」の欄は、公式に発表されている一番新しい月（{LM}）です。{nxt}より後の回数は、まだ発表されていません。</p>
<div class="scj-t">{table("航空方面隊ごとの回数", ["南西航空方面隊", "西部航空方面隊", "北部航空方面隊", "中部航空方面隊"], ["南西空", "西空", "北空", "中空"])}{table("対象の国・地域ごとの回数", ["中国", "ロシア", "北朝鮮", "その他"], ["中国", "ロシア", "北朝鮮", "その他"])}</div>
<h2>速報を読む時の注意</h2>
<div class="scj-n">
<p><b>発表がない日は、発進がなかった日とは限りません。</b>緊急発進の回数は、月ごと・四半期ごと・年度ごとにまとめて公表されます。ある日にこのページの行が増えなくても、その日に発進があったかどうかは、この数字からは分かりません。</p>
<p><b>回数は、領空侵犯の件数ではありません。</b>領空に入るおそれがあると判断して発進した回数です。</p>
<p><b>行の回数は、今の表の数字です。</b>月ごとの数字は速報値で、後の発表で直ることがあります。公表した時の数字は、各行の公式の資料で確かめられます。</p>
<p><b>方面は、発進した部隊の区分です。</b>相手の機体が飛んだ場所や道すじを表す数字ではありません。国と方面を組み合わせた回数は、この表には載せていません。</p>
<p><b>次の発表の日は、前もって分かりません。</b>2026年度のこれまでの月ごとの公表日は、{days}でした。{nxt}は、公式の一覧に出てから、このページに足します。</p>
</div>
<h2 id="scj-voteh">みんなの投票とコメント</h2>
<p>数字を読んだ感想や、空港や航空祭で戦闘機を見た思い出を書けます。機体や部隊の動き、隊員の名前は書かないでください。</p>
<div id="scj-vote"></div>
</section><script src="/comments.php?a=js&amp;ev=%2Fjikkyo%2Fsct-top%2F" defer></script>{E}"""

def inject(page):
    """トップの絵（page-hero art-hero）のすぐ下へ。何度かけても1つ"""
    page = re.sub(re.escape(S) + r".*?" + re.escape(E) + r"\n?", "", page, flags=re.S)
    mark = "<!--SCJ-HERE-->"
    if mark in page:
        out = page.replace(mark, block() + "\n", 1)
    else:
        m = re.search(r'<div class="art-text">.*?</div>\s*</div>\n?', page, re.S)
        if not m:
            raise SystemExit("jikkyo: 入れる所が無い")
        out = page[:m.end()] + block() + "\n" + page[m.end():]
    feed = f'<link rel="alternate" type="application/rss+xml" title="スクランブル発進の実況タイムライン" href="{DOMAIN}/jikkyo/feed.xml">'
    if feed not in out:
        out = out.replace("</head>", feed + "\n</head>", 1)
    return out

def feed():
    it = []
    for n, i in enumerate(ITEMS[:20]):
        head, x, _, _ = row_text(i)
        t = datetime.datetime.fromisoformat(i["date"] + "T00:00:00+09:00")
        it.append(f"<item><title>{esc(jd(i['date']) + '公表 ' + head)}</title><link>{DOMAIN}/#scj-{i['date']}-{n}</link><guid isPermaLink=\"false\">{esc(i['url'])}</guid>"
                  f"<pubDate>{t.strftime('%a, %d %b %Y %H:%M:%S +0900')}</pubDate><description>{esc(x)}</description></item>")
    os.makedirs(os.path.join(ROOT, "jikkyo"), exist_ok=True)
    open(os.path.join(ROOT, "jikkyo", "feed.xml"), "w", encoding="utf-8", newline="\n").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>スクランブル発進の実況タイムライン｜スクランブル.com</title>'
        f'<link>{DOMAIN}/</link><description>統合幕僚監部の緊急発進の公表ごとに1行</description><language>ja</language>' + "".join(it) + "</channel></rss>\n")

if __name__ == "__main__":
    f = sys.argv[1]
    s = open(f, encoding="utf-8", newline="").read()
    open(f, "w", encoding="utf-8", newline="").write(inject(s))
    feed()
    print("jikkyo OK", len(ITEMS), "件")
