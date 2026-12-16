# 归档一条 Nostr 笔记时，可以重新排版 JSON 吗？

**Edward Amirain · Vaynerov Technologies**

假设你正在迁移一个公开档案。导出工具把每个字段放到单独一行，还调换了字段顺序。另一份副本保留了原来的排版，却在笔记正文末尾多了一个空格。哪一份还能通过原来的签名校验？先猜一次，再看结果。

### 用工作室的一条公开笔记试试

把 [event.json](event.json) 和 [compare.mjs](compare.mjs) 下载到同一文件夹。在该文件夹中运行：

```sh
node compare.mjs
```

脚本只用 Node.js 内置模块，离线即可运行。它读取笔记，在内存里生成两份对照样本，并打印三个完整的事件 ID。下表只写出开头 12 位，方便核对。

| 样本 | 重新计算的 ID（前 12 位） | 用原公钥和原签名验证整个事件 |
| --- | --- | --- |
| 归档的原始笔记 | `592efcbc93d3` | 通过 |
| 调换外层对象的字段顺序，重新缩进 | `592efcbc93d3` | 通过 |
| 在 `content` 末尾加一个半角空格 | `742e3596f8a0` | 未通过 |

**为什么？** 收到事件后，先解析 JSON，再按协议规定的顺序把 `[0, pubkey, created_at, kind, tags, content]` 序列化为紧凑的 JSON 字符串，再对它的 UTF-8 字节计算 SHA-256。外层对象的缩进和字段顺序都不会进入这串字节。正文里的空格会进入。这个区别只适用于外层对象的排版。数组中各项的顺序要保留。

**如何做迁移验收？** 留下一条签名事件作为测试样本。导入后，从读回的字段重新计算 ID，与归档的 ID 比较，再用公钥验证签名。这样即使页面上看不出末尾的空格，你也能判断保存的正文是否发生了变化。上面的短脚本只负责计算 ID。表格的最后一列是我们另用 [nostr-tools 2.26.1](https://www.npmjs.com/package/nostr-tools/v/2.26.1) 对三个样本分别运行 `verifyEvent` 得到的结果。

签名能把这条记录与相应的公钥联系起来。现实中的作者身份、正文中的事实和实际发布时间仍需各自的证据。`created_at` 是签名内容里填写的时间。

### 现在还能从中继站取回这条笔记吗？

把 [read-relay.mjs](read-relay.mjs) 和同一份 [event.json](event.json) 放在一个文件夹中。有网络时，用 Node.js 24 运行：

```sh
node read-relay.mjs
```

脚本用完整的事件 ID 向 `wss://relay.primal.net` 查询一次。只需读取公开记录，无需账号或私钥。试着用一句话记下结果：什么情况下，你能说“我从这个中继站取回了归档中的笔记”？

| 脚本结果（退出码） | 你可以记下什么 |
| --- | --- |
| 取回且一致（0） | 收到的七个事件字段都与归档样本一致，包括正文、标签和签名。这里逐项比对的是此前已验签的样本。 |
| 读完历史记录（1） | 中继站返回了本次订阅的 `EOSE`，此前没有返回这条笔记。这只说明这次查询的结果。 |
| 查询未完成（2） | 查询超时、连接中断或响应有误。现在还无法判断能否取回这条笔记。 |
| 取回但有差异（3） | 中继站返回了事件，但至少一个字段与归档不同。保留原样本，核对差异。 |

做迁移验收时，把查询时间、中继站地址、完整事件 ID 和结果记在一起。另一个中继站可能会给出不同的结果。`EOSE` 表示这次订阅的历史记录已发完。这个短脚本得到结果后就断开连接。[NIP-01 的中继站响应说明](https://github.com/nostr-protocol/nips/blob/master/01.md#from-relay-to-client-sending-events-and-notices)

[工作室的原始公开笔记](https://njump.me/nevent1qgs9zrummn0uklfmhgv7y6tqz2axyek698nwkp6nhj6fq7gaaq2wekcpzemhxue69uhhyetvv9ujuurjd9kkzmpwdejhgqpqtyh0e0yn608g9q8qy79n9t4uwl3j7zgpd4m87x3ypw222kyrcz8q5vlt3x) · [NIP-01 的事件与签名规则](https://github.com/nostr-protocol/nips/blob/master/01.md#events-and-signatures) · [工作室与创始人](https://vaynerov.com/about#founder)

本练习在 AI 辅助下编写。样本来自工作室的公开发布记录，两个对照样本只在本地生成。
