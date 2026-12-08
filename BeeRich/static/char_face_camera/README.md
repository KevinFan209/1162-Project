# static/char_face_camera —— 執行期自動建立（存使用者相機截圖）

`main.py`：`CAMERA_FACE_DIR = "static/char_face_camera"` + `os.makedirs` 自動
建立。存的是 `camera.html` 用相機拍的臉部照片，給角色外觀功能用。資料夾本身
沒有被 git 追蹤（新 clone 下來不會有這個資料夾，啟動伺服器時會自動建立）。

> 目前這裡有 2 張殘留的測試截圖（開發時用相機功能留下的），不是需要保留的
> 素材，交接時可以直接刪掉，下次有人用相機功能時會自動重新產生。
