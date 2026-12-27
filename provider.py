import os

from openai import AsyncOpenAI, OpenAIError

MODEL = os.getenv("OLLAMA_MODEL", "qwen3.5:9b")
BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")

client = AsyncOpenAI(
    base_url=BASE_URL, api_key="ollama", timeout=120, max_retries=0
)

class ProviderError(Exception):
    """Модель недоступна или не вернула ответ."""

async def ask_model(question: str) -> str:
    try:
        completion = await client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "Отвечай на русском языке."},
                {"role": "user", "content": question},
            ],
        )
    except OpenAIError as e:
        raise ProviderError(f"Ошибка обращения к модели: {e}") from e

    answer = completion.choices[0].message.content if completion.choices else None
    if not answer or not answer.strip():
        raise ProviderError("Модель вернула пустой ответ")
    return answer