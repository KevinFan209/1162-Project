# static/assets/skyboxes —— 遊戲 3D 場景天空盒

- `sky_reward.jpg`：預設/備援天空盒（`FALLBACK_SKYBOX`），找不到對應圖時用這張。
- `workout_park.jpg`：開合跳處罰小遊戲場景用。
- `scenarios/`：依「冒險格情境」ID 命名的天空盒（`1.jpg`、`2.jpg`……對應
  `c.id`），跟這裡其他直接放在 `skyboxes/` 底下的檔案分開放，避免檔名
  （純數字）互相衝突——細節見 `../../../main.py` 裡組出 `skybox_url` 那段的註解。

全部由 `../../game.html` 用相對路徑 `assets/skyboxes/...` 載入。
