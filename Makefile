COMPOSE := docker compose
ifeq ($(OS),Windows_NT)
# cmd.exe не понимает префикс VAR=value. GNU make кладёт PYTHONPATH в окружение рецепта.
PYTEST := uv run pytest
DJANGO := uv run python manage.py
else
PYTEST := PYTHONPATH=src:. uv run pytest
DJANGO := PYTHONPATH=src:. uv run python manage.py
endif

.PHONY: help check-uv install relock up down build migrate run \
	fmt fmt_check lint lint_fix \
	test-unit test-integration test-e2e test test-k

help: ## Показать доступные команды
	@awk 'BEGIN { \
		FS = ":.*##"; \
		printf "Использование:\n  make <команда>\n\n"; \
	} \
	/^##@/ { \
		printf "\n\033[1;33m%s\033[0m\n", substr($$0, 5); \
	} \
	/^[a-zA-Z0-9_-]+:/ { \
		target = $$1; \
		sub(/:.*/, "", target); \
		printf "  \033[36m%-18s\033[0m %s\n", target, $$2; \
	}' $(MAKEFILE_LIST)

##@ Установка

check-uv:
	@command -v uv >/dev/null 2>&1 || { \
		echo "uv is not installed"; \
		echo "See: https://docs.astral.sh/uv/getting-started/installation/"; \
		exit 1; \
	}

install: check-uv ## Установить зависимости проекта
ifneq ($(CI),)
	@uv sync --frozen
else
	@uv sync
endif

relock: ## Обновить lock-файл
	@uv lock

##@ Docker

up: ## Поднять PostgreSQL, Redis и object storage
	$(COMPOSE) up -d

down: ## Остановить и удалить контейнеры
	$(COMPOSE) down

build: ## Собрать образ приложения
	docker build -t reflink .

##@ Приложение

migrate: ## Применить миграции Django
	$(DJANGO) migrate

run: ## Запустить Django на порту 8001
	$(DJANGO) runserver 8001

##@ Форматирование и линтер

fmt: ## Отформатировать код
	uv run ruff format src config tests manage.py

fmt_check: ## Проверить форматирование кода
	uv run ruff format src config tests manage.py --check

lint: ## Проверить код линтером
	uv run ruff check src config tests manage.py
	uv run mypy src/reflink config tests manage.py
	uv run pyright
	uv run lint-imports

lint_fix: ## Исправить ошибки линтера автоматически
	uv run ruff check src config tests manage.py --fix

ifeq ($(OS),Windows_NT)
test-unit test-integration test-e2e test test-k: export PYTHONPATH := src;.
endif

##@ Тестирование

test-unit: ## Запустить unit-тесты
	$(PYTEST) tests/unit

test-integration: ## Запустить integration-тесты
	$(PYTEST) tests/integration --ds=config.settings --durations=10

test-e2e: ## Запустить e2e-тесты
	$(PYTEST) tests/e2e --ds=config.settings --durations=10

test: ## Запустить все тесты
	$(PYTEST) tests/unit
	$(PYTEST) tests/integration tests/e2e --ds=config.settings --durations=10

test-k: ## Запустить тесты по выражению pytest -k, например, make test-k k=search
	$(if $(k),,$(error Укажите k, например: make test-k k=search))
	$(PYTEST) tests/unit -k "$(k)"
	$(PYTEST) tests/integration tests/e2e --ds=config.settings -k "$(k)"
