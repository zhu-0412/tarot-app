# agent.md

## 项目名称

AI 塔罗占卜系统

## 项目目标

本项目要实现一个前后端分离的 AI 塔罗占卜应用。用户可以输入自己的问题，选择牌阵，由后端完成随机抽牌和正逆位判定，再调用大模型生成塔罗解读结果，最后由前端展示抽牌结果、牌义分析和建议。

项目第一阶段目标是完成一个可运行的 MVP：

用户输入问题 → 选择牌阵 → 后端随机抽牌 → AI 解读 → 前端展示结果。

## 技术栈

前端使用：

* Vue 3
* Vite
* TypeScript
* Axios
* Vue Router
* Pinia，可选

后端使用：

* Python
* FastAPI
* Pydantic
* SQLite，第一版使用本地数据库
* SQLAlchemy，可选
* OpenAI API 或其他兼容 OpenAI 格式的大模型 API

## 项目结构

建议项目结构如下：

```text
tarot-ai-app/
├── frontend/
│   ├── src/
│   │   ├── api/
│   │   │   └── reading.ts
│   │   ├── components/
│   │   │   ├── TarotCard.vue
│   │   │   └── SpreadSelector.vue
│   │   ├── pages/
│   │   │   ├── Home.vue
│   │   │   ├── Reading.vue
│   │   │   ├── Result.vue
│   │   │   └── History.vue
│   │   ├── router/
│   │   │   └── index.ts
│   │   ├── stores/
│   │   │   └── reading.ts
│   │   ├── types/
│   │   │   └── reading.ts
│   │   ├── App.vue
│   │   └── main.ts
│   ├── package.json
│   └── vite.config.ts
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routers/
│   │   │   └── reading.py
│   │   ├── services/
│   │   │   ├── tarot_service.py
│   │   │   └── ai_service.py
│   │   ├── schemas/
│   │   │   └── reading.py
│   │   ├── models/
│   │   │   └── reading.py
│   │   ├── database.py
│   │   └── data/
│   │       ├── tarot_cards.json
│   │       └── spreads.json
│   ├── requirements.txt
│   └── .env.example
│
├── README.md
└── agent.md
```

## 核心原则

### 1. AI 不负责抽牌

不要让大模型随机生成塔罗牌。

错误做法：

```text
让 AI 帮我抽三张牌并解读。
```

正确做法：

```text
后端程序随机抽牌，后端程序决定正位或逆位，然后把确定好的牌面结果交给 AI 解读。
```

原因是大模型可能会出现重复抽牌、牌名错误、牌阵位置错误、胡编牌面等问题。抽牌必须由后端业务逻辑完成。

### 2. 后端负责业务确定性

后端需要负责：

* 加载 78 张塔罗牌数据
* 根据用户选择的牌阵确定抽牌数量
* 随机抽取不重复的牌
* 随机生成正位或逆位
* 把牌阵位置、牌名、正逆位、基础牌义组合成结构化结果
* 调用 AI 生成解读
* 保存占卜记录

### 3. AI 只负责自然语言解读

AI 需要根据以下信息生成解读：

* 用户问题
* 牌阵名称
* 每张牌的位置
* 每张牌的名称
* 每张牌的正逆位
* 每张牌的基础含义
* 固定输出格式

AI 输出不应该宣称能够确定预测未来，也不应该给出医疗、法律、投资等高风险建议。

## 第一阶段功能范围

第一版只做 MVP，不要加入过多复杂功能。

需要实现：

* 首页
* 占卜页
* 结果页
* 历史记录页
* 获取牌阵接口
* 创建占卜接口
* 获取历史记录接口
* 获取单次占卜详情接口
* 本地 tarot_cards.json 数据
* 本地 spreads.json 数据
* AI 解读服务

暂时不做：

* 用户登录
* 会员系统
* 支付功能
* 社区功能
* 分享海报
* 复杂动画
* 多轮追问
* 微信小程序适配

## 牌阵设计

第一版支持四个牌阵。

`backend/app/data/spreads.json` 格式如下：

