# 🚀 API_Auto_Framework (接口自动化测试框架)

本项目是一套基于 **Python + Pytest + Requests + Allure** 异步/同步高内聚设计的接口自动化测试框架核心底座。适用于大厂商业级业务回归测试、线上接口无人值守巡检等实战场景。

## 🌟 核心技术亮点与架构设计
* **高内聚低耦合**：环境资产（Base URL、超时时间）与核心代码彻底分离，通过 `YAML` 全局配置加载器实现一键秒级切换环境。
* **数据驱动测试 (DDT)**：测试用例场景与底层逻辑解耦，通过外部 `JSON` 文件喂数据，结合 `@pytest.mark.parametrize` 动态生成测试用例，实现单脚本全场景极限轰炸。
* **商业级业务流转**：通过 Pytest 类变量拦截，实现上游接口动态捕获资产（如 ID、Token），并无缝流转至下游接口，闭环模拟真实业务流。
* **大厂级健壮性**：底层封装统一的网络请求发动机，内置强制清空代理机制，完美规避本地代理/梯子导致的网络卡死与断流问题。
* **华丽的可视化门面**：集成 `Allure` 报表系统，并利用 `pytest.ini` 官方补丁深度消灭了 Windows 平台下特有的 Unicode 中文乱码（`\u5f02\u5e38`），输出 100% 纯绿、纯中文的漂亮大饼图。

## 📂 项目目录结构
```text
API_Auto_Framework/
├── config/             # 配置文件与测试数据集
│   ├── config.yaml     # 全局环境配置
│   └── login_data.json # 数据驱动-场景测试数据
├── tests/              # 测试用例目录
│   └── test_auth.py    # 链式流转与数据驱动核心用例
├── utils/              # 核心公共组件
│   ├── config_loader.py# YAML配置加载器
│   └── request_client.py# 核心网络请求发动机 (统一日志对账单)
├── .gitignore          # Git 提交忽略配置
├── conftest.py         # 项目寻路顶层配置
├── pytest.ini          # Pytest 全局控制与中文乱码补丁
└── README.md           # 本项目自述说明书