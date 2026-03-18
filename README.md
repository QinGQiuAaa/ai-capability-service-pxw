# AI Capability Service

一个最小可本地运行的 FastAPI 后端服务，通过统一入口执行模型能力调用，并返回标准化响应。

## 安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 启动

```bash
uvicorn app.main:app --reload
```

服务默认地址：

```text
http://127.0.0.1:8000
```

## curl 示例

`text_summary`

```bash
curl -X POST "http://127.0.0.1:8000/v1/capabilities/run" ^
  -H "Content-Type: application/json" ^
  -d "{\"capability\":\"text_summary\",\"input\":{\"text\":\"Long text content...\",\"max_length\":120},\"request_id\":\"req-001\"}"
```

`text_word_count`

```bash
curl -X POST "http://127.0.0.1:8000/v1/capabilities/run" ^
  -H "Content-Type: application/json" ^
  -d "{\"capability\":\"text_word_count\",\"input\":{\"text\":\"hello world\"}}"
```

## 测试

```bash
pytest -q
```

## 支持的 Capability

- `text_summary`
- `text_word_count`

## 设计说明

- 统一入口：`POST /v1/capabilities/run`
- 能力分发：在 `app/services.py` 中按 `capability` 分发到具体处理函数
- 标准化响应：成功和失败都返回统一结构，并包含 `request_id`、`capability`、`elapsed_ms`
