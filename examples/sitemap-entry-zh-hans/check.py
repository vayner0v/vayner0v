"""核对本地站点地图中目标网址的条数、所在文件和可选的修改日期。"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", help="本地 XML 文件")
parser.add_argument("url", help="文章完整的规范网址")
parser.add_argument("--also", action="append", default=[], metavar="FILE", help="一起核对的另一个本地站点地图，可重复指定")
parser.add_argument("--destination", metavar="FILE", help="把此文件纳入检查，并要求唯一的目标条目出现在这里")
date_check = parser.add_mutually_exclusive_group()
date_check.add_argument("--lastmod", metavar="VALUE", help="要求唯一条目中的 lastmod 文本与指定值一致")
date_check.add_argument("--no-lastmod", action="store_true", help="要求唯一条目省略 lastmod 元素")
args = parser.parse_args()
if args.lastmod is not None and not args.lastmod.strip():
    parser.error("--lastmod 需要一个有内容的值；要检查字段是否省略，请使用 --no-lastmod")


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
matched_entry = None
for path, filename in files.items():
    try:
        root = ElementTree.parse(path).getroot()
    except (OSError, ValueError, LookupError, ElementTree.ParseError) as error:
        parser.exit(2, f"无法读取站点地图 {filename}：{error}\n")

    if root.tag == SITEMAP + "sitemapindex":
        parser.exit(2, f"{filename} 是索引文件，请核对索引中列出的子站点地图。\n")
    if root.tag != SITEMAP + "urlset":
        parser.exit(2, f"{filename} 需要含有 Sitemaps 命名空间的 urlset 根元素。\n")

    counts[path] = 0
    for entry in root.findall(SITEMAP + "url"):
        for loc in entry.findall(SITEMAP + "loc"):
            if (loc.text or "").strip() == args.url:
                counts[path] += 1
                matched_entry = entry

if args.also or destination is not None:
    for path, count in counts.items():
        print(f"{files[path]}：{count} 次")
matches = sum(counts.values())
print(f"目标网址在 <url><loc> 中出现 {matches} 次。")
if destination is not None and counts[destination] != 1:
    parser.exit(1, f"目标文件 {args.destination} 中需要恰好一个匹配条目。\n")
if matches != 1:
    raise SystemExit(1)

if args.no_lastmod or args.lastmod is not None:
    dates = matched_entry.findall(SITEMAP + "lastmod")
    if args.no_lastmod:
        if dates:
            parser.exit(1, "需要省略 <lastmod> 元素。空元素也算存在。\n")
        print("条目已省略 <lastmod>。")
    else:
        if len(dates) != 1:
            parser.exit(1, f"需要一个 <lastmod> 元素，实际有 {len(dates)} 个。\n")
        if len(dates[0]):
            parser.exit(1, "<lastmod> 只能包含日期文本，不能包含子元素。\n")
        actual = (dates[0].text or "").strip()
        if actual != args.lastmod:
            parser.exit(1, f"<lastmod> 文本不符。期望 {args.lastmod!r}，实际 {actual!r}。\n")
        print(f"<lastmod> 与记录一致：{actual}")
