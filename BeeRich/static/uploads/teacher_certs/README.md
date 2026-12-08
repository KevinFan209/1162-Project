# static/uploads/teacher_certs —— 執行期自動建立（目前無內容）

教師資格申請（`teacher_apply.html`）上傳的證明文件存放處。`main.py`：
`CERT_UPLOAD_DIR = "static/uploads/teacher_certs"` + `os.makedirs` 自動建立，
上傳後存取路徑是 `/static/uploads/teacher_certs/<檔名>`。資料夾本身沒有被
git 追蹤（新 clone 下來不會有這個資料夾，啟動伺服器時會自動建立）。

> 這裡可能存到真人上傳的身分/資格證明文件，交接或備份時要注意別把內容
> 當成一般素材外流。