```json
[
  {
    "id": "single",
    "name": "单张牌",
    "description": "适合每日运势、简单问题、快速指引",
    "positions": ["当前指引"],
    "card_count": 1
  },
  {
    "id": "three_timeline",
    "name": "时间流",
    "description": "适合一般问题，了解事情的过去、现在和未来发展脉络",
    "positions": ["过去", "现在", "未来"],
    "card_count": 3
  },
  {
    "id": "three_situation",
    "name": "处境分析",
    "description": "适合需要具体行动方案的问题，分析处境并给出行动建议",
    "positions": ["当前处境", "建议行动", "可能结果"],
    "card_count": 3
  },
  {
    "id": "relationship",
    "name": "关系牌阵",
    "description": "适合感情、友谊、家庭等人际关系类问题",
    "positions": ["你的状态", "对方的状态", "关系发展"],
    "card_count": 3
  }
]
```

### 字段说明

* `id`：牌阵唯一 ID
* `name`：牌阵中文名称
* `description`：牌阵适用场景说明，前端展示给用户辅助选择
* `positions`：牌阵中每个位置的含义
* `card_count`：该牌阵需要抽取的牌数，后端校验用

## 塔罗牌数据格式

标准塔罗牌共 78 张：22 张大阿卡那（Major Arcana）+ 56 张小阿卡那（Minor Arcana）。小阿卡那包含 4 个花色，每个花色 14 张牌（Ace-10 + 侍从/骑士/王后/国王）。

`backend/app/data/tarot_cards.json` 中每张牌使用以下格式：

### 大阿卡那示例

```json
{
  "id": 1,
  "name_cn": "愚者",
  "name_en": "The Fool",
  "arcana": "major",
  "number": 0,
  "suit": null,
  "court": null,
  "element": "air",
  "upright_meaning": "新的开始、自由、冒险精神、天真无邪、开放心态、对未知的信任",
  "reversed_meaning": "鲁莽行事、逃避责任、不成熟、缺乏计划、冲动决定、恐惧改变",
  "upright_keywords": ["开始", "自由", "冒险", "天真"],
  "reversed_keywords": ["鲁莽", "逃避", "冲动", "恐惧"],
  "image_url": ""
}
```

### 小阿卡那数字牌示例

```json
{
  "id": 23,
  "name_cn": "权杖一",
  "name_en": "Ace of Wands",
  "arcana": "minor",
  "number": 1,
  "suit": "wands",
  "court": null,
  "element": "fire",
  "upright_meaning": "创造力、灵感涌现、新机会降临、力量觉醒、潜力激发",
  "reversed_meaning": "延迟阻碍、缺乏方向、创意枯竭、能量分散、机会流失",
  "upright_keywords": ["创造", "灵感", "机会", "力量"],
  "reversed_keywords": ["延迟", "枯竭", "分散", "流失"],
  "image_url": ""
}
```

### 小阿卡那宫廷牌示例

```json
{
  "id": 35,
  "name_cn": "权杖骑士",
  "name_en": "Knight of Wands",
  "arcana": "minor",
  "number": null,
  "suit": "wands",
  "court": "knight",
  "element": "fire",
  "upright_meaning": "行动力强、冒险进取、热情洋溢、充满冲劲、勇往直前",
  "reversed_meaning": "冲动鲁莽、缺乏耐心、三分钟热度、方向不明、急躁冒进",
  "upright_keywords": ["行动", "冒险", "热情", "冲劲"],
  "reversed_keywords": ["冲动", "鲁莽", "急躁", "盲目"],
  "image_url": ""
}
```

### 字段说明

* `id`：牌的唯一业务 ID
* `name_cn`：中文牌名
* `name_en`：英文牌名
* `arcana`：`major`（大阿卡那）或 `minor`（小阿卡那）
* `number`：塔罗牌自身序号。大阿卡那为 0-21，小阿卡那数字牌为 1-10，宫廷牌为 null
* `suit`：花色。`wands`（权杖）、`cups`（圣杯）、`swords`（宝剑）、`pentacles`（星币）；大阿卡那为 null
* `court`：宫廷牌类型。`page`（侍从）、`knight`（骑士）、`queen`（王后）、`king`（国王）；数字牌和大阿卡那为 null
* `element`：元素属性。`fire`（火）、`water`（水）、`air`（风）、`earth`（土）。权杖=火，圣杯=水，宝剑=风，星币=土
* `upright_meaning`：正位含义，用于 AI 解读的详细描述
* `reversed_meaning`：逆位含义，用于 AI 解读的详细描述
* `upright_keywords`：正位关键词，用于前端简要展示
* `reversed_keywords`：逆位关键词，用于前端简要展示
* `image_url`：牌面图片地址，第一版可为空

