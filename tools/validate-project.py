#!/usr/bin/env python3
"""Static integrity checks for the Tokyo Comic Con 2026 personal-map PWA."""
from __future__ import annotations
import json, re, sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
checks: list[str] = []

def require(condition: bool, message: str) -> None:
    (checks if condition else errors).append(message)

for name in ("index.html", "styles.css", "app.js", "manifest.webmanifest", "sw.js"):
    require((ROOT / name).is_file(), f"required file: {name}")

html = (ROOT / "index.html").read_text(encoding="utf-8")
class HtmlStructure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids: list[str] = []
        self.buttons: list[tuple[str, str]] = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "button":
            self.buttons.append((attrs.get("id", "(no id)"), attrs.get("type", "")))

structure = HtmlStructure()
structure.feed(html)
id_counts = Counter(structure.ids)
require(not [key for key, count in id_counts.items() if count > 1], "HTML element IDs are unique")
require(len(structure.ids) >= 50, "HTML contains expected application controls")
for asset in re.findall(r'(?:src|href)=["\']([^"\']+)["\']', html):
    if asset.startswith(("http://", "https://", "#", "data:", "mailto:")):
        continue
    path = asset.split("?", 1)[0].split("#", 1)[0]
    if path:
        require((ROOT / path).is_file(), f"HTML asset exists: {path}")

manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
require(bool(manifest.get("name")) and bool(manifest.get("start_url")), "manifest has name and start_url")
for icon in manifest.get("icons", []):
    src = icon.get("src", "")
    require(bool(src) and (ROOT / src.lstrip("./")).is_file(), f"manifest icon exists: {src}")

coords = json.loads((ROOT / "assets/aa-label-coordinates.json").read_text(encoding="utf-8"))
require(isinstance(coords, dict), "AA coordinate data is an object")
for key, raw_points in coords.items():
    try:
        n = int(key)
        points = raw_points if isinstance(raw_points, list) else [raw_points]
        require(1 <= n <= 170, f"AA coordinate key in range: {key}")
        require(bool(points), f"AA-{n:03d} has at least one map position")
        for point in points:
            x = float(point["x"]); y = float(point["y"])
            require(0 <= x <= 1536 and 0 <= y <= 680, f"AA-{n:03d} coordinate within source image")
    except (ValueError, TypeError, KeyError):
        errors.append(f"invalid AA coordinate entry: {key}")
require(len(coords) == len(set(coords)), "AA coordinate keys are unique")

general_path = ROOT / "assets/general-booth-coordinates.json"
if general_path.is_file():
    try:
        general = json.loads(general_path.read_text(encoding="utf-8"))
        require(isinstance(general, dict), "general booth coordinates are an object")
        for booth, point in general.items():
            require(bool(re.fullmatch(r"(?:E-\d{2}|P-\d{2}|T-\d{2}|R-\d{2})", booth)), f"general booth key format: {booth}")
            require(0 <= float(point["x"]) <= 2453 and 0 <= float(point["y"]) <= 1779, f"{booth} coordinate within venue map")
        require(sum(k.startswith("E-") for k in general) >= 50, "general booth map has substantial E-number coverage")
        require(sum(k.startswith("P-") for k in general) == 12, "all P-number locations are registered")
        require(sum(k.startswith("R-") for k in general) == 22, "all R-number locations are registered")
        require(sum(k.startswith("T-") for k in general) == 28, "all T-number locations are registered")
        require(all(general[k].get("source", "").startswith("user-supplied-app-screenshot") for k in general if k.startswith("P-")), "P-number coordinate provenance is recorded")
        require(all(general[k].get("source", "").startswith("user-supplied venue-map screenshot") for k in general if k.startswith("R-")), "R-number coordinate provenance is recorded")
        require(all(general[k].get("source", "").startswith("official") for k in general if k.startswith(("E-", "T-"))), "E/T coordinate provenance is recorded")
    except (ValueError, TypeError, KeyError) as exc:
        errors.append(f"invalid general booth coordinates: {exc}")
