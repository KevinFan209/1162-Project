# ops —— BeeRich 遠端協作測試環境

這個目錄放的是**營運工具**，不是遊戲程式本身。遊戲程式在 `../BeeRich/`。

存在的理由：BeeRich 是雙人即時連線遊戲，但團隊四個人不在同一個區網，
沒辦法一起測可玩性。這裡的腳本會把本機伺服器透過 Cloudflare 隧道
開成一個公開的 HTTPS 網址，讓組員從任何地方連進來一起玩。

---

## 給主持測試的人（目前是 Kevin 的機器）

### 一次性準備

安裝 ngrok 並設定金鑰（只要做一次）：

```powershell
winget install ngrok.ngrok
ngrok config add-authtoken <你在 ngrok.com 儀表板拿到的 token>
```

> authtoken 存在 ngrok 自己的設定檔（Windows 在 `%LOCALAPPDATA%` 底下的 `ngrok/ngrok.yml`），
> 不會經過本專案的 `.env`。
>
> 固定網域預設是 `headless-clutch-mangle.ngrok-free.dev`（免費方案每個帳號一個）。
> 換帳號的話在 `ops/.env` 設 `NGROK_DOMAIN=你的網域` 即可，不必動程式。

另外確認 `..\BeeRich\.env` 存在（沒有的話依 `.env.example` 建立，填入隨機 `SECRET_KEY`）。
XAMPP 的 MySQL 也要先開起來。

### 每次要揪團測試時

```powershell
.\ops\scripts\dev-tunnel.ps1
```

腳本會依序：啟動 uvicorn（`main:sio_app`，在 `BeeRich/` 目錄下）→ 建立 Cloudflare 隧道
→ 印出網址並複製到剪貼簿。把網址貼到 Discord 給組員即可。

按 `Ctrl+C` 會一併關掉伺服器與隧道。

> **網址是固定的**，每次啟動都一樣，可以直接存書籤。
> 這是從 Cloudflare Quick Tunnel 換成 ngrok 的主因——Google OAuth 要求
> 「已授權的 JavaScript 來源」必須事先登記，而 Quick Tunnel 的隨機網址
> 永遠登記不了，導致隧道下的 Google 登入結構上不可能成功。
> 之後做了 Discord bot，就會由 bot 自動把新網址貼到頻道。

---

## 給組員

主持人會在 Discord 貼一個像這樣的網址：

```
https://headless-clutch-mangle.ngrok-free.dev/static/login.html
```

點開就能玩，**不需要安裝任何東西**。

### 幾個要知道的事

- **一定要用主持人給的 HTTPS 網址**。之前用區網 IP（`http://192.168.x.x:8000`）時，
  瀏覽器會因為不是安全來源而**完全禁止使用相機** —— 手勢和開合跳辨識都無法啟動。
  換成 HTTPS 之後這些功能才第一次能真的測到。
- 第一次進去瀏覽器會問**相機權限，請按允許**。
- 建議用 Chrome 或 Edge。
- 網址失效代表主持人把伺服器關了，在 Discord 問一下即可。

### 目前已知、還沒修的問題（測到時不用回報）

| 現象 | 原因 |
|---|---|
| 有人中途關掉分頁，另一人就卡住不動 | 後端沒有斷線處理，還在等對方 |
| 決定先後手時對方離線 → 永遠停在等待畫面 | 同上，要兩人都擲骰才會繼續 |
| 結算報表的「開合跳次數」永遠是 0 | 前端沒把這個數字送給後端 |
| 選了「25 回合」「30 回合」實際只打 20 回合 | 選單的值填錯 |
| 個人資料頁的修改功能沒反應 | 後端缺對應 API |

**其他任何問題都歡迎回報**，回報時請附上：做了什麼動作、預期什麼、實際發生什麼，
以及瀏覽器 F12 主控台的紅色錯誤訊息截圖。

---

---

## Discord bot（讓組員自己開伺服器）

不必每次都等主持人開機器，組員在 Discord 打 `/start` 就能開，`/url` 查網址。

### 指令