## 后端接口设计

### 错误响应格式

所有接口统一错误响应格式：

```json
{
  "error": {
    "code": "INVALID_SPREAD_ID",
    "message": "不存在的牌阵类型"
  }
}
```

常见错误码：

* `INVALID_SPREAD_ID`：牌阵 ID 不存在
* `QUESTION_TOO_LONG`：问题超过 500 字
* `QUESTION_EMPTY`：问题为空
* `QUESTION_SENSITIVE`：问题包含敏感内容
* `READING_NOT_FOUND`：占卜记录不存在
* `AI_SERVICE_ERROR`：AI 服务调用失败
* `RATE_LIMITED`：请求过于频繁

### 获取牌阵列表

```http
GET /api/spreads
```

返回示例：

```json
[
  {
    "id": "single",
    "name": "单张牌",
    "description": "适合每日运势、简单问题、快速指引",
    "positions": ["当前指引"],
    "card_count": 1
  },
  {
    "id": "three_timeline",
    "name": "时间流",
    "description": "适合一般问题，了解事情的过去、现在和未来发展脉络",
    "positions": ["过去", "现在", "未来"],
    "card_count": 3
  }
]
```

### 创建占卜

```http
POST /api/readings
```

请求示例：

```json
{
  "question": "我今年适合换工作吗？",
  "spread_id": "three_timeline"
}
```

请求校验规则：

* `question`：必填，1-500 字
* `spread_id`：必填，必须是有效的牌阵 ID
* 过滤敏感问题（自杀、自残等），触发时返回 `QUESTION_SENSITIVE` 错误，附带心理援助信息

返回示例（异步模式，立即返回抽牌结果，AI 解读后台生成）：

```json
{
  "reading_id": "reading_001",
  "status": "processing",
  "question": "我今年适合换工作吗？",
  "spread": {
    "id": "three_timeline",
    "name": "时间流"
  },
  "cards": [
    {
      "position": "过去",
      "card_id": 8,
      "name_cn": "力量",
      "name_en": "Strength",
      "orientation": "正位",
      "meaning": "勇气、自信、耐心、内在力量"
    },
    {
      "position": "现在",
      "card_id": 12,
      "name_cn": "倒吊人",
      "name_en": "The Hanged Man",
      "orientation": "逆位",
      "meaning": "停滞、抗拒改变、迟迟无法行动"
    },
    {
      "position": "未来",
      "card_id": 19,
      "name_cn": "太阳",
      "name_en": "The Sun",
      "orientation": "正位",
      "meaning": "积极、清晰、成功、能量恢复"
    }
  ],
  "interpretation": null,
  "created_at": "2026-06-26T18:00:00"
}
```

AI 解读完成后（通过轮询 `GET /api/readings/{id}` 获取），`status` 变为 `completed`，`interpretation` 字段填充：

```json
{
  "reading_id": "reading_001",
  "status": "completed",
  "question": "我今年适合换工作吗？",
  "spread": {
    "id": "three_timeline",
    "name": "时间流"
  },
  "cards": ["..."],
  "interpretation": {
    "summary": "整体来看，你目前确实有换工作的想法，但现在更适合先整理目标和能力，而不是冲动行动。",
    "card_analysis": [
      {
        "position": "过去",
        "card": "力量",
        "orientation": "正位",
        "analysis": "你过去积累了足够的勇气和能力……"
      }
    ],
    "situation_analysis": "综合来看……",
    "advice": "建议你先……",
    "reminder": "塔罗解读仅用于娱乐和自我反思，不构成职业决策建议。"
  },
  "created_at": "2026-06-26T18:00:00",
  "completed_at": "2026-06-26T18:00:05"
}
```

### 获取历史记录

```http
GET /api/readings?page=1&page_size=20
```

查询参数：

* `page`：页码，默认 1
* `page_size`：每页条数，默认 20，最大 50

返回示例：

```json
{
  "total": 42,
  "page": 1,
  "page_size": 20,
  "items": [
    {
      "reading_id": "reading_001",
      "question": "我今年适合换工作吗？",
      "spread_name": "时间流",
      "status": "completed",
      "created_at": "2026-06-26T18:00:00"
    }
  ]
}
```

### 获取单次占卜详情

```http
GET /api/readings/{reading_id}
```

