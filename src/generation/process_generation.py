#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   process_generation.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/10 14:16:01 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/13 16:54:06 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Coordinate function selection, parameter generation, result formatting."""


import time
import string
import shutil
from pathlib import Path
from typing import Any
from sys import stdout

from ..utils.utils import TerminalColors
from ..utils.prompt import BuildPrompt
from ..utils.trie import Trie
from .generate_name import GenerateFunc
from ..parse.model import FunctionRegistry
from ..utils.vocabulary import VocabularyCache
from .generate_param import generate_parameters
from ..utils.utils import Paths


class ProcessGenerate:
    """Coordinate the complete function generation pipeline."""

    def __init__(self, model: Any) -> None:
        """Initialize the generation processor.

        Args:
            model (Any): Language model used for function selection
                and parameter generation.
        """
        self.model = model

    def generation(
        self,
        registry: FunctionRegistry,
        trie: Trie,
        vocabulary: VocabularyCache,
        user_query: str,
        visual: str
    ) -> dict[str, Any]:
        """Generate a function name and its corresponding parameters.

        Args:
            registry (FunctionRegistry): Registry containing available
                function definitions and parameter specifications.
            trie (Trie): Trie containing encoded valid function names.
            vocabulary (VocabularyCache): Vocabulary used for constrained
                parameter generation.
            user_query (str): Original user request.
            visual (str): Output visualization mode.

        Returns:
            dict[str, Any]: Generated result containing the original
                prompt, selected function name, and generated parameters.
        """
        prompt = BuildPrompt(user_query)
        self._animation(
            target=user_query,
            flag="prompt",
            visual=visual
        )

        selection_prompt = prompt.build_selection_prompt(
            registry.get_functions_selection()
        )
        selection_ids = self.model.encode(selection_prompt)[0].tolist()

        function_name = GenerateFunc.generate_function_name(
            self.model,
            trie,
            selection_ids
        )
        self._animation(
            target=function_name,
            flag="function",
            visual=visual
        )

        parameters = registry.get_parameters_generation(function_name)

        parameters_prompt = prompt.build_parameters_prompt(parameters)
        parameter_ids = self.model.encode(parameters_prompt)[0].tolist()

        gen_params = generate_parameters(
            self.model, parameter_ids, parameters, vocabulary,
        )
        self._animation(
            target=str(gen_params),
            flag="parameters",
            visual=visual
        )

        return self._build_res_json(user_query, function_name, gen_params)

    def _build_res_json(
        self,
        prompt: str,
        name: str,
        params: dict[str, Any],
    ) -> dict[str, Any]:
        """Build the final function generation result.

        Args:
            prompt (str): Original user request.
            name (str): Selected function name.
            params (dict[str, Any]): Generated function parameters.

        Returns:
            dict[str, Any]: Dictionary containing the prompt, function
                name, and generated parameters.
        """
        return {
            "prompt": prompt,
            "name": name,
            "parameters": params,
        }

    def _animation(
        self,
        target: str,
        flag: str,
        visual: str
    ) -> None:
        """Display a character-by-character terminal animation.

        Args:
            target (str): Text to display.
            flag (str): Generation stage identifying the label and color.
            visual (str): Visualization mode controlling animation speed.
        """
        shift = string.ascii_letters + string.punctuation + string.digits + " "
        label_map: dict[str, tuple[str, str]] = {
            "prompt": ("Prompt     : ", TerminalColors.PROMPT),
            "function": ("Function   : ", TerminalColors.VALUE),
            "parameters": ("Parameters : ", TerminalColors.VALUE),
        }
        replace: dict[str, str | int | None] = {
            "\n": "\\n",
            "\r": "\\r",
            "\f": "\\f",
            "\t": "\\t",
            "\b": "\\b",
        }
        target = target.translate(str.maketrans(replace))

        label, color = label_map.get(flag, ("", ""))

        max_width = max(
            0,
            shutil.get_terminal_size().columns - len(label) - 1
        )

        if len(target) > max_width:
            print(
                f"{TerminalColors.WARNING}[WARNING] The size "
                f"of the value {flag!r} exceeds the current "
                "size of the terminal window."
                )
            target = target[:max_width-5] + "..."

        current = [" "] * len(target)

        for i, wanted in enumerate(target):
            for char in shift:
                current[i] = char
                text = "".join(current)[:max_width]

                stdout.write(
                    f"\r\033[K{TerminalColors.KEY}{label}"
                    f"{TerminalColors.RESET}{color}"
                    f"{text}{TerminalColors.RESET}"
                )
                stdout.flush()

                if visual == "animated output":
                    time.sleep(0.0009)

                if char == wanted:
                    break
            else:
                current[i] = wanted

        print()

    @staticmethod
    def format_duration(seconds: float) -> str:
        """Format a duration as minutes and seconds.

        Args:
            seconds (float): Duration expressed in seconds.

        Returns:
            str: Formatted duration in MM:SS.ss format.
        """
        minutes, seconds = divmod(seconds, 60)
        return f"{int(minutes):02d}:{seconds:05.2f}"

    @staticmethod
    def title(content: str, color: str) -> None:
        """Print a decorative terminal title.

        Args:
            content (str): Title text.
            color (str): ANSI color code applied to the title.
        """
        print(f"\t\t{color}╭{"info"}{'─'*(len(content)-len("INFO"))}╮")
        print(f"\t\t│{content}│")
        print(f"\t\t╰{'─' * len(content)}╯{TerminalColors.RESET}")

    @staticmethod
    def information(
        model: Any,
        func_def_path: Path,
        input_path: Path,
        output_path: Path
    ) -> None:
        """Display information about the generation configuration.

        Args:
            model (Any): Name or identifier of the language model.
            func_def_path (Path): Path to the function definitions file.
            input_path (Path): Path to the input data file.
            output_path (Path): Path where generated results are stored.
        """
        default_mdl = 'Qwen/Qwen3-0.6B'
        default_fd = Paths.FUNCTIONS_DEFINITION
        default_ip = Paths.DEFAULT_INPUT
        default_op = Paths.DEFAULT_OUTPUT
        print(
            f"{TerminalColors.KEY}\tLLM used        : {model}\t\t\t\t"
            f"{'(Default)' if model == default_mdl else ''}"
        )
        print(
            f"\tFunc def path   : {func_def_path}\t\t"
            f"{'(Default)' if func_def_path == default_fd else ''}"
        )
        print(
            f"\tInput path      : {input_path}\t"
            f"{'(Default)' if input_path == default_ip else ''}"
        )
        print(
            f"\tOutput path     : {output_path}\t"
            f"{'(Default)\n' if output_path == default_op else ''}"
            F"{TerminalColors.RESET}"
        )
