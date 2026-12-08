# static —— 前端（FastAPI StaticFiles 掛載目錄）

`main.py` 用 `StaticFiles(directory="static")` 掛載，所有 `.html`/圖片/模型都是
從這裡直接用相對路徑引用（不是透過打包工具），所以**伺服器必須在 `BeeRich/`
目錄下啟動**，相對路徑才會對（見根目錄 README「安裝與啟動」那節）。

## 主要頁面（依使用流程大致排序）

- `login.html` / `forgot.html`：登入、忘記密碼。
- `homepage.html`：未登入時的首頁（`main.py` 用 redirect 導過來，見該路由註解）。
- `lobby.html`：房間大廳。
- `character.html` / `avatar_creation_備.html`：角色外觀設定（後者是未串接的草稿）。
- `game.html`：主遊戲畫面，本專案最大、最核心的檔案，棋盤/3D場景/UI 都在這裡
  組裝（大部分邏輯已拆到 `js/`，見該資料夾 README）。
- `game_data.html`：遊戲數據/對局記錄。
- `results.html`：結算畫面。
- `profile.html` / `settings.html`：個人檔案、設定。
- `learn.html` / `question.html`：Python 學習與題庫。
- `guide.html` / `handbook.html` / `handbook_admin.html`：遊戲規則手冊
  （一般版/管理版）。
- `teacher.html` / `teacher_apply.html` / `teacher_question.html` /
  `teacher_handbook.html`：教師端功能（審核、出題、手冊）。
- `admin.html`：後台管理。
- `basic.html` / `hard.html`：難度相關頁面。
- `camera.html`：相機拍攝（角色臉部），搭配 `char_face_camera/`。
- `modal.html` / `WaitingRoom.html`：共用 modal／等待室。

## 子資料夾

- `js/`：前端共用邏輯，見該資料夾 README。
- `css/`：樣式（目前只有 `minimap.css`，大部分頁面樣式寫在各 HTML 的
  `<style>` 裡）。
- `assets/`：圖片素材（首頁宣傳圖、天空盒），見該資料夾 README。
- `models/`：角色 3D 模型（`.glb`），見該資料夾 README。
- `dice_faces/`、`outlines/`：骰子貼圖、手勢輪廓圖，見各自 README。
- `avatars/`、`char_face_camera/`、`uploads/`：使用者上傳/執行期產生的檔案，
  不是原始素材，見各自 README。
- `sounds/`：音效。

## 其他檔案

- `情境.txt`：冒險格情境文字內容的原始資料，`../seed_scenarios.sql` 會
  參考這份內容。
- `logo.jpg`、`favicon.ico`、`favicon.jpg`：品牌圖示。