else:
    errors.append("general booth coordinate file exists")

directory = json.loads((ROOT / "assets/booth-directory.json").read_text(encoding="utf-8"))
rows = directory.get("exhibitor", [])
e38 = next((row for row in rows if row and row[0] == "E-38"), None)
require(bool(e38) and "Back to the Future POP UP SHOP" in e38[1] and "ワイルド・スピード POP UP SHOP" in e38[1] and "ユーザー確認済み" in e38[2], "E-38 confirmed dual listing is preserved")
require(any(len(row) >= 2 and row[0] == "" and row[1] == "株式会社レッグス" for row in rows), "unnumbered vendor source entry is retained")
retail_rows = directory.get("retail", [])
require(len(rows) == 94, "94 user-transcribed exhibitor/program rows are retained")
require(len(retail_rows) == 24, "24 user-transcribed retail rows are retained")
require(sum(1 for row in rows if row and row[0].startswith("P-")) == 12, "all 12 P-number directory rows are retained")
require(sum(1 for row in retail_rows if row and row[0].startswith("R-")) == 22, "all 22 R-number directory rows are retained")
# Cross-check every numbered user-supplied directory entry against the app's
# generated booth list, and verify the cross-listed shops are not duplicated.
numbered_directory_ids = {row[0] for group in (rows, retail_rows) for row in group if row and row[0]}
require(all(re.fullmatch(r"(?:E|P|R)-\d{2}", booth) for booth in numbered_directory_ids), "all directory booth IDs use supported E/P/R formats")
require(len(numbered_directory_ids) == len([row for group in (rows, retail_rows) for row in group if row and row[0]]), "cross-listed booth IDs are unique across source lists")
require({"E-25", "E-46"}.issubset(numbered_directory_ids), "cross-listed E-25 and E-46 remain in the directory")
require(sum(1 for row in retail_rows if row and row[0] in {"E-25", "E-46"}) == 2, "E-25 and E-46 retail cross-listings are preserved")
require(all(isinstance(row[2], str) for group in (rows, retail_rows) for row in group if len(row) > 2), "directory descriptions/notes remain text")

js = (ROOT / "app.js").read_text(encoding="utf-8")
sw = (ROOT / "sw.js").read_text(encoding="utf-8")
match = re.search(r"const CACHE='([^']+)'", sw)
require(bool(match), "service worker cache version is declared")
if match:
    require(bool(match.group(1)), "service worker cache token is non-empty")
for asset in re.findall(r"'\./(assets/[^']+)'", sw):
    require((ROOT / asset).is_file(), f"service worker asset exists: {asset}")