返回完整占卜结果（同创建占卜的最终响应格式）。

## 后端模块职责

### tarot_service.py

负责塔罗核心业务逻辑。

需要实现：

* 加载 tarot_cards.json（78 张牌）
* 加载 spreads.json
* 根据 spread_id 获取牌阵，校验 card_count
* 根据牌阵位置数量随机抽牌
* 保证抽到的牌不重复
* 为每张牌随机生成正位或逆位
* 按照牌阵位置组装结果

核心函数建议：

```python
def get_spreads() -> list[dict]:
    """获取所有牌阵列表"""
    pass

def get_spread_by_id(spread_id: str) -> dict | None:
    """根据 ID 获取牌阵，不存在返回 None"""
    pass

def draw_cards(spread_id: str) -> list[dict]:
    """
    随机抽牌。
    1. 根据 spread_id 获取牌阵，确定抽牌数量
    2. 从 78 张牌中随机抽取不重复的牌
    3. 为每张牌随机生成正位或逆位
    4. 按牌阵位置组装结果
    """
    pass

def build_card_result(card: dict, position: str, is_reversed: bool) -> dict:
    """组装单张牌的结果，包含位置、牌名、正逆位、含义"""
    pass
```

### ai_service.py

负责调用大模型 API。

需要实现：

* 读取环境变量中的 API Key 和 Base URL
* 构造 prompt
* 调用大模型
* 解析 AI 返回的 JSON，校验字段完整性
* 字段缺失时补全，字段超长时截断
* JSON 解析失败时重试一次，仍失败则返回兜底内容
* 在 AI 调用失败时返回友好的兜底结果

核心函数建议：

```python
def build_tarot_prompt(question: str, spread: dict, cards: list[dict]) -> str:
    """构造发给大模型的 prompt"""
    pass

def generate_interpretation(question: str, spread: dict, cards: list[dict]) -> dict:
    """
    调用大模型生成解读。
    1. 构造 prompt
    2. 调用大模型 API
    3. 解析 JSON 响应
    4. 校验字段完整性（summary、card_analysis、situation_analysis、advice、reminder）
    5. 字段缺失则补全默认值，字段超长则截断
    6. 解析失败重试一次，仍失败返回兜底内容
    """
    pass

def build_fallback_interpretation() -> dict:
    """AI 调用失败时的兜底解读"""
    pass

def detect_sensitive_question(question: str) -> bool:
    """
    检测问题是否包含敏感内容（自杀、自残、严重心理危机等）。
    触发时应在 advice 中引导用户寻求专业帮助。
    """
    pass
```

### reading.py

负责 FastAPI 路由。

需要实现：

* `GET /api/spreads` — 获取牌阵列表
* `POST /api/readings` — 创建占卜（异步：立即返回抽牌结果，后台生成 AI 解读）
* `GET /api/readings` — 获取历史记录（支持分页）
* `GET /api/readings/{reading_id}` — 获取单次占卜详情

注意事项：

* 所有接口需要做输入校验（Pydantic）
* `POST /api/readings` 需要校验 question 长度（1-500 字）和 spread_id 有效性
* 需要做敏感问题检测
* 需要做速率限制（每 IP 每小时最多 10 次）
* AI 解读在后台异步执行（使用 `BackgroundTasks`），不阻塞创建接口的响应

### schemas/reading.py

负责 Pydantic 数据结构定义。

```python
from pydantic import BaseModel, Field

class CreateReadingRequest(BaseModel):
    question: str = Field(..., min_length=1, max_length=500, description="占卜问题")
    spread_id: str = Field(..., description="牌阵 ID")

class CardResult(BaseModel):
    position: str
    card_id: int
    name_cn: str
    name_en: str
    orientation: str  # "正位" 或 "逆位"
    meaning: str

class SpreadInfo(BaseModel):
    id: str
    name: str

class CardAnalysis(BaseModel):
    position: str
    card: str
    orientation: str
    analysis: str

class Interpretation(BaseModel):
    summary: str
    card_analysis: list[CardAnalysis]
    situation_analysis: str
    advice: str
    reminder: str

class ReadingDetail(BaseModel):
    reading_id: str
    status: str  # "processing" | "completed" | "failed"
    question: str
    spread: SpreadInfo
    cards: list[CardResult]
    interpretation: Interpretation | None = None
    created_at: str
    completed_at: str | None = None

class ReadingSummary(BaseModel):
    reading_id: str
    question: str
    spread_name: str
    status: str
    created_at: str

class ReadingListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[ReadingSummary]

class ErrorResponse(BaseModel):
    error: dict  # {"code": "...", "message": "..."}
```

