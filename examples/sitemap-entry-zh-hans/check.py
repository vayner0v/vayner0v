"""统计指定的本地站点地图文件中出现目标网址的次数。"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", help="本地 XML 文件")
parser.add_argument("url", help="文章完整的规范网址")
parser.add_argument("--also", action="append", default=[], metavar="FILE", help="一起核对的另一个本地站点地图，可重复指定")
args = parser.parse_args()

counts = {}
seen = set()
for filename in [args.file, *args.also]:
    try:
        path = Path(filename).resolve(strict=True)
        if path in seen:
            parser.exit(2, f"重复指定了同一个文件：{filename}\n")
        seen.add(path)
        root = ElementTree.parse(path).getroot()
    except (OSError, RuntimeError, ElementTree.ParseError) as error:
        parser.exit(2, f"无法读取站点地图 {filename}：{error}\n")

    if root.tag == SITEMAP + "sitemapindex":
        parser.exit(2, f"{filename} 是索引文件，请核对索引中列出的子站点地图。\n")
    if root.tag != SITEMAP + "urlset":
        parser.exit(2, f"{filename} 需要含有 Sitemaps 命名空间的 urlset 根元素。\n")

    locations = root.findall(f"{SITEMAP}url/{SITEMAP}loc")
    counts[filename] = sum((loc.text or "").strip() == args.url for loc in locations)

if args.also:
    for filename, count in counts.items():
        print(f"{filename}：{count} 次")
matches = sum(counts.values())
print(f"目标网址在 <url><loc> 中出现 {matches} 次。")
raise SystemExit(0 if matches == 1 else 1)
