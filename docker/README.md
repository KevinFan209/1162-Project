# docker —— 容器進入點腳本

放 `entrypoint.sh`：容器啟動時真正執行的進入點，被根目錄 `Dockerfile` 的
`ENTRYPOINT` 指到這裡，不是 docker-compose 的服務定義本身（那在根目錄
`docker-compose.yml`）。

## entrypoint.sh 做的事

容器啟動時依序：等 MariaDB 容器 ready → 跑資料庫 migration/seed →
啟動 `uvicorn main:sio_app`（工作目錄在 `BeeRich/`）。細節請直接看檔案內容，
註解已經寫在腳本裡，這裡不重複。

## 跟其他 docker 檔案的關係

- `../Dockerfile`：build image，`COPY` 這個資料夾進容器。
- `../docker-compose.yml`：定義 `app` + `db` 服務、環境變數、volume。
- `../DOCKER.md`：完整的 Docker 使用說明（怎麼 build、啟動、常見問題）。