| 指令 | 行為 |
|---|---|
| `/start [分支]` | 啟動伺服器 + 建立隧道，回覆可直接點的遊戲網址 |
| `/restart [分支]` | 重啟伺服器，可順便換分支 |
| `/branches` | 列出所有分支，以及哪個正在服務 |
| `/url` | 只查目前網址，不改變任何狀態 |
| `/status` | 伺服器狀態、目前分支與版本、房間內玩家數、網址 |
| `/stop` | 關掉隧道與伺服器 |
| `/ask <問題>` | 問 AI 關於這個專案的問題，**只回文字** |
| `/issue list [分類] [狀態]` | 列出待辦清單（緊急/次要，預設只看待辦中） |
| `/issue add <分類> <標題> [說明]` | 新增一條待辦 |
| `/issue check <編號>` | 打勾（標記為已完成） |
| `/issue uncheck <編號>` | 取消勾選（重新開啟） |
| `/issue edit <編號> [標題] [說明]` | 編輯標題/說明 |
| `/issue delete <編號>` | 永久刪除（無法復原，不是關閉） |

### 切換分支

`/start` 與 `/restart` 的分支參數有自動完成，打字時會即時篩選；留空則沿用
目前正在服務的分支。

第一次指定某個分支時，bot 會自動用 `git worktree` 在 `PROJECT_ROOT` 底下建好
該分支的資料夾，並把 `BeeRich/.env` 複製過去。之後每次啟動都會先 `git fetch`
並快轉到遠端最新——組員 push 完，你 `/restart` 就拿到新版本。

**工作目錄有未提交的改動時會跳過更新**，改用磁碟上現有的版本並在回覆裡說明。
bot 不會 `reset --hard` 或 `checkout --`，不會動到任何人正在做的事。

> **同時只能服務一個分支。** ngrok 免費方案只允許一條隧道，8000 埠也只有一個，
> 所以切分支就是停掉舊的、起新的。

### 參數與安全性

只有 `/start`、`/restart` 的分支參數與 `/ask` 的問題會吃自由文字。

分支參數在進入 services 之前必須先通過 `branch_manager.resolve_branch()` 的
**白名單比對**——分支名要真的出現在 `git branch -r` 的結果裡，否則直接拒絕。
所有 git 指令都用 list 形式呼叫、不經過 shell，組出來的路徑還會再確認確實位於
`PROJECT_ROOT` 底下。

> 若伺服器不是 bot 啟動的，`/restart` 會明確拒絕而不會去關別人的行程。

### 待辦清單（/issue）

`/issue` 這組指令**不是自己存資料**，是包一層對 GitHub Issues 的
API 呼叫——`/issue check` 實際上是把對應的 issue 關閉，`/issue delete`
是真的呼叫 GitHub 的 GraphQL 刪除掉，不是關閉。好處是有歷史紀錄、
不會因為這台機器掛掉就整包遺失。

「緊急」對應 GitHub 標籤 `urgent`，「次要」對應 `polish`，兩個標籤
第一次用 `/issue add` 時會自動建立（不存在的話）。要用這組指令得先
在 `ops/.env` 填 `GITHUB_TOKEN`（見下方一次性設定）；沒填的話其他
指令（`/start`、`/ask` 等）完全不受影響，只有 `/issue` 系列會回報
「GITHUB_TOKEN 未設定」。

### 限制指令只能在特定頻道使用（選填）

Discord 內建的 Server Settings → Integrations → 這個 bot 的權限設定，
**沒辦法細到單一指令**——那個頁面套用的是「這個 bot 的全部指令」
共用同一組頻道/身分組規則，沒有逐一指令設定的選項（實測確認過）。
所以改在程式碼這層做限制，效果一樣但不受 Discord 介面限制：

- `CHANNEL_OPS_ID`：`/start /restart /status /branches /stop /url /ask`
  這七個指令只能在這個頻道用
- `CHANNEL_ISSUE_ID`：`/issue` 底下六個子指令只能在這個頻道用

兩個都在 `ops/.env` 設定，值是頻道 ID（開啟「進階→開發者模式」後
對頻道按右鍵「複製頻道 ID」）。**兩個都留空＝完全不限制**，維持
原本「哪個頻道都能用」的行為，不會因為沒設定就讓指令整個失效。
在不符合的頻道打指令，bot 會回覆「這個指令只能在 #頻道 使用」
（只有自己看得到）。

