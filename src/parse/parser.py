#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   parser.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:08:08 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/13 17:08:07 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Parse and validate function definitions, prompts, and CLI arguments.

This module provides tools to load JSON files, validate their contents,
parse command-line arguments, configure optional modes, and check output
paths.

It also handles duplicate JSON keys and formats validation errors
for clearer diagnostic messages.
"""

import json
import argparse
from typing import Any
from pathlib import Path
from ..utils import Paths, TerminalColors
from pydantic import ValidationError as PydanticError

from .error import (
    DuplicateKey,
    FileError,
    JSONError,
    ValidationError,
)
from .model import (
    FunctionRegistry,
    PromptRegistry,
    BonusConfig,
    TestSuiteConfig
)


class Parser:
    """Handle input parsing, validation, and command-line configuration.

    This class loads function definitions and prompts from JSON files,
    validates their structure using Pydantic models, and provides
    utilities for configuring the application.

    Attributes:
        funct_path: Path to the JSON file containing function definitions.
        input_path: Path to the JSON file containing input prompts.
    """

    def __init__(
        self,
        func_def_path: Path,
        input_path: Path
    ) -> None:
        """Initialize the parser with input file paths.

        Args:
            func_def_path: Path to the function definitions JSON file.
            input_path: Path to the input prompts JSON file.
        """
        self.funct_path = func_def_path
        self.input_path = input_path

    def parse_function(self) -> Any:
        """Load and validate function definitions from a JSON file.

        Reads the function definitions, normalizes their descriptions,
        and validates the resulting data using FunctionRegistry.

        A single function definition can also be provided as a JSON
        object instead of an array.

        Raises:
            FileError: If the file does not exist, cannot be accessed,
                or another operating system error occurs.
            JSONError: If the file contains invalid JSON.
            ValidationError: If the function definitions do not match
                the expected schema.

        Returns:
            A validated FunctionRegistry containing the function
            definitions.
        """
        try:
            with self.funct_path.open("r", encoding="utf-8") as file:
                load_func = json.load(file)

        except FileNotFoundError:
            raise FileError(
                f"Function definitions file not found: {self.funct_path!r}"
            )
        except PermissionError:
            raise FileError(
                f"Permission denied while reading: {self.funct_path!r}"
            )
        except OSError as e:
            raise FileError(f"Cannot read {self.funct_path!r}: {e}")
        except json.JSONDecodeError as e:
            raise JSONError(
                f"Invalid JSON in {self.funct_path!r} "
                f"at line {e.lineno}, column {e.colno}: {e.msg}"
            )

        if not isinstance(load_func, list):
            print(
                f"{TerminalColors.WARNING}[WARNING] "
                f"Content {self.funct_path.name!r} does not match an array"
            )
            load_func["description"] = load_func["description"].strip()
            load_func = [load_func]

        try:
            for dict_value in load_func:
                dict_value["description"] = dict_value["description"].strip()

            return FunctionRegistry.model_validate(
                {"functions": load_func}
            )
        except PydanticError as e:
            raise ValidationError(
                f"Invalid function definitions in {self.funct_path}:\n\t"
                f"{self.display_validation_execption(e)}"
            )

    def parse_prompts(self) -> Any:
        """Load and validate prompts from a JSON file.

        Reads the input prompts, checks for duplicate JSON keys,
        normalizes string values, and validates the resulting data
        using PromptRegistry.

        A single prompt object can also be provided instead of an array.

        Raises:
            FileError: If the file does not exist, cannot be accessed,
                or another operating system error occurs.
            JSONError: If the file contains invalid JSON.
            DuplicateKey: If duplicate keys are found in a JSON object.
            ValidationError: If the prompts do not match the expected
                schema.

        Returns:
            A validated PromptRegistry containing the prompts.
        """
        try:
            with self.input_path.open("r", encoding="utf-8") as file:
                load_prompt = json.load(
                    file, object_pairs_hook=self._verif_duplicate
                )

        except FileNotFoundError:
            raise FileError(
                f"Function calling tests file not found: {self.input_path!r}"
            )
        except PermissionError:
            raise FileError(
                f"Permission denied while reading: {self.input_path!r}"
            )
        except OSError as e:
            raise FileError(f"Cannot read {self.input_path!r}: {e}")
        except json.JSONDecodeError as e:
            raise JSONError(
                f"Invalid JSON in {self.input_path!r} at "
                f"line {e.lineno}, column {e.colno}: {e.msg}"
            )

        if not isinstance(load_prompt, list):
            print(
                f"{TerminalColors.WARNING}[WARNING] "
                f"Content {self.input_path.name!r} does not match an array"
            )
            load_prompt["prompt"] = load_prompt["prompt"].strip()
            load_prompt = [load_prompt]

        try:
            for dict_value in load_prompt:
                for key, value in dict_value.items():
                    dict_value[key] = value.strip()

            return PromptRegistry.model_validate({"prompt": load_prompt})

        except PydanticError as e:
            raise ValidationError(
                f"Invalid function-calling tests in {self.input_path}: "
                f"{self.display_validation_execption(e)}"
            )

    @staticmethod
    def parse_arg() -> dict[str, str | bool]:
        """Parse command-line arguments.

        Configures the command-line interface with options for function
        definitions, input files, output files, bonus mode, and test
        suite mode.

        Returns:
            A dictionary containing the parsed arguments:
                - functions_definition: Path to the function definitions.
                - input: Path to the input prompts.
                - output: Path to the output JSON file.
                - bonus: Whether bonus mode is enabled.
                - test: Whether comprehensive test suite mode is enabled.
        """
        parse = argparse.ArgumentParser(prog="uv run python3 -m src")
        parse.add_argument(
            "--functions_definition",
            default="data/input/functions_definition.json",
            metavar="<function_definition_file>",
            help=("Path to the JSON file containing"
                  " function definitions and parameter schemas."),
        )
        parse.add_argument(
            "--input",
            default="data/input/function_calling_tests.json",
            metavar="<input_file>",
            help="Path to the JSON file containing user prompts to evaluate.",
        )
        parse.add_argument(
            "--output",
            default="data/output/function_calling_results.json",
            metavar="<output_file>",
            help=("Path to the output JSON file where "
                  "generated results will be saved."),
        )
        parse.add_argument(
            "--bonus",
            action="store_true",
            help="Enable the bonus mode when supported.",
        )
        parse.add_argument(
            "--test-suit",
            action="store_true",
            help="Enable the “comprehensive test suite” mode when supported."
        )
        args = parse.parse_args()

        return {
            "functions_definition": args.functions_definition,
            "input": args.input,
            "output": args.output,
            "bonus": args.bonus,
            "test": args.test_suit
        }

    @staticmethod
    def parse_bonus() -> Any:
        """Collect bonus mode configuration interactively.

        Prompts the user to select an LLM model, an output visualization
        mode, and whether cached information should be displayed.
        Requests confirmation before returning the configuration.

        Returns:
            A BonusConfig containing the selected model, confirmation
            status, visualization mode, and caching preference.
        """
        from InquirerPy import inquirer

        bonus_llm_select = inquirer.select(
            message="multiple LLM models",
            choices=[
                "HuggingFaceTB/SmolLM2-1.7B-Instruct",
                "HuggingFaceTB/SmolLM2-360M-Instruct",
                "Qwen/Qwen3-0.6B",
                "Qwen/Qwen3-1.7B",
                "GPT2"
            ]
        ).execute()

        visualisation = inquirer.select(
            message="Visualization",
            choices=["animated output", "standard output"]
        ).execute()

        caching = inquirer.confirm(
            message="displaying the info cache",
        ).execute()

        confirm = inquirer.confirm(
            message="Confirm?"
        ).execute()

        return BonusConfig.model_validate({
            "model": bonus_llm_select,
            "confirmation": confirm,
            "visualisation": visualisation,
            "caching": caching,
        })

    @staticmethod
    def parse_test_suit() -> Any:
        """Collect comprehensive test suite configuration interactively.

        Prompts the user to select a test suite category and confirm
        the selected configuration.

        Returns:
            A TestSuiteConfig containing the selected test category
            and confirmation status.
        """
        from InquirerPy import inquirer

        type_test = inquirer.select(
            message="Select your test suite type",
            choices=[
                "Default",
                "Other language",
                "Ambiguous tests",
                "Out-of-context tests",
                "Regex-specific tests",
                "Independent function tests",
                "Boundary and edge-case tests",
                "Global tests (multiple functions)",
                "Invalid and missing parameter tests",
                "Prompt injection and instruction robustness tests\n",
                "custom function tests"
            ]
        ).execute()

        confirm = inquirer.confirm(
            message="Confirm?"
        ).execute()

        return TestSuiteConfig.model_validate({
            "type_test": type_test,
            "confirmation": confirm,
        })

    @staticmethod
    def check_output_path(path: Path) -> Path:
        """Validate and normalize the output file path.

        Replaces disallowed parent directories with the default output
        directory and ensures that the output file has a `.json`
        extension.

        If the provided path has no components or points to a disallowed
        location, the default output directory is used.

        Args:
            path: Output path provided by the user.

        Returns:
            The validated output path with an allowed parent directory
            and a `.json` extension when necessary.
        """
        json_extension = ".json"
        old_path = path
        disallowed_dirs = (
            Paths.PARENT_DIR_LLM,
            Paths.PARENT_DIR_SRC,
            Paths.PARENT_DIR_TEST,
            "/"
        )
        default_opt_dir = Path(Paths.DEFAULT_OUTPUT).parent
        if not path.parts or path.parts[0] in disallowed_dirs:
            path = default_opt_dir / (path.name
                                      or "function_calling_results.json")
            print(
                f"{TerminalColors.WARNING}[WARNING] The parent directory is "
                f"invalid or disallowed {disallowed_dirs}; replacing it with "
                f"{str(default_opt_dir/path.name)!r}.{TerminalColors.RESET}\n"
            )

        if not path.name.endswith(json_extension):
            path = path.with_suffix(json_extension)
            print(
                f"{TerminalColors.WARNING}[WARNING] Invalid or empty "
                f"file extension: {old_path.name!r}; the program has "
                f"replaced or added the extension {json_extension!r}, "
                "which is a valid extension for this format. "
                f"Your file is now {path.name!r}, "
                f"in the folder {str(path.parent)!r}.{TerminalColors.RESET}"
            )

        return path

    def _verif_duplicate(
        self,
        params: list[tuple[str, Any]]
    ) -> dict[str, Any]:
        """Check for duplicate keys while decoding JSON objects.

        Used as the `object_pairs_hook` callback of `json.load()` to
        detect duplicate keys before they are overwritten in a dictionary.

        Args:
            params: List of key-value pairs extracted from a JSON object.

        Raises:
            DuplicateKey: If a key appears more than once in the same
                JSON object.

        Returns:
            A dictionary containing the validated key-value pairs.
        """
        result: dict[str, Any] = {}

        for key, value in params:
            if key in result:
                raise DuplicateKey(f"Duplicate key: {key!r}")
            result[key] = value

        return result

    @staticmethod
    def display_validation_execption(e: Exception) -> str:
        """Format validation errors into readable text.

        Extracts structured error details when the exception provides
        an `errors()` method. Otherwise, returns the exception message.

        Args:
            e: Exception raised during validation.

        Returns:
            A formatted string containing the validation error locations
            and messages, separated by newlines and indentation.
        """
        errors = getattr(e, "errors", None)

        if not callable(errors):
            return str(e)

        details = []

        for item in errors():
            location = ".".join(
                str(part) for part in item.get("loc", ())
            )
            message = item.get("msg", str(e))
            details.append(
                f"{location}: {message}" if location else message
            )

        return "\n\t".join(details) if details else str(e)
