"""核对一个站点地图文件里的文章网址。"""
import argparse
from xml.etree import ElementTree

SITEMAP = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", help="本地 XML 文件")
parser.add_argument("url", help="文章完整的规范网址")
args = parser.parse_args()

try:
    root = ElementTree.parse(args.file).getroot()
except (OSError, ElementTree.ParseError) as error:
    parser.exit(2, f"无法读取站点地图：{error}\n")

if root.tag == SITEMAP + "sitemapindex":
    parser.exit(2, "这是索引文件，请选择列出文章的子站点地图。\n")
if root.tag != SITEMAP + "urlset":
    parser.exit(2, "需要含有 Sitemaps 命名空间的 urlset 文件。\n")

locations = root.findall(f"{SITEMAP}url/{SITEMAP}loc")
matches = sum((loc.text or "").strip() == args.url for loc in locations)
print(f"目标网址在 <url><loc> 中出现 {matches} 次。")
raise SystemExit(0 if matches == 1 else 1)
