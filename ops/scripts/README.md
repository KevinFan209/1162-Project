# ops/scripts —— 輔助腳本

- `dev-tunnel.ps1`：一鍵啟動本機測試環境的 PowerShell 腳本。依序啟動 uvicorn
  （`main:sio_app`，工作目錄在 `../../BeeRich/`）→ 建立 ngrok 隧道 → 印出並複製
  公開網址。用法與細節見 `../README.md`「給主持測試的人」那一節，這裡不重複。
  `Ctrl+C` 會一併關掉伺服器與隧道。log 會寫到
  `%TEMP%\beerich-ops\`，方便排查問題時查看。
