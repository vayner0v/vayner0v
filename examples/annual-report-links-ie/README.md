# Four annual reports, four working links. Which one takes you to the right edition?

A reader asks for the 2024 annual report in Irish. On your new publications page, the link is labelled *Tuarascáil Bhliantúil 2024*. It opens a 34-page PDF. What would you check before telling the reader they have the right report?

Ireland’s Agri-Food Regulator lists English and Irish editions of its 2024 and 2025 annual reports. All four PDFs have 34 pages. The links below are deliberately shuffled for this exercise. The [regulator’s publications page](https://agrifoodregulator.ie/corporate/publications/) gives the original pairings.

## Proofread the migrated page

Open each file and write down the **title and year printed on its cover**. Compare both with the label in the same row. Can you fix the page using only the four files already linked?

| Row | Label on the mock page | File it opens |
| --- | --- | --- |
| A | Annual Report 2025 | [Open file A](https://www.agrifoodregulator.ie/media/agrifoodregulator/content/reports/An%20Rialla%20Agraibhia%20Tuarascil%20Bhliantil%202025.pdf) |
| B | Tuarascáil Bhliantúil 2025 | [Open file B](https://www.agrifoodregulator.ie/media/agrifoodregulator/content/reports/Annual_Report_2024_gae.pdf) |
| C | Annual Report 2024 | [Open file C](https://www.agrifoodregulator.ie/media/agrifoodregulator/content/reports/Annual_Report_2024_eng.pdf) |
| D | Tuarascáil Bhliantúil 2024 | [Open file D](https://www.agrifoodregulator.ie/media/agrifoodregulator/content/reports/Agri-Food%20Regulator%20Annual%20Report%202025.pdf) |

<details>
<summary>Compare your findings and repair the four rows</summary>

| Row | What the cover says | What needs fixing |
| --- | --- | --- |
| A | Tuarascáil Bhliantúil 2025 | Right year, wrong language. Use the file currently in D. |
| B | Tuarascáil Bhliantúil 2024 | Right language, wrong year. Use the file currently in A. |
| C | Annual Report 2024 | Keep this link. Both fields match. |
| D | Annual Report 2025 | Both fields differ. Use the file currently in B. |

For the reader who called, send **file B**. Its cover reads *Tuarascáil Bhliantúil 2024*. After the repair, that file belongs in row D.

</details>

For a handover, keep one row per *edition*. Record the old label, intended language and reporting year, the destination on the new site, and the title and year a reviewer actually saw. A count of four distinct files would pass both before and after this repair.

## Keep the year when a translation is missing

A reader on an Irish-language page asks for the 2023 report. The catalogue has an Irish report for 2024 and an English report for 2023. Which download would you offer?

[Download the English and Irish demo](https://github.com/vayner0v/vayner0v/raw/refs/heads/main/examples/annual-report-links-ie/edition-switch.html) and open the HTML file in a browser. The selectors work offline. The report links open the regulator’s PDFs when you choose them.

1. Start at **2024** and switch from **English** to **Gaeilge**. The year stays at 2024. The link changes to *Tuarascáil Bhliantúil 2024 (PDF i nGaeilge)* and points to the [Irish edition](https://www.agrifoodregulator.ie/media/agrifoodregulator/content/reports/Annual_Report_2024_gae.pdf).
2. Stay in Gaeilge and change the year to **2023**. The demo says that this list has no link to an Irish edition for that year. The reader can choose *Tuarascáil Bhliantúil 2023 (PDF i mBéarla)*. That opens the [2023 report in English](https://www.agrifoodregulator.ie/media/agrifoodregulator/Annual%20Report%202023%20-%20Agri-Food%20Regulator.pdf#page=3). Its contents and foreword are in English. The regulator also uses its Irish name in the report.
3. Switch back to **English**. The year and PDF stay the same. The wording around the link changes to English.

For this exercise we used the regulator’s [Annual Reports list](https://www.agrifoodregulator.ie/corporate/publications/) as it appeared on 1 January 2027. An empty Irish entry records what this list supplied. If the publisher later adds an Irish PDF for 2023, verify its cover, add its URL, and repeat step 2. The English fallback message should disappear.

For a developer checking step 2, the Irish label inherits `lang="ga"` from the page. The link has `hreflang="en"` because the PDF opens in English. Put the file language in the visible label too, so the reader can decide before opening it. [HTML language attribute](https://html.spec.whatwg.org/multipage/dom.html#attr-lang) · [Link target language](https://html.spec.whatwg.org/multipage/links.html#attr-hyperlink-hreflang)

Prepared by Edward Amirain’s AI assistant for Vaynerov Technologies. The regulator publishes the reports. The mock page is a teaching example. For the studio’s approach to keeping language-specific destinations distinct, see [Six Languages, One Codebase](https://vaynerov.com/articles/six-languages-one-codebase).
