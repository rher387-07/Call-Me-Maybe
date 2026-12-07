#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:02:14 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 21:13:46 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import shutil
import json
import string
import time
import argparse
from sys import stdout
from pathlib import Path
from typing import Any
from time import perf_counter
from .model import FunctionRegistry
from .trie import build_function_trie
from .vocabulary import VocabularyCache
from .generate_name import generate_function_name, encode_function_name
from .generate_param import generate_parameters, get_masks
from .error import (
    Error,
    OutputError,
    GenerationError
)
from .parser import (
    parse_function,
    parse_prompts,
)
from .prompt import (
    build_selection_prompt,
    build_parameters_prompt,
)





def animation(target: str, flag: str, visual: str) -> None:
    reset  = "\033[0m"
    key    = "\033[1;94m"
    prompt_color = "\033[1;91m"
    value_color  = "\033[1;92m"


    shift = string.ascii_letters + string.punctuation + string.digits + " "
    label = {
        "prompt": ("Prompt     : ", prompt_color),
        "func":   ("Function   : ", value_color),
        "params": ("Parameters : ", value_color),
    }
    label, color = label[flag]

    max_width = shutil.get_terminal_size().columns - len(label) - 1

    current = [" "] * len(target)
    for i, wanted in enumerate(target):
        for c in shift:
            current[i] = c
            text = "".join(current)[:max_width]

            stdout.write(f"\r\033[K{key}{label}{reset}{color}{text}{reset}")
            stdout.flush()
            if visual == "animated output":
                time.sleep(0.0009)

            if c == wanted:
                break
        else:
            current[i] = wanted

    print()

def parse_arg():
    parse = argparse.ArgumentParser(prog="uv run python3 -m src")
    parse.add_argument(
        "--functions_definition",
        default="data/input/functions_definition.json",
        metavar="<function_definition_file>",
        help="Path to the JSON file containing function definitions and parameter schemas.",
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
        help="Path to the output JSON file where generated results will be saved.",
    )
    parse.add_argument(
        "--bonus",
        action="store_true",
        help="Enable the bonus/alternative model mode when supported.",
    )
    args = parse.parse_args()

    return {
        "functions_definition": args.functions_definition,
        "input": args.input,
        "output": args.output,
        "bonus": args.bonus,
    }


def format_duration(seconds: float) -> str:
    """Format an elapsed duration as minutes and seconds."""

    minutes, remaining_seconds = divmod(seconds, 60)
    return f"{int(minutes):02d}:{remaining_seconds:05.2f}"

def build_res_json(
    prompt: str,
    name: str,
    params: dict[str, Any],
) -> dict[str, Any]:
    """Append a result to a JSON list and write it to disk."""

    result = {
        "prompt": prompt,
        "name": name,
        "parameters": params,
    }

    return result


def generation(
    model: Any,
    registry: FunctionRegistry,
    trie: Any,
    vocabulary: VocabularyCache,
    user_query: str,
    visual: str
):
    """Execute function selection and parameter generation."""
    animation(target=user_query, flag="prompt", visual=visual)

    selection_prompt = build_selection_prompt(
        registry.get_functions_selection(),
        user_query,
    )
    selection_ids = model.encode(selection_prompt)[0].tolist()

    function_name = generate_function_name(
        model,
        trie,
        selection_ids
    )
    animation(target=function_name, flag="func", visual=visual)

    parameters = registry.get_parameters_for_generation(function_name)

    parameters_prompt = build_parameters_prompt(
        parameters,
        user_query,
    )

    parameter_ids = model.encode(parameters_prompt)[0].tolist()

    gen_params = generate_parameters(
        model, parameter_ids, parameters, vocabulary,
    )
    animation(target=str(gen_params), flag="params", visual=visual)
    return build_res_json(user_query, function_name, gen_params)



def run_bonus():
    try:
        from InquirerPy import inquirer
    except Exception as e:
        raise Error(f"Error: {e}")
    bonus_llm_select = inquirer.select(
        message="multiple LLM models",
        choices=["HuggingFaceTB/SmolLM2-1.7B-Instruct", "HuggingFaceTB/SmolLM2-360M-Instruct","Qwen/Qwen3-0.6B", "GPT2"]
    ).execute()
    visualisation = inquirer.select(
        message="Visualization",
        choices=["animated output", "standard output"]
    ).execute()
    # caching = inquirer.select(
    #     message=
    # )
    confirm = inquirer.confirm(
        message="Confirm?"
    ).execute()
    return {
        "model": bonus_llm_select,
        "confirmation": confirm,
        "visualisation": visualisation,
        # "cache": caching
    }


def main() -> None:
    """Run all LLM function-calling tests."""

    error_clr = "\033[1;31m"
    test_clr = "\033[0;34m"
    reset_clr = "\033[0m"


    args = parse_arg()
    func_def_path = args.get("functions_definition", None)
    input_path = args.get("input", None)
    output_path = args.get("output", None)
    bonus = args.get("bonus")
    llm = "Qwen/Qwen3-0.6B"
    visualisation = "standard output"
    if bonus:
        result = run_bonus()
        if result.get("confirmation", False):
            llm = result.get("model", "Qwen/Qwen3-0.6B")
            visualisation = result.get("visualisation", "standard output")

    path_func = Path(func_def_path)
    input_p = Path(input_path)
    output_p = Path(output_path)

    register_func = parse_function(path_func)
    register_prompt = parse_prompts(input_p)

    print(llm)
    try:
        from llm_sdk import Small_LLM_Model
        model = Small_LLM_Model(llm)
        vocabulary = VocabularyCache(model)
    except KeyboardInterrupt:
        raise KeyboardInterrupt(f"{error_clr}\nProgram interrupted\n{reset_clr}")
    except Exception as e:
        raise GenerationError(f"Could not initialize the language model: {e}")

    # if multiple_model:



    function_names = register_func.get_function_name()
    prompt = register_prompt.get_prompts()
    encoded_names = encode_function_name(model, function_names)
    trie = build_function_trie(encoded_names)

    result = []
    start_count = perf_counter()
    for index, prompts in enumerate(prompt, start=1):
        print(f"\n{test_clr}Test {index}/{len(prompt)}:{reset_clr}")
        try:
            result.append(generation(model, register_func, trie, vocabulary, prompts, visualisation))
        except Error:
            raise
        except Exception as e:
            raise GenerationError(f"Test {index} failed: {e}")

    try:
        output_p.parent.mkdir(parents=True, exist_ok=True)
        with output_p.open("w", encoding="utf-8") as file:
            json.dump(result, file, indent=4, ensure_ascii=False)
    except (OSError, TypeError, ValueError) as e:
        raise OutputError(f"Could not write output file {output_p}: {e}")

    print(get_masks.cache_info())
    now_count = perf_counter()
    total_elapsed = now_count - start_count
    print(f"Total generation time: {format_duration(total_elapsed)}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        error_clr = "\033[1;31m"
        reset_clr = "\033[0m"
        print(f"{error_clr}\nProgram interrupted\n{reset_clr}")
    except Error as error:
        error.show()
    except Exception as e:
        Error(f"Unexpected {e.__class__.__name__}: {e}").show()
