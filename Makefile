# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Makefile                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: hery-rak <hery-rak@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/18 00:47:06 by hery-rak          #+#    #+#              #
#    Updated: 2026/11/30 16:36:42 by hery-rak         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #
DIR = $(HOME)/goinfre/call
export UV_CACHE_DIR=$(DIR)/uv_cache
export UV_PROJECT_ENVIRONMENT=$(DIR)/venv
export HF_HOME=$(DIR)/llm
PYTHON = uv run python

install:
	uv sync

run:
	$(PYTHON) -m src

debug:
	$(PYTHON) -m pdb -m src

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -not -path "./.venv/*" -prune -exec rm -rf {} +

lint:
	uv run flake8 .
	uv run mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	uv run flake8 .
	uv run mypy . --strict

test:
	uv run pytest


.PHONY: install run debug clean lint lint-strict test
