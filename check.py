# events.json の点検： python3 check.py
import json, re, sys, datetime
STATIONS = {"ナゴヤドーム前矢田","名城公園","笠寺","金城ふ頭","ささしまライブ","名古屋港","長島温泉","栄","豊田市","犬山","東山公園","県営名古屋空港","瑞穂運動場東","久屋大通","鶴舞","吹上","熱田神宮西","名古屋城","金山","大高","東谷山フルーツパーク","小牧"}
d = json.load(open("events.json", encoding="utf-8")); bad = []
day = lambda s: datetime.date.fromisoformat(s)
for i, e in enumerate(d["events"]):
    try:
        assert e["st"] in STATIONS, "駅名"
        a, b = day(e["from"]), day(e.get("to", e["from"])); assert a <= b, "日付の順"
        assert "time" not in e or re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", e["time"]), "時刻"
        assert "dow" not in e or e["dow"] in range(7), "曜日"
        [day(x) for x in e.get("except", [])]
        assert 3 < len(e["ja"]) <= 40, "日本語の長さ"; assert 3 < len(e["en"]) <= 70, "英語の長さ"
        assert e["src"].startswith("https://"), "出典"
        assert not re.search(r"[<>]", e["ja"] + e["en"]), "記号"
    except (AssertionError, KeyError, ValueError) as x: bad.append((i, e.get("ja"), repr(x)))
day(d["updated"]); print(len(d["events"]), "件", "問題:", bad); sys.exit(bool(bad))
