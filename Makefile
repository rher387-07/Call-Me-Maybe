# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Makefile                                           :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: hery-rak <hery-rak@student.42antananari    +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/10/04 11:51:02 by hery-rak          #+#    #+#              #
#    Updated: 2026/10/04 11:51:03 by hery-rak         ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

PYTHON = uv run python

run:
	$(PYTHON) -m src

debug:
	$(PYTHON) -m pdb -m src

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" -o -name ".pytest_cache" \) -prune -exec rm -rf {} +

lint:
	uv run flake8 src
	uv run mypy src

.PHONY: run debug clean lint
