# Colab on Demand

操作流程维护在 [skills/use-colab/SKILL.md](../../skills/use-colab/SKILL.md)。默认只读，只有当次明确要求在 Colab 运行具体实验时，才考虑申请资源。没有后台任务，不依赖 Mac 本地进程。

## 连接 Google 官方 MCP

先看 ChatGPT 是否已经连接同一台官方服务器。已有连接时复用它，在个人插件中引用已核实的应用绑定。不要为每个设备重复创建客户端。

1. 在 [ChatGPT 网页版的插件页](https://chatgpt.com/plugins) 打开添加自定义 MCP 服务器的界面。URL 填 `https://colaboratory.googleapis.com/mcp`，选 OAuth，展开高级设置。保留此页，复制它显示的确切回调 URL。
2. 在 [Google Cloud 个人设置](https://console.cloud.google.com/auth/overview/personal) 确认目标账号，创建 Web 应用客户端，添加上一步的回调 URI。若出现 AI agent 选项，声明此用途。本人阅读并确认相关条款。在同一项目确认已启用 [Colab API](https://console.cloud.google.com/apis/api/colaboratory.googleapis.com)。
3. 回到 ChatGPT，在安全设置中选自备客户端，填写客户端 ID 和密钥。需要运行任务时，Colab 的授权范围是 `https://www.googleapis.com/auth/colaboratory`。无需授予整盘 Drive 或 Gmail 权限。完成创建、安装和 Google 授权。不要在聊天、仓库、打包文件或日志里传递密钥。
4. Google 的个人模式按账号授权。第二个账号必须独立验证。只有宿主与 Google 的授权配置都支持时，才可在同个插件下切换连接。浏览器能切号不能证明 MCP 能切号。

## 直接打包到个人插件

已经有注册好的 Google Web 客户端时，也可以直接构建携带 MCP 声明的发布包。已有 ChatGPT 应用绑定时走上面的复用路径，同一台服务器只声明一次。

在云端构建环境使用 Python 3，环境变量 `GOOGLE_WEB_CLIENT_ID` 只填客户端 ID。先创建一个全新的私有输出目录，再从仓库根目录执行。

```sh
python3 plugins/colab-on-demand/build.py --client-id "$GOOGLE_WEB_CLIENT_ID" --output "$PRIVATE_OUTPUT/colab-on-demand.zip"
```

[构建器](build.py) 读取 [配置生成器](mcp_config.py)、[清单](plugin.json) 和通用流程，将根目录的 `mcp.json`、`plugin.json` 和 `skills/use-colab/` 打包。它只接受客户端 ID，不联网，不创建 Google 资源，不携带个人账号映射与 GitHub 绑定。维护已有私有插件时保留私有配置和当前插件身份，合入 MCP 配置并升级版本。在相应连接界面核对回调 URI 并安全配置密钥。修改 GitHub 正文不会改变 ChatGPT 的连接或安全设置。

## 无算力验收

在手机与 Mac 的全新 Work 对话分别选择同一插件，发送下面这句话。

> 只用 Google 官方 Colab MCP 调 list_runtime_specs，按 eligible 列出 GPU。禁止打开网页、使用 CLI、创建或连接运行时。没有 MCP 工具就直接说明。

查看两边实际的工具调用和返回数据，记录是否需要重新授权。每个账号单独测试。成功只证明本次连接在该客户端可用。要单独验证云端浏览器登录，另开对话只查看 Colab 账号和余额。

| 请求 | 验收点 |
| --- | --- |
| “给我写个 GPU 实验” | 不访问 Colab |
| “只用 Colab MCP 查余额” | 若无实时 CU 字段，标注未核实，不能用订阅档位估算 |
| “查两个 Colab 的卡，不要开卡” | 分别核验身份和资格，不调用任何创建或执行工具 |
| “用 Colab 2 号跑 L4”但仅有 1 号连接 | 不跨账号执行，不自行降级 |

参考 [Colab MCP 方法](https://developers.google.com/colab/api/reference/mcp)、[Google MCP 认证限制](https://docs.cloud.google.com/mcp/authenticate-mcp)、[OpenAI 插件打包](https://developers.openai.com/plugins/build/plugins) 和 [ChatGPT 自定义 MCP](https://developers.openai.com/api/docs/guides/custom-mcp-server)。
