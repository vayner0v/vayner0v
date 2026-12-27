# Edward Amirain 与 Vaynerov Technologies

[繁體中文 · 工作室與報名表改版練習](README.zh-Hant.md)

我是 Edward Amirain，软件工程师。2024 年 1 月，我创办了 Vaynerov Technologies。我们为客户开发移动应用、网页平台和 AI 产品。软件以客户自己的品牌上线，云服务账号由客户持有。[工作室与创始人介绍（英文）](https://vaynerov.com/about#founder)

[简体中文练习目录](examples/README.md#简体中文)

## 读年度回顾：地图上的一个点在哪里？

Vaynerov Technologies 的[2026 年公开项目回顾（英文）](https://vaynerov.com/articles/the-year-in-public)里有两颗可以转动的地球。假设你要为一张截图写图注：同样是地图上的一个点，它在天空、地面，还是地下？

- 在闪电地图 [Arc](https://vaynerov.com/arc) 上挑一个闪光点。卫星从轨道上看云顶，坐标标的是闪光在观测图像中的中心。图注可以写“卫星在这一带观测到闪光”；仅凭这个点，无法判断闪电击中了哪栋楼。[Arc 的观测原理（英文）](https://vaynerov.com/articles/arc-is-live)
- 在地震图 [Tremor](https://vaynerov.com/tremor) 上看地球的剖面。每个点按美国地质调查局目录给出的震源深度放置。写图注时可以留两个空：“震中在＿＿附近，震源深约＿＿公里。”把第二个空补上，读者就知道为什么点会出现在地球内部。[Tremor 怎样画出震源深度（英文）](https://vaynerov.com/articles/tremor-is-live)

年度回顾由 Vaynerov Technologies 发布于 2026 年 12 月 27 日。本节中文读图练习由创始人 Edward Amirain 的 AI 助手编写。

## 看一个实际项目

White Knight Auction 的竞拍者可以从图录进入在线竞拍厅，在浏览器里出价。拍卖师和记录员看到的是同一场拍卖的数据。我们为这家拍卖行设计、开发并运营这套平台。[项目案例（英文）](https://vaynerov.com/work/white-knight-auction) · [拍卖行对开发团队的介绍（英文）](https://whiteknightauction.com/about)

## 怎样把一个想法说清楚？

不用先写一份完整的需求文档。挑一个每天都会发生的场景，说清楚谁在操作、现在怎么做、哪里容易出错，以及怎样判断问题解决了。

以一家虚构的维修店为例，可以这样写给开发团队：

> 我们有两家门店，共用一位上门维修师傅。现在两边的前台各记一本预约簿。如果两家门店的前台同时给不同的客户预约周三上午十点，系统只能确认其中一单，并告诉另一家门店这个时段已被占用。谁有权改期，我们还没定。

有了这几句话，团队就能讨论一个具体问题：两家门店同时提交预约，各自应该看到什么？至于改期规则，可以先列为待定事项。[项目需求简表（英文，可下载填写结果）](https://vaynerov.com/resources/project-brief.html)

- **项目已经开工，要改需求？** 用[中英双语需求变更单](https://github.com/vayner0v/vayner0v/blob/main/worksheets/scope-change-zh-en.md)写下哪些情况受影响、怎样验收、由谁批准。
- **外包工程师换人，谁来续订 Apple 开发者会员资格？** 对照[iOS App 交接的三个场景](worksheets/ios-team-handover-zh-CN.md)，分清谁能上传新版、谁代表公司续订，以及什么时候需要转让 App。
- **网址输错后，“返回首页”会把人带到哪里？** [用同一个德语网址做两次验收](worksheets/localized-404-zh-CN.md)，对照脚本开启和关闭时的提示、返回链接，以及点击后实际经过的网址。
- **页面上的小字怎么验收？** 在[文字对比度练习](https://vaynerov-text-contrast-zh.easy-luck-0377.chatgpt.site)里，把卡片背后的底色从黑色换成白色。整张卡片半透明时，文字对比度从约 5.3∶1 降到约 4.0∶1，低于本例 16 像素普通正文所需的 4.5∶1。验收时，记下字号、底色和实测对比度。
- **准备交接软件？** 可以请接手的同事按[版本发布交接练习（含简体中文）](https://gist.github.com/vayner0v/6e6765cc144f87b2d9fbd35219bd2f13)在测试环境里改一个错字，再一起确认谁能批准发布、出了问题如何恢复到上一版。
- **同一个 gzip 文件，为什么 Python 有时只读到第一行？** [两个 .gz 文件拼在一起，第二行还读得到吗？](https://github.com/vayner0v/vayner0v/blob/main/examples/gzip-members-zh-hans/README.md) 用“预约”和“归还”两条记录演示怎样找到导入程序漏读的那一行。

## 工作室实验室

**游戏测试时，只记地图种子够吗？** 在[两张地图的重放练习](https://vaynerov-seed-replay-zh.easy-luck-0377.chatgpt.site)里先比较两个相同版本，再让对照版本多取一个随机数。用同一个种子重放，看看有多少地块变了。没有网络时也能复测：提前打开[单文件离线版](worksheets/map-replay.zh-CN.html)，点击文件页右上角的“Download raw file”下载。用浏览器打开保存的 HTML 文件，练习结束后可把测试记录保存为 TXT，交给同事复测。

**浏览器打不开三维视图时，怎么验收交付？** 用[两张中文验收单](worksheets/webgl2-release-zh-CN.md)分别检查 Arc 的二维地图能否操作，以及 Backbone 的说明卡能否带访客返回首页。

**Sleight 的记忆实验，换一种语言要换哪些词？** 在 [Sleight（英文）](https://vaynerov.com/sleight) 里选一个图案，写下理由，结束后可以对照当时的记录，回看自己写的那句话。实验里还有一组要记住的词。一个词会让人联想到什么，各种语言并不一样。我们为每种语言分别选词。[开发笔记（英文）](https://vaynerov.com/articles/sleight-is-live)解释了西班牙语、德语等版本的词表是怎么来的。

**Driftdock：松开 E 键后，稳定辅助有什么用？** 打开[工作室的飞船停靠游戏（英文）](https://vaynerov.com/games/driftdock)，保留默认开启的稳定辅助（Stability assist），点「Start shift」。短按 E 后松开，不碰推进键，看右侧 ROT 条上的亮点。点暂停，再选「Quit to menu」，关掉稳定辅助，用相同的按法再试一次。我们在桌面版 Chrome 里试玩时，开启辅助的那一局，亮点更快回到了中线附近。ROT 显示飞船的转速，VEL 显示它的移动速度。[在 Yokily 游戏屋查看中文操作说明](https://yokily.com/g/1000067/)

<details>
<summary>船头转向后，按 D 会往哪边加速？</summary>

1. 在[英文版 Driftdock](https://vaynerov.com/games/driftdock) 的开始菜单打开稳定辅助，点「Start shift」。先不转向，按住 D 约半秒再松开，记下右侧 VEL 小圆表的指针朝向。
2. 按 P 暂停，选「Restart shift」。这次先按 E，让船头明显转向。松开 E，再按住 D 约半秒，看同一根指针。

两次按 D，飞船都向画面右侧加速。船头改变的是对接口的朝向。VEL 指针显示飞船此刻往哪儿滑，旁边的数字显示速率。开局时飞船已经略微向右上方漂移，所以按 D 后，指针可能仍稍稍向上。

用游戏的物理模拟做同样的对照：两艘飞船按 D 前的朝向相差约 81 度，初速度相同。各向右推进半秒后，两者的速度大小和方向都相同。

</details>

<details>
<summary>怎样用键盘刹车、切换全屏？</summary>

在[英文版 Driftdock](https://vaynerov.com/games/driftdock) 里点「Start shift」，按住 D 给飞船加速。松开 D，再按住空格键，看速度表 VEL 上的数字。Edward Amirain 的 AI 助手在桌面版 Chrome 159 的窗口模式下试玩第一关时，速度从 1.58 降到 0.06 u/s，页面没有滚动。

要切换全屏，用 Tab 或 Shift+Tab 把焦点移到「Fullscreen」按钮，再按 Enter。飞行中，即使焦点在这个按钮上，空格键仍然用来刹车。退出时，在「Exit fullscreen」按钮上按 Enter；这次试玩中，退出后游戏随即暂停。

</details>

**对准的一刻，飞船还在转吗？** 工作室用同一套对接规则训练模拟飞船。20 次训练中，有 15 次以快速旋转的策略为主。飞船一边慢慢靠近，一边快速旋转，让对接口在判定的那一刻恰好对准。工作室把其中一个飞行策略放回游戏里重放，游戏判定对接成功。如果飞船刚好对准一个静止的接口，并保持每秒 138 度的转速，十分之一秒后就会转过 13.8 度，已经超过 8 度的对准范围。这个算例说明为什么验收时还要看转速。[查看工作室的模拟条件和结果（英文）](https://vaynerov.com/loophole#spin)

[台北跨年时，去哪个目录找卫星观测？（繁体中文）](worksheets/goes-taipei-midnight.zh-Hant.md) 从 NOAA 的两个闪电观测文件入手，把台北的午夜换算成 UTC，再从文件名读出观测开始、结束和文件创建的时间。

在 RSS 阅读器中添加[工作室的英文订阅源](https://vaynerov.com/articles/rss.xml)，就能读到最近十篇文章的全文。

想聊聊你的项目？可以到[工作室联系页（英文）](https://vaynerov.com/contact)告诉我们，你希望谁能完成哪件事。

本页在 AI 协助下整理。 [Deutsch](README.de.md)
