from pydantic import BaseModel, Field
from typing import Optional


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
    interpretation: Optional[Interpretation] = None
    created_at: str
    completed_at: Optional[str] = None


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
