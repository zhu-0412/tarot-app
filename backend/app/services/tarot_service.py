import json
import random
from pathlib import Path
from typing import Optional


# Load data files
DATA_DIR = Path(__file__).parent.parent / "data"

with open(DATA_DIR / "tarot_cards.json", "r", encoding="utf-8") as f:
    TAROT_CARDS = json.load(f)

with open(DATA_DIR / "spreads.json", "r", encoding="utf-8") as f:
    SPREADS = json.load(f)


def get_spreads() -> list[dict]:
    """获取所有牌阵列表"""
    return SPREADS


def get_spread_by_id(spread_id: str) -> Optional[dict]:
    """根据 ID 获取牌阵，不存在返回 None"""
    for spread in SPREADS:
        if spread["id"] == spread_id:
            return spread
    return None


def draw_cards(spread_id: str) -> list[dict]:
    """
    随机抽牌。
    1. 根据 spread_id 获取牌阵，确定抽牌数量
    2. 从 78 张牌中随机抽取不重复的牌
    3. 为每张牌随机生成正位或逆位
    4. 按牌阵位置组装结果
    """
    spread = get_spread_by_id(spread_id)
    if not spread:
        raise ValueError(f"不存在的牌阵类型: {spread_id}")

    card_count = spread["card_count"]
    positions = spread["positions"]

    # Randomly select cards without replacement
    selected_cards = random.sample(TAROT_CARDS, card_count)

    # Build results
    results = []
    for i, card in enumerate(selected_cards):
        is_reversed = random.choice([True, False])
        result = build_card_result(card, positions[i], is_reversed)
        results.append(result)

    return results


def build_card_result(card: dict, position: str, is_reversed: bool) -> dict:
    """组装单张牌的结果，包含位置、牌名、正逆位、含义"""
    orientation = "逆位" if is_reversed else "正位"
    meaning = card["reversed_meaning"] if is_reversed else card["upright_meaning"]

    return {
        "position": position,
        "card_id": card["id"],
        "name_cn": card["name_cn"],
        "name_en": card["name_en"],
        "orientation": orientation,
        "meaning": meaning,
    }
