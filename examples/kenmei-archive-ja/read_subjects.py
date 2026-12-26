"""2 通の架空のメールから件名を読み、移行後に期待する文字列と照合する。"""

from email import policy
from email.parser import BytesParser
from pathlib import Path


def main():
    directory = Path(__file__).resolve().parent
    expected_subjects = {
        "letter-a.eml": "市民だより春号",
        "letter-b.eml": "市民だより 春号",
    }
    for filename, expected in expected_subjects.items():
        with (directory / filename).open("rb") as source:
            message = BytesParser(policy=policy.default).parse(source, headersonly=True)
        subject = str(message["Subject"])
        print(f"{filename}  |{subject}|  半角スペース {subject.count(' ')} 個")
        if subject != expected:
            raise SystemExit(f"{filename} の件名が期待値「{expected}」と一致しません。")


if __name__ == "__main__":
    main()
