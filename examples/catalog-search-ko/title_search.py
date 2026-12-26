"""가상 자료 네 건으로 한글 제목 검색과 초성 검색을 비교합니다."""

import argparse
import re
import unicodedata
from urllib.parse import quote


RECORDS = (
    ("K01", "도서관"),
    ("K02", "대사관"),
    ("K03", "미술관"),
    ("K04", "도서 구입"),
)

# 유니코드의 현대 한글 초성 순서. 초성 하나에 중성 21개 × 종성 28개.
INITIALS = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ"


def search(query, initials=False):
    query = unicodedata.normalize("NFC", query)
    if not query:
        raise ValueError("검색어를 입력하세요.")
    if initials and any(ch not in INITIALS for ch in query):
        raise ValueError("초성 검색에는 ㄱ, ㄲ, ㄴ 같은 초성만 입력하세요.")

    matches = []
    for record_id, title in RECORDS:
        text = unicodedata.normalize("NFC", title)
        if initials:
            # 공백이나 문장 부호 양쪽의 글자를 이어 붙이지 않습니다.
            for word in re.findall("[가-힣]+", text):
                key = "".join(INITIALS[(ord(ch) - ord("가")) // (21 * 28)] for ch in word)
                if query in key:
                    matches.append((record_id, title))
                    break
        elif query in text:
            matches.append((record_id, title))
    return matches


def demo():
    decomposed = unicodedata.normalize("NFD", "도서관")
    cases = (
        ("미리 조합된 음절", "도서관", False, ["K01"]),
        ("분해된 자모", decomposed, False, ["K01"]),
        ("제목의 일부", "서관", False, ["K01"]),
        ("초성을 제목 그대로 검색", "ㄷㅅㄱ", False, []),
        ("초성 검색", "ㄷㅅㄱ", True, ["K01", "K02"]),
    )
    for label, query, initials, expected in cases:
        rows = search(query, initials)
        ids = [record_id for record_id, _ in rows]
        if ids != expected:
            raise SystemExit(f"{label}: 기대한 결과 {expected}, 실제 결과 {ids}")
        print(f"{label} [{query}] → {', '.join(ids) or '결과 없음'}")
    print("\nURL에 들어가는 검색어 값 (UTF-8):")
    for text in ("도서관", decomposed, "ㄷㅅㄱ"):
        print(quote(text, safe=""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", help="생략하면 예제 다섯 가지를 실행합니다.")
    parser.add_argument("--initials", action="store_true", help="초성으로 검색합니다.")
    args = parser.parse_args()
    if args.query is None:
        if args.initials:
            parser.error("--initials 뒤에 검색어를 입력하세요.")
        demo()
    else:
        try:
            rows = search(args.query, args.initials)
        except ValueError as error:
            parser.error(str(error))
        for record_id, title in rows:
            print(f"{record_id}\t{title}")
        if not rows:
            print("결과 없음")
