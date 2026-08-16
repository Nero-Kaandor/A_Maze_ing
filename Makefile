# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    Makefile                                          :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: catsin-k <catsin-k@student.42.fr>        +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/07/27                              #+#    #+#              #
#    Updated: 2026/07/27                              ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

PYTHON = python3

MAIN = a_maze_ing.py

CONFIG = config.txt

.PHONY: all run lint flake8 mypy test clean fclean re

all: run

run:
	$(PYTHON) $(MAIN) $(CONFIG)

flake8:
	flake8 .

mypy:
	mypy .

lint: flake8 mypy

test:
	pytest

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

fclean: clean
	rm -f output_maze.txt
	rm -f default_maze.txt

re: fclean all