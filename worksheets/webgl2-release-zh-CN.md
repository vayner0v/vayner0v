# 关掉 3D 之后，用户还能做什么？

验收一个带三维视图的网页时，可以请产品负责人先填一句话：「如果三维画面打不开，访客至少还能＿＿。」用下面两个页面试一次。Arc 可以填「看二维地图」，Backbone 可以填「了解浏览器缺少什么，并返回首页」。只检查页面能否打开，会漏掉这项区别。

## 两张可以照着用的验收单

| 打开哪个页面 | 访客要做的事 | 怎样判断通过 |
| --- | --- | --- |
| [Arc 闪电地图](https://vaynerov.com/arc) | 在没有 WebGL 2 的桌面浏览器里查看西半球，再把地图展开、收起。 | 二维地图上能辨认出地理轮廓。点地图右上角的展开按钮，再点一次收起。检查地图是否仍然可见，按钮的标签是否依次变为 `Exit fullscreen` 和 `Enter fullscreen`。 |
| [Backbone 互联网拓扑图](https://vaynerov.com/backbone) | 弄清为什么看不到网络图，然后离开这个页面。 | 三维图所在的位置出现 `This instrument needs WebGL`。点**说明卡里的** `Back to the studio`，能回到工作室首页。页首也有同名链接，测试时留意自己点的是哪一个。 |

Arc 的二维地图本身就画在一个 `canvas` 上。如果把「页面里找不到 canvas」当成所有页面的验收条件，工作正常的地图反而会被判失败。同样，手机上出现二维地图也不足以证明手机缺少 WebGL 2：Arc 本来就会在部分设备上选用二维视图。

## 怎样复查这次结果

请测试同事用一个独立的桌面 Chrome 测试配置启动浏览器，禁用 WebGL，保留 JavaScript。本次启动参数包括 `--disable-webgl` 和 `--disable-3d-apis`。在两个页面上分别打开开发者工具，在控制台运行下面这一行。新建画布可以避免已有画布选过其他绘图模式而影响结果。

```js
document.createElement("canvas").getContext("webgl2") === null
```

看到 `true` 后，再按表格逐项操作。2026 年 12 月 12 日，我们在 macOS 上用桌面尺寸的 Chrome 159 复查，两个页面都返回了 `true`。Arc 的地图上可以辨认出美洲海岸线。连续点击同一个按钮两次，其标签从 `Enter fullscreen` 变为 `Exit fullscreen`，再变回 `Enter fullscreen`。在 Backbone，点击说明卡里的链接后，浏览器打开了 `https://vaynerov.com/`。闪电数据来自 NOAA 卫星，地图由 Vaynerov Technologies 绘制。本次测试检查界面行为，没有核验闪电数量。

如果浏览器能取得 WebGL 2，之后三维场景才加载失败，请另开一条验收记录。工作室的技术笔记写到，Backbone 在这种情况下提供重试按钮，Arc 则退回二维地图。这是笔记报告的另一种测试条件，本次复查只覆盖一开始就没有 WebGL 2 的情况。

**带回自己项目的一行记录**

页面：＿＿　缺少的能力：＿＿　访客仍要完成的动作：＿＿　实际看到的结果和去向：＿＿

由 Edward Amirain 的 AI 助理为 Vaynerov Technologies 编写并复查。原始技术笔记署名 Vaynerov Technologies。[工作室技术笔记（英文）](https://vaynerov.com/articles/the-lab-without-webgl) · [MDN 对 getContext 返回值的说明](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/getContext)
