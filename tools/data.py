# 統合幕僚監部の報道発表資料（緊急発進実施状況）から書き写した数字。出典URLは SOURCES。
# 年度は4月〜翌3月。2026年度は速報値（月間緊急発進状況 2026年10月31日現在）。

# 年度: (合計, 北空, 中空, 西空, 南西空)
YEARS = {
    2015: (873, 205, 50, 87, 531),
    2016: (1168, 265, 34, 66, 803),
    2017: (904, 330, 56, 41, 477),
    2018: (999, 277, 52, 74, 596),
    2019: (947, 198, 35, 133, 581),
    2020: (725, 206, 36, 79, 404),
    2021: (1004, 217, 31, 104, 652),
    2022: (778, 116, 32, 115, 515),
    2023: (669, 112, 46, 110, 401),
    2024: (704, 152, 39, 102, 411),
    2025: (595, 165, 36, 46, 348),
}
# 年度: (中国, ロシア, 台湾, 北朝鮮, その他)  ※国・地域は推定を含む
COUNTRY = {
    2020: (458, 258, 0, 0, 9),
    2021: (722, 266, 3, 0, 13),
    2022: (575, 150, 0, 0, 53),
    2023: (479, 174, 1, 2, 13),
    2024: (464, 237, 0, 0, 3),
    2025: (366, 214, 2, 0, 13),
}
MONTHS = ["4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月", "1月", "2月", "3月"]
# 2025年度（確定前の速報値として公表されたもの。年度合計595回）
M2025 = {
    "合計": [66, 43, 48, 37, 27, 44, 71, 33, 79, 41, 54, 52],
    "北空": [17, 1, 9, 9, 7, 10, 37, 5, 6, 18, 22, 24],
    "中空": [3, 0, 1, 1, 2, 2, 4, 0, 8, 6, 4, 5],
    "西空": [5, 1, 2, 2, 1, 3, 8, 6, 11, 2, 2, 3],
    "南西空": [41, 41, 36, 25, 17, 29, 22, 22, 54, 15, 26, 20],
    "中国": [43, 42, 37, 25, 17, 34, 25, 28, 53, 15, 26, 21],
    "ロシア": [22, 1, 9, 10, 9, 8, 43, 5, 23, 26, 27, 31],
}
# 2026年度（速報値）。tools/m2026.json は tools/update_monthly.py が統合幕僚監部の月間資料から自動で書き換える
import json as _json, os as _os
_J = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "m2026.json"), encoding="utf-8"))
M2026 = _J["months"]
_y, _m, _d = (int(x) for x in _J["asof"].split("-"))
_py, _pm, _pd = (int(x) for x in _J["published"].split("-"))
M2026_ASOF = f"{_y}年{_m}月{_d}日現在（{_py}年{_pm}月{_pd}日公表）"
M2026_ASOF_DATE = _J["asof"]

KOMATSU_RUNWAY = (2700, 45)
KOMATSU_SCRAMBLE_MILESTONE = 3000
KOMATSU_FIRST_F35A = 3
KOMATSU_PASSENGERS_2024 = (1264306, 212050)
TERRITORIAL_SEA_NM = 12

