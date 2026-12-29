"""核对本地站点地图中目标网址的条数及所在文件。"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", help="本地 XML 文件")
parser.add_argument("url", help="文章完整的规范网址")
parser.add_argument("--also", action="append", default=[], metavar="FILE", help="一起核对的另一个本地站点地图，可重复指定")
parser.add_argument("--destination", metavar="FILE", help="把此文件纳入检查，并要求唯一的目标条目出现在这里")
args = parser.parse_args()


def local_path(filename):
    try:
        return Path(filename).resolve(strict=True)
    except (OSError, RuntimeError) as error:
        parser.exit(2, f"无法读取站点地图 {filename}：{error}\n")


files = {}
for filename in [args.file, *args.also]:
    path = local_path(filename)
    if path in files:
        parser.exit(2, f"重复指定了同一个文件：{filename}\n")
    files[path] = filename

destination = None
if args.destination is not None:
    destination = local_path(args.destination)
    files.setdefault(destination, args.destination)

counts = {}
for path, filename in files.items():
    try:
        root = ElementTree.parse(path).getroot()
    except (OSError, ValueError, LookupError, ElementTree.ParseError) as error:
        parser.exit(2, f"无法读取站点地图 {filename}：{error}\n")

    if root.tag == SITEMAP + "sitemapindex":
        parser.exit(2, f"{filename} 是索引文件，请核对索引中列出的子站点地图。\n")
    if root.tag != SITEMAP + "urlset":
        parser.exit(2, f"{filename} 需要含有 Sitemaps 命名空间的 urlset 根元素。\n")

    locations = root.findall(f"{SITEMAP}url/{SITEMAP}loc")
    counts[path] = sum((loc.text or "").strip() == args.url for loc in locations)

if args.also or destination is not None:
    for path, count in counts.items():
        print(f"{files[path]}：{count} 次")
matches = sum(counts.values())
print(f"目标网址在 <url><loc> 中出现 {matches} 次。")
if destination is not None and counts[destination] != 1:
    parser.exit(1, f"目标文件 {args.destination} 中需要恰好一个匹配条目。\n")
raise SystemExit(0 if matches == 1 else 1)