## AI Prompt 模板

后端调用大模型时，使用以下模板。注意输出格式与接口响应格式保持一致。

```text
你是一个温和、理性、具有心理陪伴风格的塔罗解读助手。

请注意：
1. 塔罗解读仅用于娱乐和自我反思。
2. 不要宣称可以确定预测未来。
3. 不要提供医疗、法律、投资等高风险建议。
4. 不要制造恐惧，不要使用绝对化表达。
5. 语气要温和、真诚、清晰。
6. 如果用户问题涉及自残、自杀、严重心理危机，请温和引导用户寻求专业心理帮助，并在 advice 中提供全国心理援助热线：400-161-9995。

用户问题：
{question}

牌阵名称：
{spread_name}

抽牌结果：
{cards_text}

请按照以下 JSON 格式输出，不要输出多余解释：

{
  "summary": "整体结论，控制在 100 字以内",
  "card_analysis": [
    {
      "position": "牌阵位置",
      "card": "牌名",
      "orientation": "正位或逆位",
      "analysis": "结合用户问题，对这张牌进行解释，50-100 字"
    }
  ],
  "situation_analysis": "结合所有牌的关联，对用户当前处境进行综合分析，100-200 字",
  "advice": "给用户的具体建议，50-100 字",
  "reminder": "温和提醒，说明塔罗仅供娱乐和自我反思"
}
```

### Prompt 注意事项

* `cards_text` 由后端程序拼接，格式示例：
  * `位置「过去」：力量（正位）— 勇气、自信、耐心、内在力量`
  * `位置「现在」：倒吊人（逆位）— 停滞、抗拒改变、迟迟无法行动`
  * `位置「未来」：太阳（正位）— 积极、清晰、成功、能量恢复`
* AI 返回的 JSON 可能格式不正确，`ai_service.py` 需要做容错处理
* `card_analysis` 数组长度应与抽牌数量一致，不一致时由后端补全或截断

## 前端页面设计

### 通用要求

* 移动端优先，响应式布局
* 牌阵在移动端纵向排列，桌面端横向排列
* 所有页面底部展示合规声明
* loading、错误、空状态都要处理

### TarotCard.vue 组件

塔罗牌展示组件，支持翻牌动画。

```vue
<props>
  card: 牌数据（name_cn, orientation, meaning 等）
  flipped: 是否已翻开（控制翻牌动画）
  orientation: 正位/逆位（控制牌的旋转角度）
</props>

<style 要点>
  - 牌面默认显示牌背，翻开后显示牌面
  - 逆位时牌面旋转 180 度
  - 使用 CSS transition 实现翻牌效果（0.6s ease）
</style>
```

### SpreadSelector.vue 组件

牌阵选择组件。

```vue
<props>
  spreads: 牌阵列表
  selected: 当前选中的牌阵 ID
</props>

<template>
  - 展示每个牌阵的 name 和 description
  - 选中状态高亮
  - 展示牌阵示意（几张牌的布局预览）
</template>
```

### Home.vue

首页负责展示产品名称和开始入口。

需要包含：

* 应用名称：AI 塔罗占卜
* 简短说明：通过塔罗牌进行自我探索和情绪反思
* 按钮：开始占卜
* 底部合规声明

### Reading.vue

占卜页负责输入问题和选择牌阵。

需要包含：

* 问题输入框（最多 500 字，显示字数统计）
* 牌阵选择组件（SpreadSelector）
* 开始抽牌按钮
* loading 状态（提交中）
* 错误提示（网络错误、校验错误等）
* 敏感问题提示（后端返回 QUESTION_SENSITIVE 时展示温和提醒）

用户点击开始后，请求 `POST /api/readings`，成功后跳转到结果页。

### Result.vue

结果页负责展示抽牌结果和 AI 解读。

需要包含：

* 用户问题
* 牌阵名称
* 每张牌的翻牌展示（TarotCard 组件，依次翻开，间隔 0.3s）
* 每张牌的位置名称
* 每张牌的正逆位标识
* 每张牌的基础含义（关键词）
* AI 解读内容（轮询获取，展示 loading 状态）
  * 整体总结
  * 逐牌分析
  * 综合分析
  * 建议
  * 温馨提示
