# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Makefile                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: hery-rak <hery-rak@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/10/04 11:51:02 by hery-rak          #+#    #+#              #
#    Updated: 2026/12/07 19:54:42 by hery-rak         ###   ########.fr        #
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
# 	$(PYTHON) -m src --functions_definition data/input/functions_definition.json --input data/input/function_calling_tests.json --output data/output/function_calling_results.json
# 	$(PYTHON) -m src --input data/input/other_func_prompt.json --output data/output/other_function_calling_results.json --functions_definition data/input/other_def_func.json
# 	$(PYTHON) -m src --input data/input/p.json --output data/output/function_calling_results.json --functions_definition data/input/d.json
# 	$(PYTHON) -m src --help
# 	uv pip list
	$(PYTHON) -m src


debug:
	$(PYTHON) -m pdb -m src

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -prune -exec rm -rf {} +

lint:
	uv run flake8 src
	uv run mypy src

.PHONY: run debug clean lint