require("beforeinstallprompt" in js, "PWA install prompt handler exists")
require("localStorage" in js, "local persistence exists")
require("schemaVersion" in js, "JSON backup schema marker exists")
require("f.size>5*1024*1024" in js, "backup import enforces a file-size limit")
require("importedIds.has(a.id)" in js, "backup import rejects duplicate artist IDs")
require("if(!save()){state=previousState" in js, "backup import rolls back if local storage fails")
require("URL.revokeObjectURL" in js, "backup export releases its temporary object URL")
require("ユーザー提供の参考マップ由来の概略位置" in js, "booth details distinguish screenshot-derived map locations")
require("公式会場フロアマップ上の番号ラベル付近" in js, "booth details distinguish official map label locations")
require("function setVenueScale(value)" in js, "venue map zoom control implementation exists")
require("参加 ${countByStatus.yes}名 ・ 未確認 ${countByStatus.unknown}名 ・ 不参加 ${countByStatus.no}名" in js, "Artist Alley booth dialog summarizes day-specific attendance")
require("statusOrder={yes:0,unknown:1,no:2}" in js and "全員を表示しています" in js, "Artist Alley booth dialog groups attendance states without hiding exhibitors")
require('id="artistCount"' in html and 'id="aaCount"' in html, "artist lists expose live result counts")
require("提供CSV：234名" in js and "検索結果" in js, "artist counts identify the user-provided CSV roster")
require("ユーザー提供CSVの掲載内容です" in js and "11月18日時点の提供画像" not in js, "Artist Alley booth details describe the current CSV provenance, not the obsolete partial map")
artist_data=json.loads((ROOT/"assets/artist-directory.json").read_text(encoding="utf-8"))
artist_rows=artist_data.get("artists", [])
require(artist_data.get("rowCount")==234 and len(artist_rows)==234, "artist CSV import contains 234 named records")
require(len({a.get("id") for a in artist_rows})==234, "artist IDs are unique")
require(all(a.get("name") and a.get("description") is not None for a in artist_rows), "artist names and descriptions are retained")
require(all(not a.get("booth") or re.fullmatch(r"AA-(?:00[1-9]|0[1-9]\d|1[0-6]\d|170)", a["booth"]) for a in artist_rows), "artist booth values use supported AA identifiers or remain unassigned")
require((ROOT/"assets/artist-directory-source.csv").exists(), "original user-provided artist CSV is retained")
# Verify the imported roster against the exact attached CSV, not just row counts.
import csv
with (ROOT/"assets/artist-directory-source.csv").open(encoding="utf-8-sig", newline="") as f:
    source_csv = list(csv.DictReader(f))
