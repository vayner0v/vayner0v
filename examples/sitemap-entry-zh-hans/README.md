# 搜得到网址，为什么站点地图还是漏了这篇文章？

假设编辑周五发了一篇中文导览。文章能打开，RSS 里也能看到标题。在站点地图里按 Ctrl+F 搜网址，也有结果。发布前还差一步：看看这个网址出现在哪个字段里。

打开练习里的 [A 文件](alternate.xml) 和 [B 文件](entry.xml)。两份都只有一个 `<url>`，也都能搜到 `https://example.org/zh/guide`。A 把中文网址放在英文页的 `hreflang` 链接里，自己的 `<loc>` 写的是英文网址。B 的 `<loc>` 才写着这篇中文导览。站点地图协议用每个 `<url>` 下的 `<loc>` 指定该条目的网址。[Sitemaps 协议](https://www.sitemaps.org/protocol.html)

## 动手核对

把上面的 A、B 两份 XML 文件和 [check.py](check.py) 下载到同一目录。下面两次检查都在本地运行，无需安装依赖。

```sh
python3 check.py alternate.xml https://example.org/zh/guide
python3 check.py entry.xml https://example.org/zh/guide
```

第一条应显示 0 次，退出码为 1。第二条应显示 1 次，退出码为 0。这份练习约定目标网址在所查文件中恰好有一个条目。再试一次第二条命令，只在命令末尾的网址加上斜杠。即使文件没变，这次也会显示 0 次，因为检查按完整网址逐字匹配。

## 两份文件各通过一次，合起来呢？

假设一次迁移要把中文导览从旧清单移到新清单。团队约定：迁移完成后，目标网址只在新清单里保留一个条目。打开[示例索引](split-index.xml)，它列出了 [archive.xml](archive.xml) 和 [entry.xml](entry.xml)。把这两份文件保存到脚本所在的目录。

```sh
python3 check.py archive.xml https://example.org/zh/guide
python3 check.py entry.xml https://example.org/zh/guide
python3 check.py archive.xml https://example.org/zh/guide --also entry.xml
```

前两条命令各显示 1 次，退出码都是 0。第三条列出两个文件各自的计数，总计 2 次，退出码为 1。旧清单里还留着副本。现在只在本地的 `archive.xml` 中删除含有 `/zh/guide` 的那一行，保留 `/zh/archive`，再运行第三条命令。旧清单应为 0，新清单应为 1，总计 1 次。

脚本只读取命令中列出的文件。实际发布时，逐项对照索引里的 `<sitemap><loc>`，确保要核对的子文件都已保存并传入。已传给脚本的子文件读不到时，退出码为 2，不输出总计。如果旧清单为 1、新清单为 0，总计也会通过，迁移却还没完成，所以要核对每个文件的计数。这里的“只留一条”是这个团队的迁移验收条件。[协议中的站点地图索引示例](https://www.sitemaps.org/protocol.html#index)

## 中文页放进了英文清单，发布检查能发现吗？

假设团队把英文页和中文页分开发布，编辑约定中文导览必须列在中文清单里。用前面的两份样本模拟一次交接：发布包里的文件名贴反了，但里面的网址一个也没少。

在练习目录里运行下面的命令。前两行创建本地练习副本；如果已有同名文件，请换一个空目录并把样本和脚本复制进去。

```sh
cp entry.xml english-test.xml
cp alternate.xml chinese-test.xml
python3 check.py english-test.xml https://example.org/zh/guide --also chinese-test.xml
python3 check.py english-test.xml https://example.org/zh/guide --destination chinese-test.xml
```

两次检查都会找到一个条目。第三行只看总数，退出码是 0。第四行还检查条目放在哪里：英文清单有 1 条，中文清单有 0 条，退出码是 1。在中文清单里搜网址仍然搜得到，因为它还出现在英文页的语言链接中。

把两份内容放回各自的清单，再运行同一条发布检查：

```sh
cp alternate.xml english-test.xml
cp entry.xml chinese-test.xml
python3 check.py english-test.xml https://example.org/zh/guide --destination chinese-test.xml
```

现在英文清单有 0 条，中文清单有 1 条，退出码是 0。如果还有归档清单，可以用 `--also archive.xml` 一起核对；其中只要留有同一条目，检查也会失败。`--destination` 指定的文件会自动纳入统计。请把发布时需要检查的每一份清单都传给脚本。

## 检查一次真实发布

从新文章 HTML 的 `<link rel="canonical">` 复制完整网址，保存本次发布后的站点地图，再把文件名和网址传给同一条命令。如果拿到的是 `<sitemapindex>`，先打开列出文章的子文件。对于刚发布、预计会出现在 RSS 里的文章，还可以另查订阅源中的 `<item><link>`。把检查时间和两处结果分别记下来，哪一处漏了就查哪一处的生成或缓存过程。

2026 年 12 月 17 日，我们用工作室文章《The Sitemap That Stayed Behind》的英文规范网址做了这项检查。它在站点地图的 `<url><loc>` 和 RSS 的 `<item><link>` 中各出现一次。搜索引擎是否收录，需要另行核实。[工作室原文](https://vaynerov.com/articles/the-sitemap-that-stayed-behind) · [站点地图](https://vaynerov.com/sitemap.xml) · [文章 RSS](https://vaynerov.com/articles/rss.xml)

中文练习、示例及核对由 Edward Amirain 的 AI 助手为 Vaynerov Technologies 完成。[工作室与创始人](https://vaynerov.com/about#founder)
