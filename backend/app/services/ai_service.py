import os
import json
import httpx
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Sensitive keywords for detection
SENSITIVE_KEYWORDS = [
    "自杀", "自残", "轻生", "死", "不想活", "结束生命",
    "suicide", "self-harm", "kill myself", "end my life",
    "割腕", "跳楼", "上吊", "服毒", "安眠药"
]


def detect_sensitive_question(question: str) -> bool:
    """
    检测问题是否包含敏感内容（自杀、自残、严重心理危机等）。
    触发时应在 advice 中引导用户寻求专业帮助。
    """
    question_lower = question.lower()
    for keyword in SENSITIVE_KEYWORDS:
        if keyword in question_lower:
            return True
    return False


def build_tarot_prompt(question: str, spread: dict, cards: list[dict]) -> str:
    """构造发给大模型的 prompt"""
    # Build cards text
    cards_text = ""
    for card in cards:
        cards_text += f"位置「{card['position']}」：{card['name_cn']}（{card['orientation']}）— {card['meaning']}\n"

    prompt = f"""你是一个温和、理性、具有心理陪伴风格的塔罗解读助手。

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
{spread['name']}

抽牌结果：
{cards_text}

请按照以下 JSON 格式输出，不要输出多余解释：

{{
  "summary": "整体结论，控制在 100 字以内",
  "card_analysis": [
    {{
      "position": "牌阵位置",
      "card": "牌名",
      "orientation": "正位或逆位",
      "analysis": "结合用户问题，对这张牌进行解释，50-100 字"
    }}
  ],
  "situation_analysis": "结合所有牌的关联，对用户当前处境进行综合分析，100-200 字",
  "advice": "给用户的具体建议，50-100 字",
  "reminder": "温和提醒，说明塔罗仅供娱乐和自我反思"
}}"""

    return prompt


async def generate_interpretation(question: str, spread: dict, cards: list[dict]) -> dict:
    """
    调用大模型生成解读。
    1. 构造 prompt
    2. 调用大模型 API
    3. 解析 JSON 响应
    4. 校验字段完整性（summary、card_analysis、situation_analysis、advice、reminder）
    5. 字段缺失则补全默认值，字段超长则截断
    6. 解析失败重试一次，仍失败返回兜底内容
    """
    prompt = build_tarot_prompt(question, spread, cards)

    # Try twice (original + 1 retry)
    for attempt in range(2):
        try:
            result = await call_openai_api(prompt)
            if result:
                # Validate and fix the result
                validated_result = validate_interpretation(result, cards)
                return validated_result
        except Exception as e:
            print(f"AI interpretation attempt {attempt + 1} failed: {e}")
            if attempt == 0:
                continue

    # All attempts failed, return fallback
    return build_fallback_interpretation()


async def call_openai_api(prompt: str) -> Optional[dict]:
    """调用 OpenAI API"""
    if not OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY not configured")

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": OPENAI_MODEL,
        "messages": [
            {"role": "system", "content": "你是一个专业的塔罗解读助手。请严格按照 JSON 格式输出。"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.7,
        "max_tokens": 2000,
    }

    async with httpx.AsyncClient(timeout=60.0) as client:
        response = await client.post(
            f"{OPENAI_BASE_URL}/chat/completions",
            headers=headers,
            json=payload,
        )
        response.raise_for_status()

    data = response.json()
    content = data["choices"][0]["message"]["content"]

    # Try to extract JSON from the response
    # Sometimes the model wraps JSON in markdown code blocks
    if "```json" in content:
        content = content.split("```json")[1].split("```")[0]
    elif "```" in content:
        content = content.split("```")[1].split("```")[0]

    return json.loads(content.strip())


def validate_interpretation(result: dict, cards: list[dict]) -> dict:
    """校验并补全解读结果"""
    # Ensure all required fields exist
    validated = {
        "summary": result.get("summary", "塔罗牌已为你解读，请参考下方详细分析。"),
        "card_analysis": result.get("card_analysis", []),
        "situation_analysis": result.get("situation_analysis", "综合来看，塔罗牌为你提供了多维度的指引。"),
        "advice": result.get("advice", "建议你结合自身情况，理性看待塔罗解读。"),
        "reminder": result.get("reminder", "塔罗解读仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。"),
    }

    # Validate card_analysis length
    if len(validated["card_analysis"]) != len(cards):
        # Rebuild card_analysis if length mismatch
        validated["card_analysis"] = []
        for card in cards:
            validated["card_analysis"].append({
                "position": card["position"],
                "card": card["name_cn"],
                "orientation": card["orientation"],
                "analysis": f"这张牌在「{card['position']}」位置，代表{card['meaning']}。",
            })

    # Truncate long fields
    validated["summary"] = validated["summary"][:200]
    validated["situation_analysis"] = validated["situation_analysis"][:500]
    validated["advice"] = validated["advice"][:300]

    for item in validated["card_analysis"]:
        item["analysis"] = item.get("analysis", "")[:300]

    return validated


def build_fallback_interpretation() -> dict:
    """AI 调用失败时的兜底解读"""
    return {
        "summary": "很抱歉，AI 解读服务暂时无法使用，请稍后再试。",
        "card_analysis": [],
        "situation_analysis": "由于 AI 服务暂时不可用，无法为你提供详细的牌面分析。你可以稍后重新查看本次占卜结果。",
        "advice": "建议你稍后再次尝试，或者参考牌面的基础含义进行自我反思。",
        "reminder": "塔罗解读仅用于娱乐和自我反思，不构成医疗、心理、法律、投资或其他专业建议。",
    }
