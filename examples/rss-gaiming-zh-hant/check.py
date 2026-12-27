from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent


def load_titles(filename):
    titles = {}
    for item in ElementTree.parse(HERE / filename).findall("./channel/item"):
        guid = item.findtext("guid")
        title = item.findtext("title")
        if not guid or guid in titles or not title:
            raise ValueError(f"請核對 {filename} 裡的文章識別碼與標題")
        titles[guid] = title
    return titles


def report(label, previous, current):
    added = current.keys() - previous.keys()
    shared = current.keys() & previous.keys()
    renamed = sum(previous[guid] != current[guid] for guid in shared)
    print(f"{label}：新增 {len(added)} 篇，改標題 {renamed} 篇")


before = load_titles("before.xml")
after = load_titles("after.xml")
report("第一次比對", before, after)
report("重複匯入", after, load_titles("after.xml"))
