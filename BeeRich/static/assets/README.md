# static/assets —— 靜態圖片素材

- `homepage/`：首頁（`homepage.html`）用的宣傳圖與功能圖示。
- `skyboxes/`：遊戲 3D 場景的天空盒背景圖。

路徑都是從各 HTML 檔案自己的相對路徑引用（例如 `assets/skyboxes/xxx.jpg`），
不是絕對路徑，所以**只能在對應的頁面被載入時才會生效**（例如
`homepage.html` 用 redirect 而非直接回傳內容開啟，就是為了讓這些相對路徑
能正確解析成 `/static/assets/...`，細節見 `../../main.py` 首頁路由附近的
註解）。
