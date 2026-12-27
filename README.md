# Edward Amirain

[简体中文 · 工作室介绍与项目合作](https://github.com/vayner0v/vayner0v/blob/main/README.zh-CN.md) · [繁體中文 · 工作室與報名表改版練習](https://github.com/vayner0v/vayner0v/blob/main/README.zh-Hant.md) · [日本語 · スタジオ紹介と実習](https://github.com/vayner0v/vayner0v/blob/main/README.ja.md) · [한국어 · 스튜디오 소개와 유지보수 인수인계](https://github.com/vayner0v/vayner0v/blob/main/README.ko.md) · [العربية · الاستوديو واختبار رقم الطلب](https://github.com/vayner0v/vayner0v/blob/main/README.ar.md)

[Português do Brasil · Estúdio e teste de migração de CNPJs](https://github.com/vayner0v/vayner0v/blob/main/README.pt-BR.md) · [Français · Le studio et ses outils pour comparer des offres](https://github.com/vayner0v/vayner0v/blob/main/README.fr.md) · [Español · El estudio y sus proyectos](https://github.com/vayner0v/vayner0v/blob/main/README.es.md) · [Deutsch · Studio und Projektbeispiel](https://github.com/vayner0v/vayner0v/blob/main/README.de.md) · [Italiano · Lo studio e una prova sulle liste d’attesa](https://github.com/vayner0v/vayner0v/blob/main/README.it.md) · [Türkçe · Stüdyo ve uygulama tesliminde tarih etiketleri](https://github.com/vayner0v/vayner0v/blob/main/README.tr.md)


Software & applied AI engineer. Founder of [Vaynerov Technologies](https://vaynerov.com), a software studio building mobile apps, SaaS platforms and applied AI products. I founded Vaynerov in January 2024.


My work spans product architecture, development and the engineering around AI: validating outputs, keeping business rules explicit and making useful interfaces. Read my [founder biography and selected engineering work](https://vaynerov.com/about#founder).


## Selected client work

[White Knight Auction](https://vaynerov.com/work/white-knight-auction) uses a platform Vaynerov Technologies designed, built and runs. A bidder can follow a lot from the catalog into the live sale, and the auctioneer and clerk work from the same sale record.

Our [engineering note on concurrent bids](https://vaynerov.com/articles/three-hundred-bidders-two-seconds) explains how we checked bid ordering and the prices shown on simulated screens. Across 38 test runs, all 29,151 simulated bids were accounted for.

## Explore the Lab


These are public studio Lab projects and engineering experiments.


| Project | What it explores |
| --- | --- |
| [Blueprint](https://vaynerov.com/blueprint) | Product architecture and planning, with project estimates calculated by a rules-based engine. Reference blueprints are available to explore. |
| [Orrery](https://vaynerov.com/orrery) | An interactive satellite visualization that propagates orbital elements in the browser. |
| [Tremor](https://vaynerov.com/tremor) | Explore earthquakes at depth. A [Spanish guide to the Illapel earthquake](examples/illapel-revisiones-es/) uses two USGS records to show how the estimated start time changed by 740 milliseconds. A [printable German and French worksheet](worksheets/linthal-de-fr.pdf) asks students which depth to report for the 2017 earthquake near Linthal, Switzerland. |
| [Backbone](https://vaynerov.com/backbone) | A visualization of internet networks and their relationships, with live BGP updates from RIPE route collectors. |
| [Sleight](https://vaynerov.com/sleight) | Choose a symbol, explain your choice and compare your words with the session record. For a group, the [Spanish pencil-and-paper activity](https://gist.github.com/vayner0v/47ee29c9a61cc56bb48bc948bbf68ddd) lets everyone try a memory exercise before discussing their answers. |
| [Starforge](https://vaynerov.com/games/starforge) | A pipe rotation game. The [German and Italian classroom puzzle](worksheets/starforge-de-it.md) asks why the same pipe layout can take three moves or five. |
| [Driftdock](https://vaynerov.com/games/driftdock) | Can a spinning ship dock? In [the studio’s Loophole experiment](https://vaynerov.com/loophole#spin), one simulated pilot passed the game’s docking check as its collar swept past the alignment mark. [Yokily’s controls guide](https://yokily.com/en/g/1000067/) explains how to brake on approach. |
| [Stillpoint](https://vaynerov.com/games/stillpoint) | Play notes to guide a brass bead across a vibrating plate. The [one-page curator fact sheet (PDF)](press/stillpoint-fact-sheet.pdf) shows how reversing two notes changes the outcome and links to a 16-second replay. [French captions and full-size screenshots](press/stillpoint/README.md). |
| [Gravitas](https://vaynerov.com/games/gravitas) | A [Simplified Chinese guide for two players](examples/gravitas-zh-hans/) uses the first level to compare a straight shot with a shot bent by one gravity well. |
| [Tesseract](https://vaynerov.com/games/tesseract) | Four-dimensional chess. A [Polish chess-club worksheet](examples/zwiazanie-wiezy-pl/) asks which two moves a pinned rook can make across the boards. |


I write about the implementation and tradeoffs in the [Vaynerov Journal](https://vaynerov.com/articles). Start with [how Blueprint keeps pricing outside the language model](https://vaynerov.com/articles/an-ai-architect-with-honest-prices), or join the engineering discussion on [Vaynerov’s DEV page](https://dev.to/vaynerov).

To read the journal in a feed reader, add [the studio’s RSS feed](https://vaynerov.com/articles/rss.xml). The ten newest posts include the full article.


## Engineering notes

[Browse the exercises by language](https://github.com/vayner0v/vayner0v/tree/main/examples) to find worksheets, sample data and code.

When should “two hours ago” become “yesterday”? My AI assistant contributed [three Turkish date-label tests to Depo Dolu](https://github.com/ozkurtomer/depo-dolu/pull/39) for Vaynerov Technologies. In one test, the same update changes from `2 saat önce` to `dün` as the reader’s clock in New York crosses midnight. It is already January 1 in Istanbul.

[两个 .gz 文件拼在一起，第二行还读得到吗？](https://github.com/vayner0v/vayner0v/blob/main/examples/gzip-members-zh-hans/README.md) is a Simplified Chinese guide for Python developers. Import two library records from the same file and find out why one reader silently skips the second row.

[¿Cuándo se comprobó este servicio por última vez?](examples/revision-directorio-es/) is a Spanish exercise for community directory editors. Use five fictional listings to decide which provider to call before referring a reader.

[Quelle vue partager pour citer la page 10 ?](examples/page-imprimee-iiif-fr/) is a French exercise for digital librarians. Compare two scans of an 1866 Swiss library volume and use its IIIF manifest to link directly to the printed page.

[主專案還原了，箱子上的標籤是哪一版？](examples/git-submodule-handover-zh-hant/) · A Traditional Chinese exercise for teams taking over a Git repository and its submodule. Two offline backups let you recover the label printed by a particular release.

[Zimmerwald reicht nicht aus · Un seul point ne suffit pas](examples/swiss-grid-checks/) uses three swisstopo control points to check a Swiss coordinate export. The German and French guide includes a small offline comparison tool.

[Can visitors still find a withdrawn quote in the catalogue?](examples/oral-history-search/) is an offline exercise for collection editors. Try removing one excerpt from two language editions, then look for it in the story and in search.

[換了新網站，舊書籤還會跳到「票價」嗎？](examples/section-bookmarks-zh-hant/) is a Traditional Chinese guide for editors moving a website. Try two bookmarks for the same museum page and see why one still opens at the right heading after a redirect.

[一張圖有兩個 QR Code，iOS App 該選哪一個？](examples/vision-qr-zh-hant/) is a Traditional Chinese guide for iOS developers. Four Swift tests check what a product-label importer should do with a blank image, a mismatched product and two codes in one picture.

[أين يظهر عدد القطع في سطر الطلب؟](examples/order-id-ar/) is an Arabic browser exercise. Change the quantity on an order line and see how isolating its Latin identifier keeps the number beside its unit.

[Which Swiss municipality is this parcel going to?](examples/gemeindeimport-de-ch/) is a German exercise for teams importing CSV files. Four shipments have a clear destination. The fifth label says only “Buchs”.

[O ZIP mudou. A coleção também?](examples/integridade-de-acervos-pt/) is a ten-minute exercise in Portuguese for people receiving digital collections. Three sample deliveries let you find a missing file, an extra file and a one-byte change.

[この見積書は、どの版の図面を見て作ったか](examples/drawing-revisions-ja/) is a Japanese guide for web agencies. Its runnable SQLite example shows which drawing a quote covered after a revised drawing and a delayed retry arrive. For teams printing product labels, [棚札のQRコード、同じ幅なら1セルは何ミリ？](examples/qr-labels-ja/) compares two QR images at the same print size.

[日本語の保存ボタン、名前は英語のまま？](https://vaynerov-button-name-ja.easy-luck-0377.chatgpt.site) lets you switch a button between English and Japanese and inspect the name it exposes to assistive technology.

Does Enter confirm the selected kanji or send the message? Try it with the [Japanese keyboard exercise](examples/ime-submit-ja/README.md), which [窓の杜 included in its December 11 software roundup](https://forest.watch.impress.co.jp/docs/digest/2164160.html).

[Who can ship the next version?](https://gist.github.com/vayner0v/6e6765cc144f87b2d9fbd35219bd2f13) gives software buyers a handover exercise they can run with their team. It is available in English, Simplified Chinese and French.

[When does an online auction lot actually sell?](https://telegra.ph/When-does-an-online-auction-lot-actually-sell-11-27) follows a bid from its arrival to the auctioneer’s decision and explains which event the screens should trust.

[What to check before retrying an uncertain operation](https://www.linkedin.com/feed/update/urn:li:activity:7519656780348461057/) is a short design checklist for lost responses, operation identifiers, retention windows and confirming outcomes. It links to the Amazon Builders' Library for the underlying idempotency discussion.

## Connect


[Vaynerov Technologies](https://vaynerov.com) · [Personal website](https://edwardamirain.com) · [LinkedIn](https://www.linkedin.com/in/edwardamirain/) · [DEV profile](https://dev.to/edwardamirain) · [Vaynerov on Nostr](https://njump.me/nprofile1qyt8wumn8ghj7un9d3shjtnswf5k6ctv9ehx2aqqypgslx7uml9h6wa6r83xjcqjhf3xdk3fum4sw5aukjg8j80gznkdknp0yjv)


Interested in product engineering, applied AI, and conversations with other founders and builders.

Planning a software project? [Start with our project worksheet](https://vaynerov.com/resources/project-brief.html). Fill in what you know and download a copy that marks the open questions for your team.

Comparing software offers? [A French-language worksheet for Swiss buyers](examples/offres-logiciel-fr-ch/) shows how to price the final data export when one supplier includes it and the other leaves it open.

Already building? [软件需求变更单 · Software scope change worksheet](https://github.com/vayner0v/vayner0v/blob/main/worksheets/scope-change-zh-en.md) gives Chinese- and English-speaking teams a shared form for deciding what changes, how to test it, and who approves it.

