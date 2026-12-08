# ops/services —— Discord bot 底層邏輯

`../cogs/` 只處理 Discord 介面（指令、權限、訊息格式），實際操作都在這裡：

- `branch_manager.py`：管理各分支的 git worktree，讓一個 bot 就能服務不同分支
  （建立/尋找 worktree、確認裡面有 `BeeRich/main.py`、複製 `.env`）。
- `server_manager.py`：管理 `BeeRich/` 的 uvicorn 子行程（啟動固定指令陣列、
  不經過 shell、依分支決定工作目錄）。
- `tunnel_manager.py`：管理 ngrok 隧道子行程，讓本機伺服器有公開網址。
- `project_context.py`：為 `/ask` 產生「程式碼地圖 + 最近變更」的脈絡區塊——
  AST 解析 `BeeRich/` 的路由、socket 事件、model、函式，餵給 LLM 當背景知識。
- `llm_client.py`：LLM 後端（OpenAI 相容介面）的唯讀客戶端，`/ask` 指令靠它
  問內部 LLM。
- `github_issues.py`：GitHub Issues 唯讀/寫客戶端，給 `/issue` 系列指令用。
- `channel_guard.py`：限制特定指令只能在特定 Discord 頻道使用。
- `__init__.py`：空檔，純粹讓這裡是個 Python package。

## 跟 config.py 的關係

所有環境變數（`BEERICH_DIR`、各種 token）都集中在 `../config.py` 讀取，
這裡的模組不會各自讀 `os.getenv`，是為了環境變數只有一個查詢入口。
