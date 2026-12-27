# Model Answer API

FastAPI-сервис: принимает вопрос, отправляет его локальной модели `qwen3.5:9b` (Ollama) через OpenAI SDK и возвращает ответ в JSON.

## Установка

Нужен Python 3.10+.

Ollama для Linux (для Windows и macOS: [ollama.com/download](https://ollama.com/download)):

    curl -fsSL https://ollama.com/install.sh | sh

Модель и зависимости, с помощью Ollama :

    ollama pull qwen3.5:9b
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

Далее запускаем саму модель:
    
    ollama run qwen3.5:9b

## Запуск модели на Fast API

Запуск:

    python main.py

Модель доступна на Swagger UI: http://localhost:8000/docs

Если Ollama не запущена, выполните `ollama serve` в отдельном терминале.

## API

`POST /model_answer`

Запрос: `{"question": "Почему мама мыла раму?"}`

Ответ: `{"question": "...", "answer": "...", "model": "qwen3.5:9b", "success": true}`

- Пустой вопрос: 422, модель не вызывается.
- Модель недоступна: 200, `success: false`, остальные поля `null`. Статус 200 выдаётся, т.к. перехватывается ошибка. 

Другую модель можно задать через provider.py или через переменную окружения:

ollama pull gemma3:4b                      # скачать новую модель
OLLAMA_MODEL=gemma3:4b uvicorn main:app    # запустить сервис с ней

Список доступных моделей: https://ollama.com/library , выбирать либо multilingual, либо русскоязычные.

Регомендованные модели: gemma3:4b, qwen2.5:7b, gemma2:9b, gemma3:12b