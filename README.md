# Python + pytest + Selenium 自动化测试框架

这是一个适合写进简历的 Web 自动化测试项目，覆盖 UI 自动化、API 自动化、Page Object Model、pytest fixture、参数化测试、HTML 测试报告、Postman Collection 和 GitHub Actions。

## 技术栈

- Python
- pytest
- Selenium WebDriver
- Page Object Model
- requests
- pytest-html
- Postman
- Git / GitHub Actions

## 项目结构

```text
.
├── demo_app/                 # 本地演示网页和 API 服务
├── pages/                    # Page Object 页面封装
├── tests/
│   ├── ui/                   # Selenium UI 自动化测试
│   └── api/                  # API 自动化测试
├── test_data/                # 测试数据
├── postman/                  # Postman 接口测试集合
├── reports/                  # pytest-html 测试报告输出目录
├── conftest.py               # pytest fixture：driver、测试数据、API server
├── pytest.ini
└── requirements.txt
```

## 本地运行步骤

### 1. 创建虚拟环境

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
# Windows: .venv\Scripts\activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 运行所有测试

```bash
pytest
```

### 4. 只运行 API 测试

```bash
pytest -m api
```

### 5. 只运行 UI 测试

```bash
pytest -m ui
```

### 6. 查看测试报告

运行后打开：

```text
reports/report.html
```

## 浏览器说明

默认使用 Chrome headless 模式。你需要本机安装 Chrome 浏览器。Selenium 4 会优先使用 Selenium Manager 自动处理 driver。

切换 Edge：

```bash
BROWSER=edge pytest -m ui
```

关闭无头模式：

```bash
HEADLESS=false pytest -m ui
```

## Postman Collection

先启动本地 API：

```bash
python demo_app/api_server.py
```

然后把下面文件导入 Postman：

```text
postman/demo_api_collection.json
```

## 简历写法参考

**基于 Python + pytest + Selenium 的 Web 自动化测试框架**

- 基于 Python、pytest、Selenium 搭建 Web 自动化测试框架，实现登录、搜索、表单提交等核心场景自动化测试。
- 使用 Page Object Model 封装页面元素和操作方法，提高脚本复用性和可维护性。
- 结合 pytest fixture、参数化测试与断言机制，实现正向、异常、边界场景覆盖，并生成 HTML 测试报告。
- 使用 requests 编写 API 自动化测试，覆盖登录、健康检查、商品搜索等接口；补充 Postman Collection 便于手工调试和接口验证。
- 通过 GitHub Actions 配置持续集成流程，在代码提交后自动运行 API/UI 测试。

## 可继续优化方向

- 增加 Allure 报告
- 增加日志模块和失败截图
- 增加 Docker 一键运行环境
- 增加真实网站或开源系统的测试用例
- 增加 Jenkins Pipeline