SOURCES = {
    "adiz_whitepaper": ("防衛省「2022年版 防衛白書」日本と周辺国・地域の防空識別圏（図表）", "https://www.mod.go.jp/j/publication/wp/wp2022/pdf/R04030101.pdf"),
    "adiz_shugiin": ("衆議院 安全保障委員会（2013年12月6日）", "https://www.shugiin.go.jp/internet/itdb_kaigirokua.nsf/html/kaigirokua/001518520131206003.htm"),
    "adiz_sangiin": ("参議院 外交防衛委員会（2014年4月22日）", "https://kokkai.ndl.go.jp/simple/detail?minId=118613950X01320140422&spkNum=231"),
    "adiz_ogasawara": ("航空自衛隊 航空幕僚長記者会見（2026年2月10日）", "https://www.mod.go.jp/asdf/news/20260212.pdf"),
    "adiz_airspace": ("航空自衛隊「航空自衛隊が守る領域」", "https://www.mod.go.jp/asdf/about/role/role02/index.html"),
    "adiz_fir": ("国土交通省「職員インタビュー 航空局」飛行情報区", "https://www.mlit.go.jp/Road25/interview_field/koku/index.html"),
    "adiz_territorial_sea": ("海上保安庁 海洋情報部「領海等に関する用語」", "https://www1.kaiho.mlit.go.jp/ryokai/yougo.html"),
    "adiz_mofa": ("外務省「中国国防部による『東シナ海防空識別区』の発表について」（2013年11月24日）", "https://www.mofa.go.jp/mofaj/press/page4_000293.html"),
    "komatsu_base": ("航空自衛隊 小松基地「基地紹介」", "https://www.mod.go.jp/asdf/komatsu/1/third/12.html"),
    "komatsu_units": ("航空自衛隊 小松基地「所在部隊」", "https://www.mod.go.jp/asdf/komatsu/1/third/13.html"),
    "komatsu_flight": ("航空自衛隊 小松基地「飛行群」", "https://www.mod.go.jp/asdf/komatsu/1/third/fourth/131.html"),
    "komatsu_maintenance": ("航空自衛隊 小松基地「整備補給群」", "https://www.mod.go.jp/asdf/komatsu/1/third/fourth/135.html"),
    "komatsu_atc": ("航空自衛隊 航空保安管制群「小松管制隊」", "https://www.mod.go.jp/asdf/atcg/equipment/butai/komatsu/"),
    "komatsu_airport": ("国土交通省 航空局「共用空港・小松飛行場」空港概況・沿革・輸送実績", "https://www.mlit.go.jp/koku/content/002021267.pdf"),
    "komatsu_f35": ("近畿中部防衛局「航空自衛隊小松基地へのF-35Aの配備」", "https://www.mod.go.jp/rdb/kinchu/pr/promotion/outline/kinchu/pdf/kinki-chubu_095.pdf"),
    "komatsu_history": ("近畿中部防衛局 第25回防衛セミナー議事録", "https://www.mod.go.jp/rdb/kinchu/pr/seminar/pdf/seminar25_minute.pdf"),
    "komatsu_support": ("航空自衛隊「航空支援集団の役割」", "https://www.mod.go.jp/asdf/asc/about/task/index.html"),
    "komatsu_cadf": ("航空自衛隊 中部航空方面隊「部隊紹介」", "https://www.mod.go.jp/asdf/cadf/butai_shoukai/index2.html"),
    "mlatest": (_J["source_title"], _J["source_url"]),
    "h2026": ("統合幕僚監部「2026年度上半期までの緊急発進実施状況について」（2026年10月16日）", "https://www.mod.go.jp/js/pdf/2026/p20261016_07.pdf"),
    "y2025": ("統合幕僚監部「2025年度（令和7年度）緊急発進実施状況について」（2026年4月17日）", "https://www.mod.go.jp/js/pdf/2026/p20260417_03.pdf"),
    "m2025": ("統合幕僚監部「月間緊急発進状況（2026年3月31日現在）」", "https://www.mod.go.jp/js/pdf/2026/p20260417_02.pdf"),
    "y2024": ("統合幕僚監部「2024年度（令和6年度）緊急発進実施状況について」（2025年4月10日）", "https://www.mod.go.jp/js/pdf/2025/p20250410_02.pdf"),
    "y2021": ("統合幕僚監部「2021年度（令和3年度）緊急発進実施状況について」（2022年4月15日）", "https://www.mod.go.jp/js/pdf/2022/p20220415_02.pdf"),
    "y2020": ("統合幕僚監部「2020年度の緊急発進実施状況について」（2021年4月9日）", "https://www.mod.go.jp/js/pdf/2021/p20210409_01.pdf"),
    "y2019": ("統合幕僚監部「令和元年度の緊急発進実施状況について」（2020年4月9日）", "https://www.mod.go.jp/js/pdf/2020/p20200409_01.pdf"),
    "y2018": ("統合幕僚監部「平成30年度の緊急発進実施状況について」（2019年4月12日）", "https://www.mod.go.jp/js/pdf/2019/p20190412_01.pdf"),
    "y2017": ("統合幕僚監部「平成29年度の緊急発進実施状況について」（2018年4月13日）", "https://www.mod.go.jp/js/pdf/2018/p20180413_05.pdf"),
    "q2017": ("統合幕僚監部「平成29年度3四半期までの緊急発進実施状況について」（2018年1月19日）", "https://www.mod.go.jp/js/pdf/2018/p20180119_01.pdf"),
    "y2016": ("統合幕僚監部「平成28年度の緊急発進実施状況について」（2017年4月13日）", "https://www.mod.go.jp/js/pdf/2017/p20170413_01.pdf"),
    "y2015": ("統合幕僚監部「平成27年度の緊急発進実施状況について」（2016年4月22日）", "https://www.mod.go.jp/js/pdf/2016/p20160422_01.pdf"),
    "y2023": ("統合幕僚監部「2023年度（令和5年度）緊急発進実施状況について」（2024年4月19日）", "https://www.mod.go.jp/js/pdf/2024/p20240419_05.pdf"),
    "wp2024": ("防衛省「令和6年版 防衛白書」領空侵犯に備えた警戒と緊急発進", "https://www.mod.go.jp/j/press/wp/wp2024/html/n310302000.html"),
    "wp2023": ("防衛省「令和5年版 防衛白書」領空侵犯に備えた警戒と緊急発進", "https://www.mod.go.jp/j/press/wp/wp2023/html/n310302000.html"),
    "wp2018": ("防衛省「平成30年版 防衛白書」わが国周辺海空域における警戒監視", "https://www.mod.go.jp/j/publication/wp/wp2018/pdf/30000032.pdf"),
    "egov": ("e-Gov法令検索「自衛隊法」（昭和29年法律第165号）", "https://laws.e-gov.go.jp/law/329AC0000000165"),
    "cas": ("内閣官房 領土・主権対策企画調整室「防衛省の取組」", "https://www.cas.go.jp/jp/ryodo/torikumi/mod.html"),
    "naha": ("航空自衛隊 那覇基地「那覇基地紹介」", "https://www.mod.go.jp/asdf/naha/naha/base/"),
    "swadf": ("航空自衛隊 南西航空方面隊「部隊紹介」", "https://www.mod.go.jp/asdf/swadf/second/third/butai.html"),
    "mlit2020": ("国土交通省「那覇空港滑走路増設事業の供用について」（2019年11月26日）", "https://www.mlit.go.jp/report/press/kouku06_hh_000028.html"),
    "mlit2020pdf": ("国土交通省 航空局「那覇空港滑走路増設事業の供用について」資料（PDF）", "https://www.mlit.go.jp/report/press/content/001317766.pdf"),
    "nahakitei": ("国土交通省大阪航空局「那覇空港供用規程」", "https://www.cab.mlit.go.jp/wcab/file/nahar3.3.25.pdf"),
    "icao_convention": ("国際民間航空機関（ICAO）「国際民間航空条約」Doc 7300（第9版）", "https://www.icao.int/sites/default/files/2024-12/7300_cons.pdf"),
    "egov_territorial": ("e-Gov法令検索「領海及び接続水域に関する法律」（昭和52年法律第30号）", "https://laws.e-gov.go.jp/law/352AC0000000030"),
    "egov_aviation": ("e-Gov法令検索「航空法」（昭和27年法律第231号）", "https://laws.e-gov.go.jp/law/327AC0000000231"),
    "js": ("統合幕僚監部 報道発表資料", "https://www.mod.go.jp/js/"),
}

# ちんあなごチャンネルで女将さんが配信した那覇空港ライブ（アーカイブ）。新しい順。
CHANNEL_URL = "https://www.youtube.com/channel/UC-iKt6xd8uD-8_kXRfPY7Jw"
CHANNEL_LIVE = "https://www.youtube.com/@chinanago/streams"
NAHA_LIVES = [
    ("at0oFt1fodo", "2025年12月14日", "美ら島エアフェスタ2025 当日のライブ。ブルーインパルスとF-15が沖縄の空を飛行"),
    ("cuuhr5BenTQ", "2025年12月13日", "美ら島エアフェスタ ブルーインパルス予行飛行の日の那覇基地・空港ライブ"),
    ("KnJMOtDBcVU", "2025年12月12日", "ブルーインパルスが沖縄に到着。那覇基地・空港ライブ、F-15も飛ぶ"),
    ("yWImwTV_wzc", "2025年12月11日", "ちんあなごも沖縄入り。那覇空港ライブ、F-15イーグルが飛ぶ"),
    ("onlnfBZ9TNA", "2025年12月11日", "ブルーインパルス到着前の那覇基地・空港ライブ"),
]