source_named = [r for r in source_csv if (r.get("出展者名") or "").strip()]
imported_by_name = {a["name"]: a for a in artist_rows}
require(len(source_csv) == 236 and len(source_named) == 234, "artist CSV has 236 data rows and 234 named records")
require(set(imported_by_name) == {r["出展者名"].strip() for r in source_named}, "every named CSV artist is imported exactly once")
require(all(imported_by_name[r["出展者名"].strip()].get("description", "") == (r.get("説明文") or "").strip() for r in source_named), "artist descriptions match the supplied CSV")
require(all(imported_by_name[r["出展者名"].strip()].get("booth", "") == ("" if (r.get("ブース番号") or "").strip() == "記載なし" else (r.get("ブース番号") or "").strip()) for r in source_named), "artist booth assignments match the supplied CSV, with 記載なし left unassigned")
require(sum(1 for r in source_named if (r.get("ブース番号") or "").strip() == "記載なし") == 2, "two artists marked 記載なし remain without booth assignments")
require("artist-directory.json" in sw and "artist-directory-source.csv" in sw, "artist directory assets are cached for offline use")
official_media = json.loads((ROOT / "assets/artist-official-media.json").read_text(encoding="utf-8"))
require(official_media.get("count") == 234 and len(official_media.get("artists", [])) == 234, "official artist media index has one record per CSV artist")
require(sum(bool(a.get("officialImage")) for a in official_media["artists"]) == 233, "official media index omits the shared dummy image")
require("artist-official-media.json" in sw and "OFFICIAL_MEDIA_CACHE" in sw, "official media index and visited artist images are available offline")
require("tokyocomiccon.jp/artist_alley" in js and "artist-official-media.json" in js, "Artist Alley detail links and profile data use the official source")
require("12/11(金) 11:00〜19:00" in js and "12/12(土) 10:00〜19:00" in js and "12/13(日) 10:00〜18:00" in js, "official daily opening hours are displayed for the selected date")
require('id="eventHours"' in html and "event-hours" in (ROOT / "styles.css").read_text(encoding="utf-8"), "event hours have a dedicated accessible display")
require("fb.sort(([a,av],[b,bv])" in js and "fq.sort((a,b)" in js, "favorites sort by priority and booth number")
require("general-booth-pin::after" in (ROOT / "styles.css").read_text(encoding="utf-8"), "general map pins have expanded touch targets")
require('aria-label="マップの凡例"' in html and "map-key-pin must" in html and "map-key-pin want" in html, "general map legend explains priority colors")
require("優先度：" in js and "未設定" in js[js.find("function renderGeneralMap"):js.find("let venueScale")], "general map pins expose priority through accessible labels")
require("venueZoomIn" in html and "venueZoomOut" in html and "venueZoomReset" in html, "venue map zoom controls are present")
require("P / R / T番号" in html, "booth search placeholder includes all general booth categories")
require("Object.keys(boothDirectoryDefaults)" in js, "all supplied numbered booth records feed the searchable booth list")
require("structuredClone(mergedBoothDefaults)" in js, "new directory defaults are retained during startup migration")
require("id=\"generalBoothName\"" not in js and "id=\"generalBoothNote\"" not in js, "general booth descriptions are displayed without edit controls")
require("structuredClone(mergedBoothDefaults)" in js[js.find("async function"):] if "async function" in js else "generalBoothInfo=structuredClone(mergedBoothDefaults)" in js, "backup restore starts from current booth defaults")
require("boothFavorites" in js and "data-booth-fav" in js, "booth-level priority and favorite controls are implemented")
require("data-fav" in js and "data-focus-booth" in js, "artist favorites and map navigation are implemented")
require("booths" in js and "unknown" in js and "yes" in js and "no" in js, "day-specific attendance states are represented")
require("data-general-map-booth" in js and "focusGeneralBooth" in js, "general booth map pins and list-to-map navigation are implemented")
require("tcc-map-v" in sw, "offline cache uses a versioned cache key")
require("navigator.serviceWorker.ready" in js, "offline-ready status waits for service-worker activation")
require("オフライン用ファイルの準備が完了しました" in js, "offline-ready status is communicated to the user")
require("else if(offlineCacheReady)" in js, "connection status preserves offline-cache readiness after initial status refresh")
require("offlineCacheFailed" in js and "準備に失敗しました" in js, "offline-cache failure remains visible in connection status")
require("E-38 intentionally displays both" in (ROOT / "README.txt").read_text(encoding="utf-8"), "README records confirmed E-38 dual listing")
require("P-08" in js and "2026-12-07の出展社公式発表" in js and "P-08" in (ROOT / "README.txt").read_text(encoding="utf-8"), "P-08 Ubisoft details include the Dec 7 official verification")
require("HTTPS host is required" in (ROOT / "README.txt").read_text(encoding="utf-8"), "README explains HTTPS deployment requirement")
# The general map must contain all P/R/T positions confirmed from the user's screenshots,
# alongside the E positions that have grounded coordinates.
require(len(general) == 136, "136 general map positions are registered")
require(sum(k.startswith("E-") for k in general) == 74, "74 E-number map positions are registered")
require(sum(k.startswith("P-") for k in general) == 12, "12 P-number map positions are registered")
require(sum(k.startswith("R-") for k in general) == 22, "22 R-number map positions are registered")
require(sum(k.startswith("T-") for k in general) == 28, "28 T-number map positions are registered")
# Static HTML IDs referenced directly by app.js must exist. Dynamic dialog-only IDs are excluded.
html_ids = set(re.findall(r'\bid="([^"]+)"', html))
static_ids = set(re.findall(r"\$\(['\"]#([A-Za-z][\w-]*)['\"]\)", js))
dynamic_dialog_ids = {"boothNewArtistName", "boothNewArtistNote", "generalBoothName", "generalBoothNote"}
require(not (static_ids - html_ids - dynamic_dialog_ids), "all static JavaScript element selectors have matching HTML IDs")

for item in checks:
    print(f"PASS {item}")
for item in errors:
    print(f"FAIL {item}", file=sys.stderr)
print(f"\n{len(checks)} checks passed; {len(errors)} failed; AA map coordinates {len(coords)}/170")
sys.exit(1 if errors else 0)
