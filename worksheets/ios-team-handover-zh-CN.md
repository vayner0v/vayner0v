# 外包团队换人了，谁来管我们的 iOS App？

假设你经营一家维修店，请人开发了一个预约 App。工程师把测试版发到 TestFlight，你在手机上试着建了一笔预约。财务问：“下个月，谁来续订 Apple 开发者会员资格？”

可以先请店里负责 App 的同事做两项核对。在公司的 Apple 开发者账户中确认加入计划的组织名称，再在对应团队的 App Store Connect 中找到这款 App 的记录。把这两项查清后，再看这次究竟要交接什么。以下练习适用于以组织身份加入 Apple Developer Program 的团队。[Apple 的团队职能说明](https://developer.apple.com/cn/help/account/access/roles/)

| 碰到的事 | 该找谁，查什么 |
| --- | --- |
| App 已经在店方团队的账户里，只是下个版本要换一位工程师上传。 | 请店方负责管理用户的同事核对新工程师能访问哪些 App，以及分配了哪项职能。Apple 列出的可上传构建版本的职能中，包括“开发者”。[上传构建版本](https://developer.apple.com/cn/help/app-store-connect/manage-builds/upload-builds) |
| App 还在同一家公司的团队里，但现任“账户持有人”快离职了。 | 续订会员资格、代表组织接受更新后的协议，都由账户持有人负责。请现任持有人和公司确认，团队中哪位有权代表公司签订协议的员工可以接任。[转让账户持有人职能](https://developer.apple.com/cn/help/account/access/transfer-the-account-holder-role) |
| 已上架的 App 在外包公司的账户里，双方商定把它移到店方账户。 | 先核对转让条件，备份这款 App 的全部信息。如果还在使用 TestFlight，需先按 Apple 的说明结束 Beta 版测试。由转出方的账户持有人发起转让，接收方的账户持有人接受。[App 转让概述](https://developer.apple.com/cn/help/app-store-connect/transfer-an-app/overview-of-app-transfer/) |

**把结果写给财务。** 如果工程师已经演示了上传，但店方还没找到自己的 App 记录，可以这样记：“测试版已收到。店方管理员周三核对 App 归属的开发团队，再由该团队的账户持有人确认续订安排。”这样财务知道该问谁，也知道哪一步还有待确认。交接记录留在团队内部，只记角色、核对结果和下一步。

这份中文练习由 Edward Amirain 创办的 Vaynerov Technologies 在 AI 协助下编写。维修店是虚构场景。练习源自工作室关于项目启动时如何确认账户归属的文章。[工作室原文（英文）](https://vaynerov.com/articles/accounts-to-open-before-kickoff) · [创始人介绍（英文）](https://vaynerov.com/about#founder)
