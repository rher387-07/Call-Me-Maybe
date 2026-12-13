# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Makefile                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: hery-rak <hery-rak@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/10/04 11:51:02 by hery-rak          #+#    #+#              #
#    Updated: 2026/12/11 16:22:16 by hery-rak         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

DIR = $(HOME)/goinfre/call
export UV_CACHE_DIR=$(DIR)/uv_cache
export UV_PROJECT_ENVIRONMENT=$(DIR)/venv
export HF_HOME=$(DIR)/llm

UV = uv
RUN = run
SYNC = sync
PYTHON = python

SOURCE = src

BONUS = --bonus
TEST_SUIT = --test-suit
FLAKE = flake8
MYPY = mypy
FLAG_STRICT = --strict
FLAG_MYPY = --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs


DEBUGGER= pdb
FIND = find

FUNCTIONS_DEFINITION = --functions_definition data/input/functions_definition.json
INPUT = --input data/input/function_calling_tests.json
OUTPUT = --output data/output/function_calling_results.json

CLR_BLUE = \033[34m
CLR_RED = \033[31m
CLR_GREEN = \033[32m
BOLD_ITALIC = \033[1;3m

RESET = \033[0m

run: install
	@echo "$(CLR_GREEN)$(BOLD_ITALIC)	Running the project: 'Call Me Maybe'$(RESET)"
	@$(UV) $(RUN) $(PYTHON) -m $(SOURCE) $(FUNCTIONS_DEFINITION) $(INPUT) $(OUTPUT)

bonus: install
	@echo "$(CLR_GREEN)$(BOLD_ITALIC)	Running the project: 'Call Me Maybe' with bonus$(RESET)"
	@$(UV) $(RUN) $(PYTHON) -m $(SOURCE)  $(BONUS) $(TEST_SUIT)

install:
	@echo "$(CLR_BLUE)$(BOLD_ITALIC)	Installation or Update of dependencies$(RESET)"
	@$(UV) $(SYNC)
	@echo ""

debug:
	@echo "$(CLR_BLUE)$(BOLD_ITALIC)	Run Debug$(RESET)"
	@$(UV) $(RUN) $(PYTHON) -m $(DEBUGGER) -m $(SOURCE)
	@echo ""

clean:
	@echo "$(CLR_RED)$(BOLD_ITALIC)		Run Cleanup"
	$(FIND) . -type d \( -name __pycache__ -o -name .mypy_cache -o -name .pytest_cache \) -prune -exec rm -rf {} +
	@echo "$(RESET)"

flake: install
	@echo "$(CLR_RED)$(BOLD_ITALIC)		Verification of code quality and consistency$(RESET)"
	@$(UV) $(RUN) $(PYTHON) -m $(FLAKE) .

lint: flake
	@$(UV) $(RUN) $(PYTHON) -m $(MYPY) . $(FLAG_MYPY)

lint-strict: flake
	@$(UV) $(RUN) $(PYTHON) -m $(MYPY) . $(FLAG_STRICT)

.PHONY: install run bonus debug clean flake lint lint-strict