* 返回首页按钮
* 再来一次按钮（复用当前问题和牌阵）
* 查看历史按钮

### History.vue

历史页负责展示历史占卜记录。

需要包含：

* 问题
* 牌阵名称
* 创建时间（相对时间，如"3 分钟前"）
* 状态标识（processing / completed / failed）
* 点击进入详情
* 空状态提示（"还没有占卜记录"）
* 加载更多（分页加载）

## 前端状态管理

`frontend/src/stores/reading.ts` 使用 Pinia 管理状态：

```ts
interface ReadingState {
  question: string
  selectedSpread: string | null
  currentReading: ReadingDetail | null
  history: ReadingSummary[]
  historyTotal: number
  loading: boolean
  error: string | null
}
```

状态管理职责：

* 保存当前占卜的问题和牌阵选择
* 保存当前占卜结果（含 AI 解读）
* 管理历史记录列表和分页
* 管理全局 loading 和 error 状态

## 前端请求封装

`frontend/src/api/reading.ts` 负责封装 API 请求。

```ts
// 获取牌阵列表
export function getSpreads(): Promise<Spread[]> {}

// 创建占卜
export function createReading(data: {
  question: string
  spread_id: string
}): Promise<ReadingDetail> {}

// 获取历史记录（分页）
export function getReadings(params: {
  page?: number
  page_size?: number
}): Promise<{ total: number; items: ReadingSummary[] }> {}

// 获取单次占卜详情
export function getReadingDetail(readingId: string): Promise<ReadingDetail> {}
```

类型定义建议放在 `frontend/src/types/reading.ts`：

```ts
interface Spread {
  id: string
  name: string
  description: string
  positions: string[]
  card_count: number
}

interface CardResult {
  position: string
  card_id: number
  name_cn: string
  name_en: string
  orientation: '正位' | '逆位'
  meaning: string
}

interface Interpretation {
  summary: string
  card_analysis: {
    position: string
    card: string
    orientation: string
    analysis: string
  }[]
  situation_analysis: string
  advice: string
  reminder: string
}

interface ReadingDetail {
  reading_id: string
  status: 'processing' | 'completed' | 'failed'
  question: string
  spread: { id: string; name: string }
  cards: CardResult[]
  interpretation: Interpretation | null
  created_at: string
  completed_at?: string
}

interface ReadingSummary {
  reading_id: string
  question: string
  spread_name: string
  status: 'processing' | 'completed' | 'failed'
  created_at: string
}
```

## 数据库存储

第一版使用 SQLite。

### readings 表

```sql
CREATE TABLE readings (
    id TEXT PRIMARY KEY,
    question TEXT NOT NULL,
    spread_id TEXT NOT NULL,
    spread_name TEXT NOT NULL,
    cards_json TEXT NOT NULL,
    interpretation_json TEXT,
    status TEXT NOT NULL DEFAULT 'processing',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    completed_at TIMESTAMP
);
```

字段说明：

* `id`：占卜记录唯一 ID（建议使用 UUID 或 `reading_` + 随机串）
* `question`：用户输入的问题
* `spread_id`：牌阵 ID
* `spread_name`：牌阵名称（冗余存储，避免关联查询）
* `cards_json`：抽牌结果 JSON（后端抽牌后立即写入）
* `interpretation_json`：AI 解读结果 JSON（AI 完成后写入，初始为 null）
* `status`：状态。`processing`（AI 解读中）、`completed`（完成）、`failed`（AI 调用失败）
* `created_at`：创建时间
* `completed_at`：AI 解读完成时间

第一版不做用户系统，所有记录直接存入本地数据库。

## 安全与合规要求

### 合规声明

以下声明必须在前端展示，展示位置：

* 首页底部
* 结果页底部（AI 解读下方）
* 历史记录详情页底部

```text
本产品内容仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。
```

### AI 输出禁止内容

* 绝对化预测，例如”你一定会复合””你一定会失败”
* 恐吓性表达，例如”你会遭遇灾难”
* 医疗诊断
* 法律判断
* 投资建议
* 鼓励用户做危险行为的内容

### 敏感问题处理

对于用户输入的高风险问题（自杀、自残、严重心理危机等），需要：

