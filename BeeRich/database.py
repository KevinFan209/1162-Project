import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 自己載入 .env，不依賴「誰先 import 這個模組」——main.py 是透過
# models.py 轉手 import 進來的，會比 main.py 自己的 load_dotenv() 更早執行；
# seed_data.py / run_seed_scenarios.py / create_admin.py 則完全沒呼叫
# load_dotenv()。這兩種情境都會讓下面讀到的 DATABASE_URL 是空的，
# 於是永遠悄悄落回預設值，不會報錯也不會有任何提示。
load_dotenv(Path(__file__).resolve().parent / ".env")

# 🏆 資料庫連線設定
#
# 預設是本機 XAMPP：帳號 root、密碼空、主機 localhost、資料庫 beerich_db。
# 直接在自己電腦跑的人不必做任何事，行為與以前完全相同。
#
# 之所以改成可由環境變數覆寫，是因為：
#   1. 在 Docker 裡「localhost」指的是容器自己，連不到資料庫服務，
#      必須改指向 compose 的服務名（例如 mysql+pymysql://root:pypoly@db/beerich_db）。
#   2. MySQL root 有設密碼的人，以前只能直接改這一行（改了容易誤 commit 進版控）。
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:@localhost/beerich_db",
)

# 建立連線引擎
# 🚀 優化重點：
# 1. pool_size: 提高基礎連線數到 20
# 2. max_overflow: 允許額外增加 30 個臨時連線
# 3. pool_timeout: 延長等待時間至 60 秒，避免瞬間併發時報錯
# 4. pool_recycle: 每半小時自動回收連線，防止 MySQL 端的斷開
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_size=20,
    max_overflow=30,
    pool_timeout=60,
    pool_recycle=1800,
    pool_pre_ping=True
)

# 建立 Session 類別
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 建立模型基底類別
Base = declarative_base()

# 🏆 FastAPI 的相依注入函式
# ⚠️ 關鍵：finally 區塊的 db.close() 絕對不能拿掉
# 它是將連線還給連線池（Pool）的唯一方法
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()