實作在 `services/channel_guard.py`：`ops_cog.py`／`ask_cog.py`
的指令各自掛 `@channel_guard.restrict_to(...)` 這個 check 裝飾器；
`issue_cog.py` 因為六個子指令都收在同一個 `IssueGroup` 底下，改成
覆寫 `IssueGroup.interaction_check()`，一個地方管六個指令。`bot.py`
的 `tree.on_error` 負責把 check 失敗轉成使用者看得懂的訊息——
check 失敗發生在指令本體執行「之前」，不接住的話 Discord 端會
顯示「應用程式未回應」而不是明確的錯誤原因。

### 一次性設定

1. 到 https://discord.com/developers/applications → **New Application**
2. 左側 **Bot** → **Reset Token** → 複製 token
3. 左側 **OAuth2 → URL Generator**：
   - Scopes 勾 `bot` 和 `applications.commands`
   - Bot Permissions 勾 `Send Messages`、`Embed Links`
   - 用產生的網址把 bot 邀進你們的伺服器
4. 在 Discord 設定裡開啟「進階 → 開發者模式」，對伺服器按右鍵複製伺服器 ID
5. 建立設定檔：

```powershell
Copy-Item .\ops\.env.example .\ops\.env
```

編輯 `ops\.env`，填入 `DISCORD_TOKEN` 與 `GUILD_ID`。

   要用 `/issue` 這組指令的話，另外到
   https://github.com/settings/tokens 建立一個有 `repo` 範圍的個人
   存取權杖，填進 `GITHUB_TOKEN`（不用就留空，其他指令不受影響）。

6. 安裝相依套件：

```powershell
python -m pip install -r .\ops\requirements.txt
```

### 啟動 bot

```powershell
cd ops
python bot.py
```

bot 必須跑在**裝有 MySQL 的那台機器**上（遊戲伺服器與資料庫綁在一起）。
它是主動對外連 Discord，**不需要開放任何對內的連接埠**。

關掉 bot（Ctrl+C）時會一併收掉它啟動的伺服器與隧道。

### 設計說明

**執行路徑與 LLM 路徑完全隔離。** slash 指令只能觸發四個寫死的動作，
`services/` 裡的子行程指令是固定字串陣列、不經過 shell、不接受任何來自 Discord
的字串拼接。因此即使頻道內所有人都能使用，能觸發的行為仍侷限在那四件事。

**權限取捨**：頻道內所有人皆可使用（不分身分組），所以隧道網址等同於
存取憑證。請把用得到這些指令的頻道都設為私有，不要邀請組員以外的人；
「限制指令只能在特定頻道使用」（上方一節）管的是**哪個頻道能打哪個
指令**，不是**誰能打指令**，兩者是不同的限制維度。

### 檔案結構

```
ops/
├─ bot.py                     進入點：載入 cog、同步 slash commands
├─ config.py                  集中讀取 .env
├─ requirements.txt
├─ .env.example
├─ cogs/
│  ├─ ops_cog.py              /start /restart /branches /stop /status /url
│  ├─ ask_cog.py              /ask（純文字，無執行權限）
│  └─ issue_cog.py            /issue list/add/check/uncheck/edit/delete
├─ services/
│  ├─ branch_manager.py       各分支的 git worktree（含分支名白名單）
│  ├─ server_manager.py       uvicorn 子行程（固定指令，cwd 依分支決定）
│  ├─ tunnel_manager.py       ngrok 子行程（固定網域，不需解析網址）
│  ├─ llm_client.py           LLM 後端（Open WebUI）唯讀呼叫
│  ├─ project_context.py      /ask 的脈絡：程式碼地圖＋依問題挑相關檔案/git log
│  ├─ github_issues.py        GitHub Issues API 呼叫（/issue 系列的資料層）
│  └─ channel_guard.py        指令的頻道限制（check_channel / restrict_to）
├─ scripts/dev-tunnel.ps1     不透過 bot 的手動啟動方式
├─ bin/                       選配：ngrok.exe（gitignore，裝在 PATH 也可以）
└─ logs/                      子行程記錄（gitignore）
```

