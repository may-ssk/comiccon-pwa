TOKYO COMIC CON 2026 PERSONAL MAP — PWA PROTOTYPE

This folder contains a mobile-first personal map PWA. The current public GitHub Pages URL may still serve an older commit; push local changes to publish this update.

CURRENT FEATURES
- Main venue map with tappable Artist Alley and general-booth areas; supports button zoom and two-finger pinch zoom on touchscreens.
- General booth pins: 74 E-number, 12 P-number, 22 R-number and 28 T-number positions (136 total).
- Artist Alley detailed map with booth pins for AA-001 through AA-170 (170/170 coordinate labels registered). The supplied map orientation is preserved. Pins are approximate label-centered tap targets, not polygon hit areas.
- Tapping an Artist Alley booth opens every assigned artist with official thumbnails; tapping an artist opens the CSV description, official image, official profile additions when distinct, and official website/SNS link.
- General booth details are read-only and show the booth number, vendor information where verified, source, location basis, and relevant official page. The venue-map image is not repeated inside booth details. T-number food booths use vendor names, official menu summaries, and images from the official food page.
- Searchable booth and artist lists, favorites, and two priority levels: MUST GO / INTERESTED. Favorites are grouped by priority, then sorted by booth number for quick event-day scanning.
- General-map booth pins retain compact labels but have expanded invisible touch targets for easier tapping on phones.
- Artist attendance and booth assignment can be edited separately for Dec 11, 12 and 13.
- General booth records include the user-provided E/P/R directory transcription. T-00 through T-25 include the vendor information listed on the official food page (2026); official vendor images are shown where provided. T-26/T-27 remain without vendor assignments because the official page does not list them.
- E-38 intentionally displays both “Back to the Future POP UP SHOP” and “ワイルド・スピード POP UP SHOP”; the user confirmed that the two names should be listed together.
- P-08 Ubisoft booth details were supplemented from the exhibitor’s official Dec 7, 2026 announcement: Hall 4/5, Just Dance: Best Hits and Rayman Legends Retold trials, and attendee promotions. The P-08 map pin remains screenshot-derived approximate placement.
- The unnumbered vendor 株式会社レッグス is retained in a separate “booth number not listed” section.
- LocalStorage persistence and JSON backup/restore.
- Service-worker caching for offline use after the first successful HTTPS load, including the food directory and previously opened official food images. The official profile index is cached; official image files are cached as viewed, up to 80 images, so only previously opened images are available offline.

DATA PROVENANCE AND LIMITATIONS
- E/P/R booth names and descriptions are transcribed from a list supplied by the user on 2026-12-08. Except for separately cited verified records such as P-08, E-46, E-47 and E-38, they have not been independently re-verified against the live official site in this build. General booth details are read-only in the current interface.
- E/T map positions are based on number labels on the official venue map. P/R map positions are approximate placements interpreted from screenshots supplied by the user. These sources have different precision; the app labels this distinction.
- The Artist Alley directory contains 234 named entries transcribed from the user-provided CSV based on the official Artist Alley page (https://tokyocomiccon.jp/artist_alley). Two footer rows without artist names were excluded. The CSV remains authoritative for names, booth numbers, descriptions and day-by-day attendance. The official media index is matched against the CSV by artist name and booth; it contains official images, distinct official profile text and SNS links. 233 artists have an individual official image; the remaining entry has only the shared placeholder image, which is omitted. Attendance absent from the CSV remains “unconfirmed”. The two rows whose booth field says “記載なし” are shown without a booth assignment.
- Artist Alley pin locations are approximate centers of detected booth labels; they are not exact booth polygons.
- A user-provided Artist Alley map dated 2026-12-09 was reviewed as a reference (not an official-site source). Spot checks confirm that AA-004 (Ellery Santos), AA-009 (Saowee) and AA-130 (青木翔吾) match the CSV. The circled AA-126 label reads Illico Ogura in this map while the source CSV says mico ogura; the CSV remains canonical, so the artist record is unchanged pending confirmation.

- Some E-number booths are listed but do not yet have individual map pins where a reliable coordinate was not available.
- Local browser operation was checked for E-38 and AA-045, including images and all 11 artists at AA-045. Pixel real-device verification and publication of this local update are still pending.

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

- Artist Alley and general exhibitor details are read-only in the detail dialogs; favorites and daily artist participation/booth edits remain available.


Artist Alley directory update (2026-12-08): 234 named rows imported from the user-provided CSV transcribed from https://tokyocomiccon.jp/artist_alley. Two footer rows without artist names were excluded. The literal booth value “記載なし” is represented as unassigned in the app. Attendance is not present in the CSV and remains unconfirmed except the separately confirmed Sunday-only notice for だんちゃお. Existing priority marks are retained for matched artist IDs; outdated seeded entries absent from the supplied directory are removed, while user-added custom artists are retained.


出展キャンセル更新（2026-12-10）
- ユーザー提供情報に基づき、Daniele Di Nicuolo、Simone Di Meo、Ace Continuado、Francesco TomaselliをArtist Alley名簿から除外。ローカル保存済みデータからも除外されます。
- AA-128にはCarola Borelliが残ります。AA-099は出展者名未登録の空表示になります。
- 元のCSVは提供データの記録として保持し、アプリ用名簿JSONには除外履歴を記録しています。
