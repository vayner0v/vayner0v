"""Print a fictional collection record and search results after an editorial change."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Edition:
    title: str
    summary: str
    excerpt: str
    excerpt_approved: bool


EDITIONS = {
    "en": Edition("The ticket desk", "A memory of selling tickets at the hall.",
                  "We kept the tickets in a biscuit tin.", True),
    "cy": Edition("Y ddesg docynnau", "Atgof am werthu tocynnau yn y neuadd.",
                  "Roedden ni’n cadw’r tocynnau mewn tun bisgedi.", False),
}
QUERIES = {"en": "biscuit", "cy": "bisgedi"}
LANGUAGE_NAMES = {"en": "English", "cy": "Welsh"}


def public_fields(edition):
    # The fictional collection has separate approval for both titles and summaries.
    fields = [edition.title, edition.summary]
    if edition.excerpt_approved:
        fields.append(edition.excerpt)
    return tuple(fields)


def search(fields, term):
    return [field for field in fields if term.casefold() in field.casefold()]


def format_hits(hits):
    return " / ".join(hits) if hits else "No result"


def show_stage(label, editions, previous_index=None):
    print(f"\n{label}")
    current_index = {}
    for language, edition in editions.items():
        story = public_fields(edition)
        current_index[language] = story
        term = QUERIES[language]
        name = LANGUAGE_NAMES[language]
        print(f"  {name} visitor page: {' / '.join(story)}")
        if previous_index is not None:
            old_hits = search(previous_index[language], term)
            print(f"  {name} old index, '{term}': {format_hits(old_hits)}")
        hits = search(current_index[language], term)
        print(f"  {name} rebuilt index, '{term}': {format_hits(hits)}")
    return current_index


def main():
    show_stage("1. English excerpt approved. Welsh excerpt awaiting review.", EDITIONS)

    both_approved = dict(EDITIONS)
    both_approved["cy"] = replace(EDITIONS["cy"], excerpt_approved=True)
    prior_index = show_stage("2. Welsh excerpt approved as well.", both_approved)

    withdrawn = {
        language: replace(edition, excerpt_approved=False)
        for language, edition in both_approved.items()
    }
    current_index = show_stage("3. Both excerpts withdrawn. Titles and summaries stay public.",
                               withdrawn, previous_index=prior_index)
    for language, edition in withdrawn.items():
        hits = search(current_index[language], edition.title)
        print(f"  {LANGUAGE_NAMES[language]} rebuilt index, title search: {format_hits(hits)}")


if __name__ == "__main__":
    main()