### `/ask` 的問答功能

接內網的 **Open WebUI**（`ops/.env` 的 `LLAMA_BASE_URL`，目前是
`http://192.168.0.109:3000`）。⚠️ 這不是裸的 llama.cpp 伺服器，Open WebUI
需要帶 API 金鑰才能用程式呼叫——到 Open WebUI 帳號設定 → 帳號 → API 金鑰
產生一個，填進 `.env` 的 `LLAMA_API_KEY`（這是機密，不要提交進版控）。
`LLAMA_MODEL` 也強烈建議手動填：自動偵測那段邏輯是為裸 llama.cpp 寫的
（讀 `status.value=="loaded"` 這個 llama.cpp 專屬欄位），接到 Open WebUI
後很可能偵測不到或偵測錯。

適合問「結算的答對率在哪裡算的」「這個錯誤訊息是什麼意思」這類問題。

**它不能做任何事，只能回答。** `cogs/ask_cog.py` 刻意不 import
`server_manager` / `tunnel_manager`，請求 payload 也不含 `tools` / `functions`，
所以模型沒有任何工具可用。要它開伺服器，它會叫你改用 `/start`。

**請不要在 ask_cog 裡加上「讓 AI 幫你執行指令」的功能。** Discord 頻道人人可
打字，若讓 LLM 決定執行什麼，那個頻道就等同一個公開的遠端 shell。

#### 餵給模型的脈絡：地圖＋依問題挑相關檔案

`services/project_context.py` 平常只給一份「程式碼地圖」（檔案清單、
REST 路由、Socket.IO 事件、資料表欄位、函式名，加 changeLog 尾段），
**不是完整原始碼**——實測量過 token 數，整個 `BeeRich/` 約 247,000
token，用 340 tok/s 的 prefill 速度單次要 5～12 分鐘，超過 Discord
followup 15 分鐘的額度，而且長脈絡會讓問題被淹沒、回答品質下降。

在地圖之外，`build(question)` 會用問題的關鍵字（中英文都處理）跟每個
檔案的原始碼做字串比對計分，分數夠高（`_MIN_SCORE`，避免通用詞誤判）
的少數幾個檔案（`_MAX_RELEVANT_FILES`，預設 3 個）才附上**完整內容**，
其他檔案仍然只靠地圖。問題裡出現「最近」「為什麼」之類字眼時，還會
用唯讀的 `git log` 附上相關檔案的近期 commit 訊息（不含完整 diff）。

這整套挑檔案／讀內容／查 git log 都在 bot 自己的 Python 程式碼裡決定，
**LLM 本身仍然沒有任何工具可用**，跟上面「它不能做任何事」的設計前提
一致——真正讀檔案、跑 git 的是我們的程式碼，模型只是被動收到決定好
要給它的文字。

⚠️ `_MAX_RELEVANT_CHARS`（附加內容的總字數上限）是用字元數估的保守
代理值，不是精確 token 數（這個專案的檔案混雜中文/程式碼，沒有本地
tokenizer 可用）。實際要設多少，要看這個 LLM 真正配置的 context
window 大小，請登入 Open WebUI 後台或問管理那台機器的人確認後調整。

幾個實務注意事項：

- 這是**推理型模型**，思考過程會吃掉大量 token，所以 `max_tokens` 設為 2048。
  設太小會讓思考階段就用完額度、`content` 回空字串（實測 100 就會如此）。
- 回答只取 `content`；`reasoning_content` 是英文思考草稿，不會貼出來。
- 單題可能要 30 秒以上，指令會先 defer 再回覆。
- LLM 輸出一律以 `AllowedMentions.none()` 送出，避免模型輸出 `@everyone`
  時真的通知全體成員。
- Open WebUI 的網路搜尋功能是它自己後台的設定（或模型/工作區層級的
  開關），不是我們這邊的請求格式能單方面控制的，這裡不處理。
- Open WebUI 在**內網**，所以 bot 必須跑在連得到那台機器的網路環境下。
