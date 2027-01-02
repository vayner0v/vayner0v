# 网站交接时，两张场次表都拿到了吗？

社区阅读会准备换网站。四月和五月各有一张场次表，发布时都取名叫 `sessions.csv`。两份候选交接包里各有一份 XML 和两个 CSV。假如明天旧站就关闭，哪一包还能让接手的同事找到四月和五月的活动地点？

[下载交接包 A](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/website-quotes-zh-hans/fujian-jiaojie/handover-A.zip) · [下载交接包 B](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/website-quotes-zh-hans/fujian-jiaojie/handover-B.zip)

## 断网核对

1. 把两个压缩包解压到**不同文件夹**。下载后可以断网，练习用文本编辑器就能完成。
2. 在任意一包里打开 `export.xml`，找到两条 `wp:attachment_url`。记下附件编号 `wp:post_id` 和地址中从 `wp-content/` 开始的完整路径。两个包里的 XML 完全相同。
3. 分别在 A、B 里按路径找文件。打开找到的 CSV，读出场次编号和地点。碰到缺件，记下缺的是哪条路径。同名文件可能属于另一个月。

<details>
<summary>核对答案</summary>

| XML 里的附件 | 地址末尾 | 交接包 A | 交接包 B |
| --- | --- | --- | --- |
| 401 · 四月场次表 | `2027/04/sessions.csv` | APR-17，阅览室 | APR-17，阅览室 |
| 502 · 五月场次表 | `2027/05/sessions.csv` | 缺件 | MAY-08，活动室 |

**选 B。** 两个 ZIP 甚至都是 963 字节。A 多了一份三月的表，里面是 MAR-13，展览室。它与五月的表同名，所以只数文件或只按名称查找，都会错过缺件。

</details>

## 把结果写进交接单

可以这样记录 A 的问题：“附件 502 在导出清单里，交接包里缺少 `wp-content/uploads/2027/05/sessions.csv`。请提供五月原表。收到后核对场次编号，并在新站预览页点开五月链接。” 对 B，可以签下“两份表均已收到并核对”。验收这两份附件时，还要在测试站从活动页分别打开它们，确认文件最终来自接手方管理的存储，再核对各自的场次编号。

WordPress 6.8.3 的核心导出程序把附件地址写入 WXR（WordPress 的 XML 导出格式）。官方导入器 0.9.7 在启用附件下载时，会尝试从相应地址取回文件。即使旧站能暂时提供五月的表，A 里仍缺少它的离线副本。本例中的 XML 是为清点附件编写的节选。旧站地址、场次和文件均为虚构，两个 ZIP 都只用于离线练习。[WordPress 核心导出代码](https://github.com/WordPress/wordpress-develop/blob/97382397b2bd7c85aef6d4cd1c10bafd397957fc/src/wp-admin/includes/export.php#L650-L652) · [官方导入器的附件处理代码](https://github.com/WordPress/wordpress-importer/blob/2fd6589b4db2e1551ea7826f1ebe2dcc3db9f362/src/class-wp-import.php#L1328-L1408)

本练习由 Edward Amirain 的 AI 助手为 Vaynerov Technologies 编制。关于交付后由谁掌握系统和数据，可参阅 Edward 的英文文章。[工作室原文](https://vaynerov.com/articles/private-label-is-about-the-keys)
