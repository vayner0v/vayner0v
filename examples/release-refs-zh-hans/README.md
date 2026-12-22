# 交接包通过了验证，为什么还是找不到上线的版本？

假设你接手一个预约系统。交接清单约定要交三样东西：主分支 `main`、上线时的标签 `v1.0`，以及尚未合并的维护分支 `maintenance`。三个版本都用 `notice.txt` 记录提前多久发送提醒。今天主分支写着「提前 24 小时」。只看这行字，能签收哪一份交接包？

把三个样本下载到同一个空目录，在该目录打开终端。需要 Git 和 unzip；下载后可以断网完成练习。样本只含虚构的预约提醒。

[下载主分支快照 main.zip](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/release-refs-zh-hans/main.zip) · [下载交接包 A](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/release-refs-zh-hans/delivery-a.bundle) · [下载交接包 B](https://raw.githubusercontent.com/vayner0v/vayner0v/main/examples/release-refs-zh-hans/delivery-b.bundle)

## 先查包里有哪些版本

```sh
unzip -p main.zip notice.txt
git init -q check
git -C check bundle verify ../delivery-a.bundle
git -C check bundle verify ../delivery-b.bundle
git bundle list-heads delivery-a.bundle
git bundle list-heads delivery-b.bundle
```

两个包都能在空仓库里通过 `verify`。这一步检查包的格式和所需历史是否齐备。再看 `list-heads` 输出的名字：A 只列出 `refs/heads/main`；B 还列出了维护分支和发布标签。ZIP 可以读出当天的提醒，但拿到这个文件并不能按分支名或标签名调出另一个版本。

## 再读接手后真正用得上的文件

把两份包分别克隆到本地，再按交接清单中的名字取文件。下面的操作无需部署系统。

```sh
git clone --quiet --bare --branch main delivery-a.bundle received-a.git
git clone --quiet --bare --branch main delivery-b.bundle received-b.git
git -C received-a.git show refs/heads/main:notice.txt
git -C received-b.git show refs/heads/main:notice.txt
git -C received-b.git show refs/tags/v1.0:notice.txt
git -C received-b.git show refs/heads/maintenance:notice.txt
```

| 你要核对的版本 | ZIP 快照 | 包 A | 包 B |
| --- | --- | --- | --- |
| 交付当天的主分支 | 提前 24 小时 | 提前 24 小时 | 提前 24 小时 |
| 上线标签 `v1.0` | 无法按标签取出 | 缺少标签 | 提前 48 小时 |
| 维护分支 `maintenance` | 无法按分支取出 | 缺少分支 | 提前 36 小时 |

还有一个值得核对的细节：同名标签也可能指向别的提交。假设交付前双方单独记下了两个提交编号。运行下面两行，第一行应得到 `f90bffb9263066a1f0ac8fecce83f77c8e5a5a47`，第二行应得到 `f4051c60afeeec2f89b456292cd10ccac7371c43`。第一行取的是标签指向的提交，所以可以直接与清单中的提交编号比较。

```sh
git -C received-b.git rev-parse 'refs/tags/v1.0^{commit}'
git -C received-b.git rev-parse refs/heads/maintenance
```

就这份清单而言，只有 B 能签收。实际交接时，买方可以请维护人员在一台空机器上做同样的核对，并在清单里记录版本名、预期提交编号和实际读出的文件。生产部署和数据库恢复需要另外验收。

Edward Amirain 的 AI 助手为 Vaynerov Technologies 编写并验证了本练习。交接背景见 [Edward Amirain 的工作室文章（英文）](https://vaynerov.com/articles/private-label-is-about-the-keys)。命令和格式说明见 [Git 的 bundle 文档](https://git-scm.com/docs/git-bundle)和 [GitHub 的源码快照说明](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)。
