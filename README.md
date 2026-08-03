# IRTools Framework

IRTools 是面向 Windows 应急响应、主机排查、日志分析和取证工作的桌面工具管理框架。

本仓库是**框架源码版**，不包含第三方安全工具、内置 Python/Java 运行时、个人工具目录、日志或运行状态。完整功能说明见 [README-IRTools.md](README-IRTools.md)。

## 本地准备

1. 安装 Python 3.11 或兼容版本。
2. 执行 `python -m pip install -r requirements.txt`。
3. 在项目根目录创建 `tools`，并通过界面添加自己有权使用的工具。
4. 执行 `python main.py`。

仓库内的 VBS/BAT 便携启动脚本默认寻找项目内的 `python3` 运行时；源码方式使用时请直接执行系统 Python，或自行放置便携运行时。工具清单从空白模板开始，不会附带作者本机的工具路径。

## 许可

项目源码按 [GNU GPL v3](LICENSE) 发布。第三方工具各自适用其原始许可证，本仓库不分发这些工具。

