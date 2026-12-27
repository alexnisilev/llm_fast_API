import logging

from fastapi import FastAPI, HTTPException

import provider
from models import AnswerResponse, QuestionRequest

logger = logging.getLogger(__name__)

app = FastAPI(title="Model Answer API")


@app.post("/model_answer", response_model=AnswerResponse)
async def model_answer(req: QuestionRequest) -> AnswerResponse:
    if req.question is None or not req.question.strip():
        raise HTTPException(
            status_code=422,
            detail="Пользовательский ввод не может быть пустым.",
        )

    try:
        answer = await provider.ask_model(req.question)
    except provider.ProviderError:
        logger.exception("Не удалось получить ответ модели")
        return AnswerResponse(success=False)

    return AnswerResponse(
        question=req.question,
        answer=answer,
        model=provider.MODEL,
        success=True,
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)