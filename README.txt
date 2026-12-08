TOKYO COMIC CON 2026 PERSONAL MAP — PWA PROTOTYPE

This folder contains a mobile-first personal map app. It is a prototype and is not yet deployed to a public HTTPS address.

CURRENT FEATURES
- Main venue map with tappable Artist Alley and general-booth areas; supports button zoom and two-finger pinch zoom on touchscreens.
- General booth pins: 74 E-number, 12 P-number, 22 R-number and 28 T-number positions (136 total).
- Artist Alley detailed map with booth pins for AA-001 through AA-170 (170/170 coordinate labels registered). The supplied map orientation is preserved. Pins are approximate label-centered tap targets, not polygon hit areas.
- Searchable booth and artist lists, favorites, and two priority levels: MUST GO / INTERESTED. Favorites are grouped by priority, then sorted by booth number for quick event-day scanning.
- General-map booth pins retain compact labels but have expanded invisible touch targets for easier tapping on phones.
- Artist attendance and booth assignment can be edited separately for Dec 11, 12 and 13.
- General booth records include the user-provided E/P/R directory transcription. T numbers are identified as the food area; vendor names were not supplied for T booths.
- E-38 intentionally displays both “Back to the Future POP UP SHOP” and “ワイルド・スピード POP UP SHOP”; the user confirmed that the two names should be listed together.
- P-08 Ubisoft booth details were supplemented from the exhibitor’s official Dec 7, 2026 announcement: Hall 4/5, Just Dance: Best Hits and Rayman Legends Retold trials, and attendee promotions. The P-08 map pin remains screenshot-derived approximate placement.
- The unnumbered vendor 株式会社レッグス is retained in a separate “booth number not listed” section.
- LocalStorage persistence and JSON backup/restore.
- Service-worker caching for offline use after the first successful HTTPS load. The app reports when the service worker is ready.

DATA PROVENANCE AND LIMITATIONS
- E/P/R booth names and descriptions are transcribed from a list supplied by the user on 2026-12-08. Except for separately cited verified records such as P-08, E-46 and E-47, they have not been independently re-verified against the live official site in this build.
- E/T map positions are based on number labels on the official venue map. P/R map positions are approximate placements interpreted from screenshots supplied by the user. These sources have different precision; the app labels this distinction.
- The Artist Alley directory contains 234 named entries transcribed from the user-provided CSV based on the official Artist Alley page (https://tokyocomiccon.jp/artist_alley). Two footer rows without artist names were excluded. The CSV provides names, booth numbers and descriptions, but not day-by-day attendance. Attendance therefore remains “unconfirmed” unless separately confirmed. The two rows whose booth field says “記載なし” are shown without a booth assignment.
- Artist Alley pin locations are approximate centers of detected booth labels; they are not exact booth polygons.
- Some E-number booths are listed but do not yet have individual map pins where a reliable coordinate was not available.
- No public deployment or real-device end-to-end test has been completed. Static validation does not guarantee every interaction works on a Pixel.

LOCAL PREVIEW
Run from this directory:
  python3 -m http.server 8000
Then open:
  http://localhost:8000

PIXEL / PWA INSTALLATION
A public HTTPS host is required for the installable PWA and service-worker offline caching. After deployment, open the HTTPS URL in Chrome on Pixel and use Chrome’s menu to install the app / add it to the home screen. The ZIP alone is not installable as a PWA.

BACKUP
Open 編集 > データをバックアップ（JSON） to export the current device data. Keep the JSON somewhere safe. Import replaces the current local artist and preference data after confirmation.

更新（2026-12-08）
- Artist Alleyのブース詳細では、選択日の参加・未確認・不参加人数を表示し、全出展者を参加状況順に並べて確認できます。
- 会場マップに優先度・選択中ピンの凡例を追加し、ブースピンの読み上げラベルにも優先度を含めました。

- General booth names and notes that the user intentionally clears remain cleared after app restart; blank overrides are no longer silently replaced by defaults.


Artist Alley directory update (2026-12-08): 234 named rows imported from the user-provided CSV transcribed from https://tokyocomiccon.jp/artist_alley. Two footer rows without artist names were excluded. The literal booth value “記載なし” is represented as unassigned in the app. Attendance is not present in the CSV and remains unconfirmed except the separately confirmed Sunday-only notice for だんちゃお. Existing priority marks are retained for matched artist IDs; outdated seeded entries absent from the supplied directory are removed, while user-added custom artists are retained.
