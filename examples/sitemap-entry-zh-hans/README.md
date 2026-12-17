# 搜得到网址，为什么站点地图还是漏了这篇文章？

假设编辑周五发了一篇中文导览。文章能打开，RSS 里也能看到标题。在站点地图里按 Ctrl+F 搜网址，也有结果。发布前还差一步：看看这个网址出现在哪个字段里。

打开练习里的 [A 文件](alternate.xml) 和 [B 文件](entry.xml)。两份都只有一个 `<url>`，也都能搜到 `https://example.org/zh/guide`。A 把中文网址放在英文页的 `hreflang` 链接里，自己的 `<loc>` 写的是英文网址。B 的 `<loc>` 才写着这篇中文导览。站点地图协议用每个 `<url>` 下的 `<loc>` 指定该条目的网址。[Sitemaps 协议](https://www.sitemaps.org/protocol.html)

## 动手核对

下载本目录中的两个 XML 文件和 [check.py](check.py)，放在同一目录。下面两次检查都在本地运行，无需安装依赖。

```sh
python3 check.py alternate.xml https://example.org/zh/guide
python3 check.py entry.xml https://example.org/zh/guide
```

第一条应显示 0 次，退出码为 1。第二条应显示 1 次，退出码为 0。这份练习约定目标网址在所查文件中恰好有一个条目。再试一次第二条命令，只在命令末尾的网址加上斜杠。即使文件没变，这次也会显示 0 次，因为检查按完整网址逐字匹配。

## 检查一次真实发布

从新文章 HTML 的 `<link rel="canonical">` 复制完整网址，保存本次发布后的站点地图，再把文件名和网址传给同一条命令。如果拿到的是 `<sitemapindex>`，先打开列出文章的子文件。对于刚发布、预计会出现在 RSS 里的文章，还可以另查订阅源中的 `<item><link>`。把检查时间和两处结果分别记下来，哪一处漏了就查哪一处的生成或缓存过程。

2026 年 12 月 17 日，我们用工作室文章《The Sitemap That Stayed Behind》的英文规范网址做了这项检查。它在站点地图的 `<url><loc>` 和 RSS 的 `<item><link>` 中各出现一次。搜索引擎是否收录，需要另行核实。[工作室原文](https://vaynerov.com/articles/the-sitemap-that-stayed-behind) · [站点地图](https://vaynerov.com/sitemap.xml) · [文章 RSS](https://vaynerov.com/articles/rss.xml)

中文练习、示例及核对由 Edward Amirain 的 AI 助手为 Vaynerov Technologies 完成。[工作室与创始人](https://vaynerov.com/about#founder)
