# 预加载之后，游戏启动了吗？

**Edward Amirain，Vaynerov Technologies**

你在检查一个网页游戏的选关菜单。开发者工具里已经出现了 `round.mjs`，玩家却还没点“开始”。这个记录足以证明第一回合已经运行了吗？用两个按钮和两个计数器就能验证自己的判断。

## 在本机试一次

[下载实验文件（ZIP）](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/modulepreload-zh-hans/modulepreload-demo.zip)，解压后在含有 `index.html` 和 `round.mjs` 的目录打开终端。如果电脑上已有 Python 3，运行：

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

在浏览器中打开 `http://127.0.0.1:8000/`。先点“只预加载”，等页面显示“预加载已完成”，记下两项计数。接着点两次“运行一回合”，每次都记下结果。最后刷新页面，跳过预加载，直接运行一回合。结束时，在终端按 Ctrl+C 停止服务。

| 操作 | 模块顶层执行次数 | 导出函数调用次数 |
| --- | ---: | ---: |
| 只预加载，等到完成 | 0 | 0 |
| 第一次运行 | 1 | 1 |
| 第二次运行 | 1 | 2 |
| 刷新页面后，直接运行一回合 | 1 | 1 |

## 两个计数器分别看到了什么？

“只预加载”会将指向 `round.mjs` 的 `<link rel="modulepreload">` 加入页面。浏览器为稍后执行准备这个模块，并触发链接的 `load` 事件。此时模块第一行还没有运行。

“运行一回合”每次都会先执行 `await import(moduleUrl)`，再调用导出的 `playRound()`。第一次导入时，模块最上面的语句向页面发出一个事件，第一项计数加一。同一页面再次成功导入同一地址时，会复用已经执行过的模块。函数体则在每次调用时运行，所以第二项继续增加。

想知道本地服务器实际收到了几次请求？看终端里路径为 `/round.mjs` 的 GET 记录。页面上的两个计数器只记录代码执行。缓存可能会影响终端里看到的请求。重新加载页面会重置它们。

我们用 Chrome 158 和 Python 的本地 HTTP 服务试了一次。预加载完成时，服务器已经收到一次对 `/round.mjs` 的 GET 请求，页面上的两项计数都还是 0。随后连跑两回合，服务器上的这条记录仍然只有一条，导出函数却已经调用了两次。

这个问题来自工作室的一次排查。游戏目录本来只需要名称和图片，构建后的目录页却包含了游戏实现的代码。工程笔记用构建清单定位了问题。这里的小实验直接使用浏览器模块，方便你观察玩家点击前后发生的事。[工作室原文（英文）](https://vaynerov.com/articles/the-registry-that-shipped-every-game)

[HTML 标准中的 modulepreload](https://html.spec.whatwg.org/multipage/links.html#link-type-modulepreload) · [MDN 动态导入说明（简体中文）](https://developer.mozilla.org/zh-CN/docs/Web/JavaScript/Reference/Operators/import)

本练习使用了 AI 辅助编写。
