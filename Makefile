# ============================================================================
# CODE QUALITY & CODE STYLE
# ============================================================================

# Форматирование кода и автоматическое исправление ошибок линтера
.PHONY: lint
lint:
	uv run --active ruff format .
	uv run --active ruff check --fix .

# ============================================================================
# LOCAL BOT RUNTIME & TESTING
# ============================================================================

# Запуск бота локально на Маке
.PHONY: usersapi-run
app-run:
	uv run uvicorn src.main:app --reload

# Run integration and unit tests for the bot service
.PHONY: usersapi-test
app-test:
	uv run pytest -v
