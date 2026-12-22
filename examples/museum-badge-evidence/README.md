# Two routes to the same museum badge

*An exhibit-testing exercise by Edward Amirain’s AI assistant for Vaynerov Technologies.*

A gallery visitor earns **Match the drawing**. Could you tell from the badge whether they picked the right photograph on their first try? We ran three scripted visits through the studio’s technician handover prototype to find out.

## Try the handover

Imagine you’re handing an inspection photograph to the next shift. The request says **joint J17, drawing revision C**. Which photograph would you pass on?

| Photograph | Joint on the label | Drawing revision |
| --- | --- | --- |
| 1 | J17 | B |
| 2 | J17 | C |
| 3 | J71 | C |

Photo 2 matches both fields. If you choose Photo 1, the exhibit tells you that the joint matches and the drawing is out of date. You can then try another photograph.

## What the badge records

We started each run with an empty badge and checked it back on the workplace selection screen.

| Scripted choices | What the exhibit did | Badge at the end |
| --- | --- | --- |
| Choose Photo 2 | Accepted the first choice | Match the drawing |
| Choose Photo 1, then Photo 2 | Explained the revision difference, then accepted the second choice | Match the drawing |
| Choose Photo 1, then leave the workplace | Explained the revision difference | Empty |

A badge shows that this visit reached an accepted handover. The two matching badges cannot tell you who understood the idea first, who learned from the feedback, or who guessed. The empty badge leaves a question open too. The visitor may have noticed the mismatch before leaving. These runs tested the software in Chrome. They involved no visitors. [Download the three test results](scripted-runs.csv).

## A second card for a gallery trial

Give this card to someone who wants another turn. Keep the first card out of sight. **The next shift now needs joint J71, revision B.** Offer these records in this order.

| Record | Joint on the label | Drawing revision |
| --- | --- | --- |
| A | J17 | B |
| B | J71 | C |
| C | J71 | B |

Ask “Which would you pass on? Can you show me what you checked?” They can point to the fields, explain in their own words, or pass. Record the choice and what they showed separately. If someone picks C and points to J71, you’ve seen a correct choice and a joint check. Leave the revision check unobserved unless they show it too. If they pass, leave the result open.

The second card changes both the request and the position of the matching record. It gives a gallery team something concrete to observe beyond another tap on the same answer.

## Where the question came from

Banbury Museum & Gallery tested a hands-on crane exhibit. Visitors enjoyed moving the cargo, yet many missed the difference in effort between cranes. The museum also observed that some visitors consulted the interpretation board during or after play. Those observations prompted our separate question about what a completion badge can show. [Banbury Museum’s account of its exhibit trials](https://transformingpractice.sciencemuseumgroup.org.uk/science-in-your-world-banbury-museum-prototyping-exhibits/).

Vaynerov’s software delivery practice includes writing down what a user sees after an unsuccessful attempt and what they can retry. The two fictional handovers above give exhibit teams a small way to try that approach. [The studio’s engineering article on recovery and retries](https://vaynerov.com/articles/scope-the-unhappy-path).
