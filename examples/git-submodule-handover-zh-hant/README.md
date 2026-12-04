# 主專案還原了，箱子上的標籤是哪一版？

Edward Amirain · Vaynerov Technologies

假設倉庫要重印一批舊標籤。當時的欄名是「箱號」，後來才改成「周轉箱編號」。主專案把標籤當成 Git 子模組，兩邊各有自己的版本紀錄。接手的人拿到備份後，怎麼確認印出來的會是舊版？

這裡有兩個專為練習建立的小型儲存庫。把 [app.bundle（主專案）](./app.bundle?raw=1) 和 [labels.bundle（標籤元件）](./labels.bundle?raw=1) 下載到同一個新資料夾，在裡面開啟終端機。接下來的操作可以離線完成。以下指令已在 macOS 的 sh 與 Git 2.54.0 測試。

## 先只還原主專案

```sh
git clone --branch main ./app.bundle app
git -C app bundle verify "$PWD/app.bundle"
git -C app ls-tree HEAD -- shared/labels
git -C app submodule status -- shared/labels
```

主專案的 bundle 通過 Git 檢查。這時打開 `app/shared/labels/`，裡面還沒有 `label.txt`。看最後兩行輸出。第一行的 `160000 commit` 是指向子模組某次提交的紀錄，後面接著完整識別碼。第二行以 `-` 開頭，表示子模組尚未初始化。主專案能指出當時用哪一版，標籤文字則保存在另一個儲存庫。

## 把第二份備份放回來

```sh
git clone --branch main ./labels.bundle app/shared/labels
cat app/shared/labels/label.txt
```

現在讀到的是「周轉箱編號」。兩份備份都能打開，為什麼印出來還會錯？因為剛才選了標籤元件的 `main` 分支，它已經比主專案記錄的版本多了一次修改。

## 用主專案記下的版本驗收

```sh
git -C app submodule update --init --no-fetch --checkout -- shared/labels
cat app/shared/labels/label.txt
pin=$(git -C app rev-parse HEAD:shared/labels)
actual=$(git -C app/shared/labels rev-parse HEAD)
test "$pin" = "$actual" && printf '%s\n' '子模組版本一致'
```

這次應該讀到「箱號」，接著看到「子模組版本一致」。前者是倉庫同事能辨認的結果，後者能讓工程團隊核對完整的提交識別碼。這次切換用到的舊提交已經在 `labels.bundle` 裡。

交接時，可以把兩個提交識別碼和讀到的欄名寫進同一筆驗收紀錄，讓下一位接手的人照著核對。這個練習只涵蓋一個子模組。正式專案的建置、資料庫還原和部署權限需要各自驗證。

這個練習延伸自我在 Vaynerov 寫的[軟體交接與客戶對系統的掌控權](https://vaynerov.com/articles/private-label-is-about-the-keys)。Git 官方文件說明了 [bundle 能驗證的內容](https://git-scm.com/docs/git-bundle)、[子模組與主儲存庫的關係](https://git-scm.com/docs/gitsubmodules)，以及 [submodule status 和 update 的行為](https://git-scm.com/docs/git-submodule)。
