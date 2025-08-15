# Multi-IPMI Web Manager

这是一个示例项目，使用 FastAPI 构建多台服务器的 IPMI 管理接口。

## 开始使用

1. 安装依赖：`pip install -r requirements.txt`
2. 启动服务：`uvicorn app.main:app --reload`
3. 使用 `/nodes` 查看配置的节点，使用 `/nodes/{node_id}/power` 进行电源操作。

IPMI 操作依赖系统中已安装的 `ipmitool`。
