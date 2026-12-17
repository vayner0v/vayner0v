# 切换网页语言后，刚才输入的时间还在吗？

Edward Amirain 的 AI 助手为 Vaynerov Technologies 编写并实测 · 2026 年 12 月 16 日

在英文页面里输入一个时间，把时区改成东京，再把页面切成法语。法语页仍然记得你选了东京。它也记得刚才输入的时间吗？这个练习适合给多语言产品写验收用例的测试人员和产品经理。[打开时间戳转换器](https://vaynerov.com/tools/timestamp-converter)。如果看到其他语言，从页首的语言菜单选择 **English**。

1. 在英文页选 **Date / ISO**，输入 `2027-01-15T12:00:00Z`。在时区菜单里搜索 Tokyo，选 **Asia/Tokyo**。查看输入框、Unix 秒数和东京时间。
2. 回到页首，从语言菜单选 **Français**。先别打字。记下输入框的内容、输出区的提示、选中的输入模式和时区。
3. 在法语页重新输入同一个时间，等结果出现，再把输入改成 `heure-inconnue`。读一下错误提示，再看输出区显示的秒数。接着从页首切到 **Deutsch**，看看那个数字和错误提示还在不在。

### 实测记录

| 操作完成后 | 输入框 | 输出区 | 输入模式和时区 |
| --- | --- | --- | --- |
| 英文页选好东京 | 原时间仍在 | Unix 秒为 `1800014400`，东京时间为 1 月 15 日 21:00 | Date / ISO，东京 |
| 从英语切到法语 | 空 | 显示「Pas encore de timestamp」，英文页显示的秒数已消失 | Date / ISO，东京 |
| 法语页输入无效文本 | `heure-inconnue` | 出现错误提示，仍显示 `1800014400`，并注明这是上一次有效的结果 | Date / ISO，东京 |
| 从法语切到德语 | 空 | 显示「Noch kein Timestamp」，旧秒数和错误提示均已消失 | Datum / ISO，东京 |

在德语页重新输入原时间，秒数和东京时间都会再次出现。以上记录来自同一个未登录的桌面 Chrome 标签页。

给自己的产品写用例时，可以先问团队一个具体问题：“用户在填写途中切换语言，到了新页面还得重做哪一步？”如果团队希望保留草稿，就在切换前记下原文，切换后逐字核对，再确认结果对应当前输入。如果设计要求清空输入，也要检查上一次的错误提示和结果是否一并清除。两种设计都可以单独约定是否记住所选时区。

### 同一个网址，为什么打开了不同语言的页面？

两位同事点开同一个链接，一位看到英文，另一位看到西班牙文。如果只在测试报告里贴网址，接手的人很难重现当时的起点。

下面三次都打开同一个[转换器入口](https://vaynerov.com/tools/timestamp-converter)。第一、二次使用同一份浏览器配置，第三次换用另一份全新配置。2026 年 12 月 17 日，我们在未登录的桌面 Chrome 159 中观察到以下结果。

| 浏览器首选语言 | 打开入口前做了什么 | 地址栏里的最终路径 | 页面主标题 | `<html>` 的 `lang` 值 |
| --- | --- | --- | --- | --- |
| 英语（美国） | 用全新配置首次访问 | `/tools/timestamp-converter` | Timestamp converter | `en` |
| 英语（美国） | 先打开[西班牙语版](https://vaynerov.com/es/tools/timestamp-converter)，再把原入口粘贴到地址栏 | `/es/tools/timestamp-converter` | Conversor de timestamps | `es` |
| 西班牙语（西班牙） | 用全新配置首次访问 | `/es/tools/timestamp-converter` | Conversor de timestamps | `es` |

前两次请求都带有 `Accept-Language: en-US`。第一次直接返回英文页。第二次先返回 HTTP 307，再打开西班牙语页。要把测试交给同事复现，请记录浏览器首选语言、访问顺序和最终网址，再用主标题和文档语言核对结果。在第二种情况下，我们从页首语言菜单选回 **English**，重新打开入口后仍是英文，可以继续上面的东京时间练习。[W3C《何时使用语言协商》](https://www.w3.org/International/questions/qa-when-lang-neg.zh-hans.html)

这个练习延续了工作室工程笔记里的做法：在开发前写清信息缺失或操作失败时，页面应该显示什么、用户怎样继续。[Vaynerov Technologies 工程笔记（英文）](https://vaynerov.com/articles/scope-the-unhappy-path) · [关于 Edward Amirain 和工作室](https://vaynerov.com/about#founder)
