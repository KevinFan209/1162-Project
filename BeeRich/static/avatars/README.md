# static/avatars —— 執行期自動建立（目前無內容）

`main.py` 開頭用 `AVATAR_DIR = "static/avatars"` + `os.makedirs` 自動建立，
資料夾本身沒有被 git 追蹤（新 clone 下來不會有這個資料夾，啟動伺服器時會自動
建立）。從變數命名看應該是給玩家頭像上傳用，但目前 `main.py` 裡只有建立
這個資料夾，沒有其他程式碼實際讀寫 `AVATAR_DIR`——角色外觀目前是用
`static/js/character-face.js` 即時合成，不是上傳圖片。保留這個資料夾應該是
預留給未來功能，不是已經在用的東西。
