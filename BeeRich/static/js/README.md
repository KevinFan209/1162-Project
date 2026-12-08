# static/js —— 前端共用模組

這裡大部分檔案是從 `game.html` 抽出來的共用模組（抽離原因都寫在各檔案開頭：
主要是為了讓 `static/preview/` 底下的動畫預覽頁也能重用同一份邏輯，不必複製貼上）。

## 棋盤 / 3D 場景

- `board-layout.js`：26 格棋盤的座標與高度資料。
- `board-build.js`：組裝棋盤（讀 `board-layout.js` 的資料生成 3D 物件）。
- `board-terrain.js`：格子外觀——地形貼圖與裝飾物。
- `board-props.js`：功能格建築（道具店、監獄、開合跳、獎勵格）。
- `player-model.js`：角色的 3D 方塊模型。
- `minimap.js`：小地圖（2D 格子總覽），用到 `../css/minimap.css`。
- `spectator-camera.js`：觀戰者「忙碌中要不要排隊」與鏡頭目標計算。
- `spectator-animations.js`：過路費／監獄／道具偷竊動畫。
- `purchase-animation.js`：收購/加蓋土地動畫。

## 角色外觀

- `character-face.js`：角色臉部合成（`character.html`、`game.html` 共用）——
  資料庫只存「配方」（顏色＋五官 ID），這裡依配方即時合成臉部圖。
- `character-preview.js`：角色縮圖產生器（`lobby.html`、`profile.html` 共用）。

## 遊戲內 UI / 互動

- `dice-roll.js`：骰子畫面繪製。
- `decision-ui.js`：收購/加蓋決策面板。
- `quiz-ui.js`：冒險答題 UI（基礎手勢題／進階程式碼題）。
- `shop-ui.js`：道具商店 UI。
- `game-notice.js`：全螢幕通知（`showGameNotice`）＋對手斷線訊息。
- `punish-minigame.js`：開合跳處罰小遊戲的跳躍動畫。
- `flappy-bird.js`：小鳥飛小遊戲的畫面繪製與物理。

## 後台

- `admin-role-modal.js`：後台「編輯使用者角色」modal（`admin.html`）。
- `admin-stats-ui.js`：後台遊戲數據頁的統計卡/LIVE 對局列表（`game_data.html`）。

## 開發工具（給 static/preview/ 用，非正式功能）

- `transform-gizmo.js`、`dom-position-gizmo.js`：給預覽頁用的位置/旋轉調整工具
  （3D 版與 2D DOM 版），方便調整模型/UI 擺放位置後存成設定值。

## 其他

- `ngrok-fetch.js`：繞過 ngrok 免費方案的瀏覽器警告頁（請求時帶特定 header，
  讓 ngrok 不要插入警告頁），只有用 `ops/` 的 ngrok 隧道測試時才需要。
