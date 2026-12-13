# Inside the Docker image VENV is set to /opt/venv, so every target below works there too.
VENV   ?= .venv
PYTHON := $(VENV)/bin/python

# Docker: build the image with the host UID so files written to the mounted repo keep their owner.
COMPOSE := LOCAL_UID=$(shell id -u) docker compose

.PHONY: help install lab test test-notebooks lint format check clean \
	docker-build docker-lab docker-check docker-shell docker-down

help: ## Show available targets
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

install: ## Create the virtualenv and install the project with dev dependencies
	python3 -m venv $(VENV)
	$(PYTHON) -m pip install --upgrade pip
	$(PYTHON) -m pip install -e ".[dev]"
	$(VENV)/bin/pre-commit install

lab: ## Start JupyterLab
	$(VENV)/bin/jupyter lab

test: ## Run unit tests
	$(PYTHON) -m pytest

test-notebooks: ## Execute every notebook top-to-bottom
	$(PYTHON) -m pytest --nbmake notebooks/

lint: ## Lint code and notebooks
	$(VENV)/bin/ruff check .
	$(VENV)/bin/ruff format --check .

format: ## Auto-format code and notebooks
	$(VENV)/bin/ruff check --fix .
	$(VENV)/bin/ruff format .

check: lint test test-notebooks ## Everything CI runs

clean: ## Remove caches
	find . -type d \( -name __pycache__ -o -name .pytest_cache -o -name .ruff_cache -o -name .ipynb_checkpoints \) -prune -exec rm -rf {} +

docker-build: ## [Docker] Build the image
	$(COMPOSE) build

docker-lab: ## [Docker] Start JupyterLab at http://localhost:8888
	$(COMPOSE) up lab

docker-check: docker-build ## [Docker] Rebuild if needed, then run lint, tests and notebooks
	$(COMPOSE) run --rm lab make check

docker-shell: ## [Docker] Open a shell inside the container
	$(COMPOSE) run --rm lab bash

docker-down: ## [Docker] Stop and remove containers
	$(COMPOSE) down
