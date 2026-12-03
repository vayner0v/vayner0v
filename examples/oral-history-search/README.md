# Can visitors still find a withdrawn quote in the catalogue?

Edward Amirain · Vaynerov Technologies

Imagine an interviewer asks a volunteer where the village hall kept its tickets. “We kept the tickets in a biscuit tin.” A curator publishes that line on the English story page. The Welsh translation is waiting for review. Later, both versions are approved. A week after that, the volunteer asks the museum to take the quote down in both languages. The title and short description can stay.

On the day the quote comes down, open the story. Then search the public catalogue for **biscuit** in English and **bisgedi** in Welsh. If either search still shows the sentence in its results, a visitor can read the quote without ever opening the story.

## Try the three editorial decisions

All text in this exercise is fictional. The matching word occurs only in the excerpt for its language. The table shows the expected behaviour of a catalogue that searches each language separately.

| Editorial decision | English search for “biscuit” | Welsh search for “bisgedi” |
| --- | --- | --- |
| Publish the English excerpt while Welsh is under review | Shows the English sentence | No result |
| Approve the Welsh excerpt as well | Shows the English sentence | Shows the Welsh sentence |
| Withdraw both excerpts and rebuild the search index | No result | No result |

Try one more search after the withdrawal. **The ticket desk** and **Y ddesg docynnau** should each still find the record in their respective catalogues. That catches cases where removing one passage accidentally hides the whole interview.

## Run it

Open [catalogue.py](catalogue.py), choose **Download raw file**, and run it with Python 3.8 or later. It uses the standard library and runs offline.

```sh
python3 catalogue.py
```

In the third stage, compare the lines labelled **old index** with **rebuilt index**. The visitor page already shows just the title and description. The old search index still contains both sentences. Rebuilding it from the fields currently approved for publication removes both matches and preserves the title searches.

For a real collection, choose a distinctive phrase from an approved test record, agree which versions may appear, and repeat the checks on the visitor page and in the public catalogue after the change. This example covers those two surfaces. Downloaded copies, audio, external search engines and preservation masters have separate lifecycles.

The Oral History Association’s archiving manual describes how repositories document access restrictions alongside the interview. The ticket desk and its three editorial decisions are our teaching example. [Archiving Oral History](https://oralhistory.org/archives-principles-and-best-practices-complete-manual/)

Our studio’s engineering note explains how we give each language its own web address. The catalogue exercise shows how those pages can share a record while their readers see different excerpts. [Six Languages, One Codebase](https://vaynerov.com/articles/six-languages-one-codebase)
