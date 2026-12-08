# BeeRich 啟動說明

程式互動式大富翁（FastAPI + Socket.IO 後端，Three.js 前端）。

## 環境需求
- Python 3.11+
- MySQL（XAMPP 皆可），資料庫名稱 `beerich_db`
  - 沒裝過的話：到 [XAMPP 官網](https://www.apachefriends.org/) 下載安裝，開啟
    XAMPP Control Panel，把 `MySQL` 那一列按 `Start` 啟動（不需要啟動 Apache，
    本專案的網頁是由 `uvicorn` 自己提供，不是透過 XAMPP 的 Apache）。
  - 本機 XAMPP 預設帳號 `root`、無密碼，資料庫不需要手動建立——伺服器第一次
    啟動時會自動建立 `beerich_db` 跟裡面所有表格。

## 安裝
```bash
cd BeeRich
python -m venv .venv
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # 再填入實際值（Windows: copy .env.example .env）
```

## 初始化資料庫
啟動時 `models.Base.metadata.create_all` 會自動建表；種子資料請**依序**執行
（順序很重要：情境資料會覆蓋 `scenarios`，須最後跑正式情境）：
```bash
python seed_data.py            # 題庫（含 opt4）
python run_seed_scenarios.py   # 107 筆南投正式情境（含 skybox，見 seed_scenarios.sql）
python create_admin.py         # 建立管理員帳號
```
`create_admin.py` 建立的帳號固定是帳號 `admin`、密碼 `123`（見該檔案內容），
不會印在 console 訊息裡，只會顯示「建立成功」。拿這組帳密登入後角色是
`admin`。正式對外環境請登入後自行改密碼，不要繼續用預設值。

## 啟動伺服器 ⚠️ 必須指向 sio_app

> ⚠️ 啟動前先確認 `.env` 內容，具體欄位說明都在 `.env.example` 裡：
> `SECRET_KEY` 建議改成隨機字串（留著範本預設值在正式環境不安全）；
> `SENDER_EMAIL` / `SENDER_PASSWORD` 沒填對的話「忘記密碼」寄送 OTP 的功能
> 會寄不出信（登入、遊戲等其他功能不受影響）；`MOENV_API_KEY` / `CWA_API_KEY`
> / `DATABASE_URL` 都是可選填，沒填也能正常啟動，`.env.example` 裡每一項都
> 有寫清楚什麼情況才需要填。

多人同步走 Socket.IO，入口是 `sio_app`（不是 `app`）。
用 `uvicorn main:app` 或 `fastapi dev main.py` 會讓 `/socket.io` 回 404、多人流程靜默失效。
且必須在 `BeeRich/` 目錄下啟動（`StaticFiles` 與手勢標準檔為相對路徑）：

```bash
cd BeeRich
uvicorn main:sio_app --host 0.0.0.0 --port 8000
```

啟動後開 `http://<主機IP>:8000/static/login.html`。
自我檢查：`http://<主機IP>:8000/socket.io/?EIO=4&transport=polling` 應回 Socket.IO 握手字串（非 404）。

> 直接開網站根目錄 `http://<主機IP>:8000/`（不加 `/static/...`）也可以，伺服器
> 會自動 307 轉址到 `/static/homepage.html`（首頁介紹頁，上面有連去登入頁的
> 入口）；兩個起點都行，差別只是有沒有先看到首頁介紹。
>
> 如果 `--port 8000` 啟動失敗、顯示 port 已被佔用：代表這台機器已經有其他
> 程式（很可能是別人也在跑的 BeeRich 伺服器）佔用這個 port。換一個 port
> 即可，例如 `--port 8001`，啟動指令跟上面網址裡的 `8000` 一起改掉就好，
> 不影響任何功能。

## 角色與基本操作流程

系統分三種角色：`player`（一般玩家／學生，註冊預設值）、`teacher`（教師）、
`admin`（管理員）。登入後依角色導向不同首頁（邏輯見 `static/login.html` 的
`redirectByRole`）。

### 一般玩家／學生
1. 註冊 → 登入 → 進 `homepage.html` → 點進去 `lobby.html`（遊戲大廳）。
2. 在 `lobby.html` 可以：設定 Q 版角色外觀（`character.html`，非必填）、建立
   或加入房間（`modal.html` → `WaitingRoom.html` 等其他人）、看學習手冊
   （`handbook.html`）、Python 練習（`learn.html`／`question.html`）、玩法
   說明（`guide.html`）、個人資料／設定（`profile.html`／`settings.html`）、
   申請成為教師（`teacher_apply.html`）。
3. 房間人數到齊後進 `game.html` 正式遊玩：擲骰、答題、冒險格事件都是用
   攝影機手勢辨識操作；建房時人數選「1 人」會變成單裝置跟 AI 對戰。
4. 一局結束看 `results.html` 結算。

### 教師
1. 先以一般玩家身分登入，在 `lobby.html` 點「申請教師資格」
   （`teacher_apply.html`），填真實姓名、常用信箱、教學目標，並上傳身分／
   教師證明文件（限 pdf/jpg/png）。
2. 等管理員在後台審核通過：帳號 `role` 會變成 `teacher`，但這時
   `teacher_confirmed` 還是 `false`，登入仍然只會進 `homepage.html`。
3. 必須自己先在 `lobby.html` 選單點一次「教師頁面」，系統才會把
   `teacher_confirmed` 設成 `true`——之後登入才會直接進 `teacher.html`
   （這一步不會自動發生，是本系統故意設計的「教師上線」流程）。
4. `teacher.html` 教師後台可以：建立／改名／刪除班級、加入／剔除學生、
   查看個別學生的學習狀況、管理自己的題庫（`teacher_question.html`）與
   學習手冊（`teacher_handbook.html`）、設定個人資料，也可以直接到
   `lobby.html` 以一般玩家身分遊玩。

### 管理員
1. 登入後直接進 `admin.html`。
2. 可以：搜尋／管理所有使用者與角色權限、審核教師資格申請（核准或退回）、
   查看班級總覽、查看教師異動通知、編輯全站題庫（`question.html`）、編輯
   學習手冊（`handbook_admin.html`）。
3. 選單裡的 `camera.html`（影像辨識偵錯）、`game_data.html`（遊戲數據監控）
   預設隱藏（程式碼寫死 `style="display:none;"`），一般操作流程不會用到，
   是開發除錯用的入口。
4. 管理員帳號由 `python create_admin.py` 建立，見上面「初始化資料庫」。

## 備註
- 機敏設定（`SECRET_KEY` / `SENDER_EMAIL` / `SENDER_PASSWORD`）一律放 `.env`，勿寫死於程式碼。
- 前端 API 位址採 `location.hostname` 動態組出，本機與區網（平板/手機）皆通。
- `.env` 的 `CWA_API_KEY`（交通部中央氣象署開放資料 API 金鑰，申請：
  https://opendata.cwa.gov.tw/ ）跟 `MOENV_API_KEY` 一樣是可選填：
  `temperature.py` 用它查詢冒險格地點的即時氣溫，沒填或填錯時會直接回
  查不到資料，遊戲其餘功能不受影響，只是不會顯示真實氣溫。