* 后端 `ai_service.py` 检测敏感关键词
* 检测到后不调用 AI，直接返回温和提醒和心理援助信息
* 提供全国心理援助热线：400-161-9995

### 速率限制

没有用户系统的情况下，基于 IP 做速率限制：

* 每个 IP 每小时最多 10 次占卜
* 超出限制返回 `RATE_LIMITED` 错误
* 可使用 FastAPI 中间件或 slowapi 库实现

### 内容过滤

* 用户问题最大长度 500 字
* 过滤明显的攻击性语言
* AI 输出做二次校验（检查是否包含禁止内容）

## 代码风格要求

后端要求：

* 使用 FastAPI
* 使用 Pydantic 定义请求和响应结构
* 函数命名清晰
* 业务逻辑放在 services 目录
* 路由逻辑放在 routers 目录
* 不要把所有代码写在 main.py
* 读取 API Key 时使用环境变量
* 不要把密钥写死在代码里
* AI 调用失败时需要有异常处理

前端要求：

* 使用 Vue 3 Composition API
* API 请求统一放在 api 目录
* 页面组件放在 pages 目录
* 可复用组件放在 components 目录
* 保持页面简洁
* loading、错误状态都要处理
* 不要在组件里写过多业务逻辑

## 环境变量

后端需要 `.env.example`：

```env
# AI 服务配置
OPENAI_API_KEY=your_api_key_here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini

# 数据库配置
DATABASE_URL=sqlite:///./tarot.db

# 速率限制配置
RATE_LIMIT_PER_HOUR=10
```

实际 `.env` 不要提交到 Git。

## 开发顺序

请按照以下顺序开发：

1. 创建后端 FastAPI 项目结构
2. 创建 `tarot_cards.json`（完整 78 张牌）和 `spreads.json`（4 个牌阵）
3. 实现 Pydantic schemas（`schemas/reading.py`）
4. 实现 `GET /api/spreads`
5. 实现后端随机抽牌逻辑（`tarot_service.py`）
6. 实现 `POST /api/readings`（先同步返回抽牌结果，不含 AI 解读）
7. 实现 SQLite 数据库和 models（含 status 字段）
8. 接入 AI 解读服务（`ai_service.py`），改为异步后台执行
9. 实现 `GET /api/readings`（含分页）
10. 实现 `GET /api/readings/{reading_id}`
11. 添加输入校验、敏感问题检测、速率限制
12. 创建前端 Vue3 项目
13. 实现 types 定义和 API 封装
14. 实现首页
15. 实现占卜页（含 SpreadSelector 组件）
16. 实现 TarotCard 组件（含翻牌动画）
17. 实现结果页（含轮询 AI 解读状态）
18. 实现历史记录页
19. 前后端联调
20. 补充 README 运行说明

## 验收标准

项目完成后，需要满足：

### 基础功能

* 前端可以正常启动
* 后端可以正常启动
* 首页可以进入占卜页
* 用户可以输入问题（有字数限制和提示）
* 用户可以选择牌阵（展示牌阵说明）
* 点击开始后，后端可以随机抽牌
* 抽牌结果不重复（78 张牌中抽取）
* 每张牌都有正位或逆位
* AI 可以根据抽牌结果生成解读
* 前端可以展示问题、牌阵、牌面、正逆位和解读
* 历史记录可以保存
* 历史记录可以查看详情（含分页）

### 异步处理

* 创建占卜后立即返回抽牌结果
* AI 解读在后台异步生成
* 前端轮询获取 AI 解读完成状态
* AI 调用失败时有兜底处理

### 安全合规

* 用户问题有长度限制（1-500 字）
* 敏感问题有检测和温和提醒
* 速率限制生效（每 IP 每小时 10 次）
* 合规声明在首页、结果页、历史详情页展示
* AI 输出不包含绝对化预测、恐吓性表达
* API Key 不出现在代码仓库中

### 代码质量

* 代码结构清晰，前后端职责分离
* Pydantic 校验请求和响应
* 错误响应格式统一
* loading、错误、空状态都有处理

## 重要提醒

不要一开始就做复杂功能。第一阶段只需要完成核心闭环。

核心闭环是：

```text
输入问题 → 选择牌阵 → 随机抽牌 → AI 解读 → 展示结果
```

完成核心闭环后，再考虑登录、会员、分享、小程序、支付、多轮追问等功能。
