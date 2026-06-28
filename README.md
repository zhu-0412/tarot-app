# AI 塔罗占卜系统

一个基于 AI 的塔罗占卜应用，用户可以输入问题、选择牌阵，由后端随机抽牌并调用大模型生成解读。

## 技术栈

### 后端
- Python 3.10+
- FastAPI
- SQLAlchemy + SQLite
- Pydantic
- httpx (OpenAI API)

### 前端
- Vue 3
- Vite
- TypeScript
- Pinia
- Vue Router

---

## 前置要求

在运行项目之前，请确保你的电脑已安装以下软件：

### 必需软件

| 软件 | 版本要求 | 检查命令 | 安装说明 |
|------|----------|----------|----------|
| Python | 3.10+ | `python3 --version` | [python.org](https://python.org) |
| Node.js | 18+ | `node --version` | [nodejs.org](https://nodejs.org) |
| npm | 9+ | `npm --version` | 随 Node.js 安装 |

### 获取 API Key

本项目支持所有兼容 OpenAI 格式的 API，推荐以下提供商：

| 提供商 | 官网 | 推荐模型 | BASE_URL | 特点 |
|--------|------|----------|----------|------|
| 小米大模型 | [小米API](https://token-plan-cn.xiaomimimo.com) | MiMo | https://token-plan-cn.xiaomimimo.com/v1 | 国产、兼容性好 |
| DeepSeek | [deepseek.com](https://deepseek.com) | deepseek-chat | https://api.deepseek.com/v1 | 便宜、效果好、国内访问快 |
| Moonshot (Kimi) | [moonshot.cn](https://moonshot.cn) | moonshot-v1-8k | https://api.moonshot.cn/v1 | 国产、免费额度 |
| 通义千问 | [dashscope](https://dashscope.console.aliyun.com/) | qwen-turbo | https://dashscope.aliyuncs.com/compatible-mode/v1 | 阿里云、稳定 |
| OpenAI | [openai.com](https://openai.com) | gpt-4o-mini | https://api.openai.com/v1 | 效果最好、需翻墙 |

注册后，在 API Keys 页面创建新的 API Key 并复制保存。

---

## 快速开始

### 第一步：克隆/下载项目

```bash
# 如果是从 Git 克隆
git clone <repository-url>
cd taluopai

# 或者直接进入项目目录
cd /path/to/taluopai
```

### 第二步：启动后端服务

打开终端，执行以下命令：

```bash
# 1. 进入后端目录
cd backend

# 2. 创建 Python 虚拟环境
python3 -m venv venv

# 3. 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 4. 安装 Python 依赖
pip install -r requirements.txt

# 5. 配置环境变量
cp .env.example .env

# 6. 编辑 .env 文件，配置 AI 服务
# 使用文本编辑器打开 .env 文件
# 取消注释你想使用的提供商，填入 API Key
# 例如使用小米大模型：
# OPENAI_API_KEY=你的密钥
# OPENAI_BASE_URL=https://token-plan-cn.xiaomimimo.com/v1
# OPENAI_MODEL=MiMo

# 7. 启动后端服务
uvicorn app.main:app --reload --port 8000
```

**启动成功后会看到：**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**保持这个终端窗口运行，不要关闭！**

### 第三步：启动前端服务

**新开一个终端窗口**，执行以下命令：

```bash
# 1. 进入前端目录
cd frontend

# 2. 安装 Node.js 依赖
npm install

# 3. 启动前端开发服务器
npm run dev
```

**启动成功后会看到：**
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: http://xxx.xxx.xxx.xxx:3000/
```

### 第四步：访问应用

打开浏览器，访问：**http://localhost:3000**

---

## 详细执行步骤图示

```
┌─────────────────────────────────────────────────────────────┐
│                        终端 1 (后端)                         │
├─────────────────────────────────────────────────────────────┤
│  $ cd backend                                               │
│  $ python3 -m venv venv                                     │
│  $ source venv/bin/activate                                 │
│  $ pip install -r requirements.txt                          │
│  $ cp .env.example .env                                     │
│  $ nano .env  # 配置 API (如小米: OPENAI_BASE_URL)           │
│  $ uvicorn app.main:app --reload --port 8000                │
│                                                             │
│  ✅ 后端运行在 http://localhost:8000                         │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                        终端 2 (前端)                         │
├─────────────────────────────────────────────────────────────┤
│  $ cd frontend                                              │
│  $ npm install                                              │
│  $ npm run dev                                              │
│                                                             │
│  ✅ 前端运行在 http://localhost:3000                         │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                         浏览器                               │
├─────────────────────────────────────────────────────────────┤
│  访问 http://localhost:3000                                  │
│                                                             │
│  🎴 开始使用 AI 塔罗占卜系统                                 │
└─────────────────────────────────────────────────────────────┘
```

---

## 使用指南

### 1. 首页
- 查看产品介绍
- 点击「开始占卜」按钮进入占卜页

### 2. 占卜页
- 输入你想问的问题（1-500字）
- 选择一个牌阵：
  - **单张牌**：适合简单问题
  - **时间流**：了解过去、现在、未来
  - **处境分析**：分析处境并给出建议
  - **关系牌阵**：人际关系问题
- 点击「开始抽牌」

### 3. 结果页
- 观看翻牌动画
- 查看每张牌的位置、名称、正逆位
- 等待 AI 解读（约 5-10 秒）
- 查看完整的塔罗解读

### 4. 历史记录
- 查看所有占卜记录
- 点击记录查看详情
- 支持分页加载

---

## 常见问题排查

### 问题 1：后端启动失败

**错误信息：** `ModuleNotFoundError: No module named 'xxx'`

**解决方法：**
```bash
# 确保已激活虚拟环境
source venv/bin/activate

# 重新安装依赖
pip install -r requirements.txt
```

### 问题 2：前端启动失败

**错误信息：** `npm: command not found` 或 `node: command not found`

**解决方法：**
- 访问 https://nodejs.org 下载并安装 Node.js
- 安装完成后重启终端

### 问题 3：AI 解读失败

**错误信息：** 页面显示「AI 服务暂时无法使用」

**解决方法：**
1. 检查 `.env` 文件中的 `OPENAI_API_KEY` 是否正确
2. 确认 API 账户有可用额度
3. 检查网络是否能访问对应的 API 服务
4. 确认 `OPENAI_BASE_URL` 和 `OPENAI_MODEL` 配置正确

### 问题 4：端口被占用

**错误信息：** `Error: listen EADDRINUSE: address already in use :::8000`

**解决方法：**
```bash
# 查找占用端口的进程
lsof -i :8000

# 终止进程
kill -9 <PID>

# 或者使用其他端口
uvicorn app.main:app --reload --port 8001
```

### 问题 5：CORS 跨域错误

**错误信息：** 浏览器控制台显示 CORS 错误

**解决方法：**
- 确保后端服务已启动
- 前端 vite.config.ts 已配置代理
- 如果修改了端口，需要同步修改 vite.config.ts

---

## 功能说明

### 牌阵支持

| 牌阵 | 数量 | 适用场景 |
|------|------|----------|
| 单张牌 | 1张 | 每日运势、简单问题 |
| 时间流 | 3张 | 过去、现在、未来 |
| 处境分析 | 3张 | 当前处境、建议行动、可能结果 |
| 关系牌阵 | 3张 | 人际关系问题 |

### 核心流程

```
用户输入问题 → 选择牌阵 → 后端随机抽牌 → AI 解读 → 前端展示结果
```

1. 用户输入问题（1-500字）
2. 选择牌阵类型
3. 后端随机抽牌（78张中抽取，保证不重复）
4. 后端随机生成正位/逆位
5. 调用大模型生成解读
6. 前端展示结果（含翻牌动画）

### 安全特性

- ✅ 敏感问题检测（自杀、自残等）
- ✅ 速率限制（每 IP 每小时 10 次）
- ✅ AI 输出内容审核
- ✅ 合规声明展示

---

## 项目结构

```
taluopai/
├── backend/                          # Python FastAPI 后端
│   ├── app/
│   │   ├── main.py                   # FastAPI 入口
│   │   ├── database.py               # 数据库配置
│   │   ├── routers/
│   │   │   └── reading.py            # API 路由
│   │   ├── services/
│   │   │   ├── tarot_service.py      # 塔罗业务逻辑
│   │   │   └── ai_service.py         # AI 服务
│   │   ├── schemas/
│   │   │   └── reading.py            # Pydantic 模型
│   │   ├── models/
│   │   │   └── reading.py            # SQLAlchemy 模型
│   │   └── data/
│   │       ├── tarot_cards.json      # 78张塔罗牌数据
│   │       └── spreads.json          # 牌阵配置
│   ├── requirements.txt              # Python 依赖
│   └── .env.example                  # 环境变量模板
│
├── frontend/                         # Vue 3 + TypeScript 前端
│   ├── src/
│   │   ├── api/
│   │   │   └── reading.ts            # API 封装
│   │   ├── components/
│   │   │   ├── TarotCard.vue         # 塔罗牌组件
│   │   │   └── SpreadSelector.vue    # 牌阵选择组件
│   │   ├── pages/
│   │   │   ├── Home.vue              # 首页
│   │   │   ├── Reading.vue           # 占卜页
│   │   │   ├── Result.vue            # 结果页
│   │   │   └── History.vue           # 历史记录页
│   │   ├── router/
│   │   │   └── index.ts              # 路由配置
│   │   ├── stores/
│   │   │   └── reading.ts            # Pinia 状态管理
│   │   ├── types/
│   │   │   └── reading.ts            # TypeScript 类型
│   │   ├── App.vue                   # 根组件
│   │   └── main.ts                   # 入口文件
│   ├── package.json                  # Node.js 依赖
│   ├── vite.config.ts                # Vite 配置
│   ├── tsconfig.json                 # TypeScript 配置
│   └── index.html                    # HTML 入口
│
└── README.md                         # 本文件
```

---

## API 接口文档

启动后端后，访问 http://localhost:8000/docs 查看完整的 API 文档（Swagger UI）。

### 主要接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | /api/spreads | 获取牌阵列表 |
| POST | /api/readings | 创建占卜 |
| GET | /api/readings | 获取历史记录（分页） |
| GET | /api/readings/{id} | 获取占卜详情 |

### 请求示例

**创建占卜：**
```bash
curl -X POST http://localhost:8000/api/readings \
  -H "Content-Type: application/json" \
  -d '{"question": "我今年适合换工作吗？", "spread_id": "three_timeline"}'
```

---

## 环境变量说明

在 `backend/.env` 文件中配置：

| 变量名 | 必需 | 说明 | 默认值 |
|--------|------|------|--------|
| OPENAI_API_KEY | ✅ | API Key（任何兼容 OpenAI 格式的提供商） | - |
| OPENAI_BASE_URL | ❌ | API 基础 URL | https://token-plan-cn.xiaomimimo.com/v1 |
| OPENAI_MODEL | ❌ | 模型名称 | MiMo |
| DATABASE_URL | ❌ | 数据库连接 | sqlite:///./tarot.db |
| RATE_LIMIT_PER_HOUR | ❌ | 每小时请求限制 | 10 |

### 快速配置示例

**小米大模型（默认）：**
```env
OPENAI_API_KEY=你的小米API密钥
OPENAI_BASE_URL=https://token-plan-cn.xiaomimimo.com/v1
OPENAI_MODEL=MiMo
```

**DeepSeek：**
```env
OPENAI_API_KEY=sk-xxxx
OPENAI_BASE_URL=https://api.deepseek.com/v1
OPENAI_MODEL=deepseek-chat
```

**通义千问：**
```env
OPENAI_API_KEY=sk-xxxx
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
OPENAI_MODEL=qwen-turbo
```

**OpenAI：**
```env
OPENAI_API_KEY=sk-xxxx
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

---

## 开发模式

### 后端热重载

```bash
# --reload 参数会在代码修改后自动重启
uvicorn app.main:app --reload --port 8000
```

### 前端热重载

Vite 默认支持热模块替换（HMR），修改代码后浏览器会自动刷新。

### 查看数据库

```bash
# 安装 SQLite 客户端
# macOS: brew install sqlite
# Ubuntu: sudo apt install sqlite3

# 查看数据库
sqlite3 backend/tarot.db

# 常用命令
.tables                    # 查看所有表
SELECT * FROM readings;    # 查看占卜记录
.quit                      # 退出
```

---

## 生产部署

### 构建前端

```bash
cd frontend
npm run build
```

构建产物在 `frontend/dist/` 目录。

### 后端部署

```bash
# 安装生产依赖
pip install gunicorn

# 启动生产服务器
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

---

## 注意事项

1. **AI 不负责抽牌**：所有抽牌逻辑由后端程序完成，确保随机性和准确性
2. **异步处理**：AI 解读在后台异步执行，前端通过轮询获取结果
3. **合规声明**：所有页面底部必须展示合规声明
4. **敏感问题**：检测到敏感问题时，不调用 AI，直接返回心理援助信息

---

## License

MIT
