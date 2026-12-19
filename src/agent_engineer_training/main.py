"""应用入口：输出应用名称与当前运行环境。仅使用 Python 标准库。"""

import os

APP_NAME = "agent-engineer-training"
DEFAULT_ENV = "development"


def main() -> None:
    """读取 APP_ENV（未配置时使用 development），输出应用名称与运行环境。"""
    app_env = os.environ.get("APP_ENV") or DEFAULT_ENV
    print(f"Application: {APP_NAME}")
    print(f"Environment: {app_env}")


if __name__ == "__main__":
    main()
