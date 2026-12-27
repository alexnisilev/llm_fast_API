from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    # None по умолчанию, чтобы отсутствующее поле давало понятную ошибку
    question: str | None = Field(
        default=None, examples=["Зачем мама мыла раму?"]
    )


class AnswerResponse(BaseModel):
    question: str | None = None
    answer: str | None = None
    model: str | None = None
    success: bool