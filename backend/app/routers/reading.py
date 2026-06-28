import uuid
import json
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.database import get_db
from app.models.reading import Reading
from app.schemas.reading import (
    CreateReadingRequest,
    ReadingDetail,
    ReadingListResponse,
    ReadingSummary,
    SpreadInfo,
    CardResult,
    ErrorResponse,
)
from app.services import tarot_service, ai_service

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)


@router.get("/spreads")
async def get_spreads():
    """获取牌阵列表"""
    return tarot_service.get_spreads()


@router.post("/readings", response_model=ReadingDetail)
@limiter.limit("10/hour")
async def create_reading(
    request: Request,
    body: CreateReadingRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
):
    """创建占卜"""
    # Validate spread_id
    spread = tarot_service.get_spread_by_id(body.spread_id)
    if not spread:
        raise HTTPException(
            status_code=400,
            detail={"error": {"code": "INVALID_SPREAD_ID", "message": "不存在的牌阵类型"}},
        )

    # Check for sensitive question
    if ai_service.detect_sensitive_question(body.question):
        raise HTTPException(
            status_code=400,
            detail={
                "error": {
                    "code": "QUESTION_SENSITIVE",
                    "message": "检测到您的问题可能涉及心理危机。如果您正在经历困难，请拨打全国心理援助热线：400-161-9995。塔罗解读无法替代专业心理帮助。",
                }
            },
        )

    # Draw cards
    cards = tarot_service.draw_cards(body.spread_id)

    # Create reading record
    reading_id = f"reading_{uuid.uuid4().hex[:12]}"
    now = datetime.now()

    reading = Reading(
        id=reading_id,
        question=body.question,
        spread_id=body.spread_id,
        spread_name=spread["name"],
        cards_json=json.dumps(cards, ensure_ascii=False),
        status="processing",
        created_at=now,
    )

    db.add(reading)
    await db.commit()

    # Start AI interpretation in background
    background_tasks.add_task(
        generate_ai_interpretation,
        reading_id=reading_id,
        question=body.question,
        spread=spread,
        cards=cards,
    )

    # Build response
    return ReadingDetail(
        reading_id=reading_id,
        status="processing",
        question=body.question,
        spread=SpreadInfo(id=spread["id"], name=spread["name"]),
        cards=[CardResult(**card) for card in cards],
        interpretation=None,
        created_at=now.isoformat(),
        completed_at=None,
    )


async def generate_ai_interpretation(
    reading_id: str,
    question: str,
    spread: dict,
    cards: list[dict],
):
    """后台任务：生成 AI 解读"""
    from app.database import async_session

    async with async_session() as db:
        try:
            # Generate interpretation
            interpretation = await ai_service.generate_interpretation(
                question=question,
                spread=spread,
                cards=cards,
            )

            # Update reading record
            result = await db.execute(select(Reading).where(Reading.id == reading_id))
            reading = result.scalar_one_or_none()

            if reading:
                reading.interpretation_json = json.dumps(interpretation, ensure_ascii=False)
                reading.status = "completed"
                reading.completed_at = datetime.now()
                await db.commit()

        except Exception as e:
            print(f"AI interpretation failed for {reading_id}: {e}")
            # Mark as failed
            result = await db.execute(select(Reading).where(Reading.id == reading_id))
            reading = result.scalar_one_or_none()

            if reading:
                reading.status = "failed"
                reading.completed_at = datetime.now()
                await db.commit()


@router.get("/readings", response_model=ReadingListResponse)
async def get_readings(
    page: int = 1,
    page_size: int = 20,
    db: AsyncSession = Depends(get_db),
):
    """获取历史记录"""
    # Validate pagination
    if page < 1:
        page = 1
    if page_size < 1 or page_size > 50:
        page_size = 20

    # Get total count
    count_result = await db.execute(select(func.count(Reading.id)))
    total = count_result.scalar()

    # Get readings with pagination
    offset = (page - 1) * page_size
    result = await db.execute(
        select(Reading)
        .order_by(Reading.created_at.desc())
        .offset(offset)
        .limit(page_size)
    )
    readings = result.scalars().all()

    # Build response
    items = []
    for reading in readings:
        items.append(
            ReadingSummary(
                reading_id=reading.id,
                question=reading.question,
                spread_name=reading.spread_name,
                status=reading.status,
                created_at=reading.created_at.isoformat(),
            )
        )

    return ReadingListResponse(
        total=total,
        page=page,
        page_size=page_size,
        items=items,
    )


@router.get("/readings/{reading_id}", response_model=ReadingDetail)
async def get_reading_detail(
    reading_id: str,
    db: AsyncSession = Depends(get_db),
):
    """获取单次占卜详情"""
    result = await db.execute(select(Reading).where(Reading.id == reading_id))
    reading = result.scalar_one_or_none()

    if not reading:
        raise HTTPException(
            status_code=404,
            detail={"error": {"code": "READING_NOT_FOUND", "message": "占卜记录不存在"}},
        )

    # Parse JSON fields
    cards = json.loads(reading.cards_json)
    interpretation = json.loads(reading.interpretation_json) if reading.interpretation_json else None

    return ReadingDetail(
        reading_id=reading.id,
        status=reading.status,
        question=reading.question,
        spread=SpreadInfo(id=reading.spread_id, name=reading.spread_name),
        cards=[CardResult(**card) for card in cards],
        interpretation=interpretation,
        created_at=reading.created_at.isoformat(),
        completed_at=reading.completed_at.isoformat() if reading.completed_at else None,
    )
