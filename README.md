# agent-engineer-training

AI Agent 工程师 14 周训练的统一代码仓库。当前处于 **Week 01 Day 01：工程环境初始化**，仅搭建最小可运行的 Python 工程骨架，尚未开发任何 AI Agent 功能。

## 项目说明

- 项目名：`agent-engineer-training`
- Python 包名：`agent_engineer_training`
- 目录结构：采用 `src layout`，源码位于 `src/agent_engineer_training/`
- 依赖管理：`uv`，本阶段不添加任何第三方运行时依赖（仅使用 Python 标准库）

## 环境要求

- 操作系统：Windows 11
- Python：>= 3.12（当前环境实际为 3.14.11，满足约束）
- Git：任意近期版本
- uv：任意近期版本

## 安装步骤

在项目根目录 `agent-engineer-training/` 下执行：

```powershell
# 创建虚拟环境（默认选用满足 requires-python 的解释器）
uv venv

# 安装依赖并生成/同步 uv.lock（首次运行会生成锁文件）
uv sync
```

`uv sync` 会以可编辑模式安装当前包，因此可直接运行入口模块。

## 运行方法

```powershell
# 方式一：通过 uv 运行（推荐，自动使用 .venv）
uv run python -m agent_engineer_training

# 方式二：以模块方式运行
python -m agent_engineer_training

# 方式三：可通过环境变量覆盖运行环境
$env:APP_ENV = "production"
python -m agent_engineer_training
```

未设置 `APP_ENV` 时，程序默认输出运行环境为 `development`。

## 配置说明

- `.env.example`：环境变量示例，**可提交**，仅含占位配置，不含真实秘密。
- `.env`：本地实际配置，含潜在秘密，**已被 .gitignore 忽略，禁止提交**。
- `pyproject.toml`：项目元信息与 Python 版本约束。
- `uv.lock`：由 uv 生成的依赖锁文件，保证依赖可复现，应提交到 Git。

## 当前范围

本阶段不包含 FastAPI、数据库、LLM SDK、Agent 框架、前端或 Docker，相关内容将在后续课程中逐步引入。
