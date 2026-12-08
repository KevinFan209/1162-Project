# ops/cogs —— Discord bot 指令模組

`../bot.py` 啟動時 `load_extension` 載入的 discord.py cog。指令都是 Discord
斜線指令（`app_commands`，輸入 `/` 選選單），不是文字前綴指令
（文字前綴 `!beerich ` 是給 bot 自己辨識訊息用，不是給使用者打指令）：

- `ops_cog.py`：分支操作，`/start`、`/restart`、`/url`、`/status`、`/branches`、
  `/stop`——實際邏輯都委派給 `../services/branch_manager.py`、
  `server_manager.py`，這裡只處理 Discord 介面（權限檢查、訊息格式、進度回報）。
- `ask_cog.py`：`/ask`，把問題丟給 `../services/llm_client.py` 問內部 LLM，
  回答時會附上 `../services/project_context.py` 產生的專案 code map。
- `issue_cog.py`：`/issue` 群組指令（`list`、`add`、`check`、`uncheck`、`edit`、
  `delete`），管理一份待辦清單，底層其實是 GitHub Issues，透過
  `../services/github_issues.py` 操作。
- `__init__.py`：空檔，純粹讓這裡是個 Python package。

## 新增一個指令模組

1. 在這裡新增 `xxx_cog.py`，寫一個繼承 `commands.Cog` 的類別。
2. 到 `../bot.py` 加一行 `await bot.load_extension("cogs.xxx_cog")`。
3. 需要共用邏輯（例如操作 git worktree、呼叫外部 API）放到 `../services/`，
   cog 本身只處理 Discord 這一層。
