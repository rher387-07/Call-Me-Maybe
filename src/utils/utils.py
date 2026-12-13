#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   utils.py                                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/09 09:58:30 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/13 17:07:38 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Provide centralized project configuration and constants."""

import re
from pathlib import Path


class Paths:
    """Store project directory names and default file paths."""

    PARENT_DIR_SRC = "src"
    PARENT_DIR_LLM = "llm_sdk"
    PARENT_DIR_TEST = "test"

    FUNCTIONS_DEFINITION = Path(
        "data/input/functions_definition.json"
    )
    DEFAULT_INPUT = Path("data/input/function_calling_tests.json")
    DEFAULT_OUTPUT = Path("data/output/function_calling_results.json")


class TestConfig:
    """Store test categories and their corresponding input files."""

    LIST_TEST: dict[str, Path] = {
        "Default": Paths.DEFAULT_INPUT,
        "Other language": Path("test/other_language/prompt.json"),
        "Ambiguous tests": Path("test/ambiguous_tests/prompt.json"),
        "Boundary and edge-case tests": Path(
            "test/edge_case_tests/prompt.json"
        ),
        "Independent function tests": Path(
            "test/function_tests/prompt.json"
        ),
        "Invalid and missing parameter tests": Path(
            "test/Invalid_missing_parameter_tests/prompt.json"
        ),
        "Global tests (multiple functions)": Path(
            "test/multiple_functions_tests/prompt.json"
        ),
        "Out-of-context tests": Path(
            "test/out_of_context_tests/prompt.json"
        ),
        "Prompt injection and instruction robustness tests\n": Path(
            "test/prompt_injection_instruction_tests/prompt.json"
        ),
        "Regex-specific tests": Path(
            "test/regex_specific_tests/prompt.json"
        ),
    }
    CUSTOM_TEST_SUITES = {
        "custom function tests": {
            "functions": Path(
                "test/custom_function_tests/functions_definition.json"
            ),
            "prompts": Path(
                "test/custom_function_tests/prompt.json"
            ),
            "output": Path(
              "test/custom_function_tests/output/function_calling_results.json"
            )
        }
    }


class TerminalColors:
    """Store ANSI escape sequences for terminal text formatting."""

    RESET = "\033[0m"

    ERROR = "\033[1;31m"
    WARNING = "\033[33m"
    ASCII = "\033[32m"
    KEY = "\033[1;94m"
    PROMPT = "\033[1;91m"
    VALUE = "\033[1;92m"
    BASIC = "\033[0;34m"


class RegexPatterns:
    """Store compiled regular expressions used throughout the project."""

    NUMBER_TOKEN = re.compile(r"[0-9+\-.eE]+")
    NUMBER_PREFIX = re.compile(r"[+-]?\d*\.?\d*(?:[eE][+-]?\d*)?")
