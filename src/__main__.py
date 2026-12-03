#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:02:14 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/03 21:07:27 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json
import string
import time
import sys
import argparse
from pathlib import Path
from typing import Any
from time import perf_counter
from .model import FunctionRegistry
from .trie import build_function_trie
from .vocabulary import VocabularyCache
from .generate_name import generate_function_name, encode_function_name
from .generate_param import generate_parameters
from .error import (
    Error,
    JSONError,
    ValidationError,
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


# def animation(target: str, flag: str)->str:
#     color_reset = "\033[0m"
#     color_prompt = "\033[1;91m"
#     color_key = "\033[1;94m"
#     color_value = "\033[1;92m"

#     chr_now = [" "] * len(target) #a-zA-Z0-9
#     shift = (string.ascii_letters + string.punctuation + string.digits + string.whitespace)
#     for i, chr in enumerate(target):
#         for caracter in shift:
#             chr_now[i] = caracter
#             if flag=="prompt":
#                 sys.stdout.write(f"{color_key}\rPrompt     : {color_reset}{color_prompt}" + "".join(chr_now)+color_reset)
#                 sys.stdout.flush()

#                 time.sleep(0.0009)
#             elif flag=="func":
#                 sys.stdout.write(f"{color_key}\rFunction   : {color_reset}{color_value}" + "".join(chr_now) + color_reset)
#                 sys.stdout.flush()

#                 time.sleep(0.0009)
#             elif flag=="params":
#                 sys.stdout.write(f"{color_key}\rParameters : {color_reset}{color_value}" + "".join(chr_now) + color_reset)
#                 sys.stdout.flush()
#                 time.sleep(0.0009)


#             if caracter == chr:
#                 break

#     print()
import sys
import time
import string
import shutil

RESET  = "\033[0m"
KEY    = "\033[1;94m"
PROMPT = "\033[1;91m"
VALUE  = "\033[1;92m"

LABELS = {
    "prompt": ("Prompt     : ", PROMPT),
    "func":   ("Function   : ", VALUE),
    "params": ("Parameters : ", VALUE),
}

ALPHABET = string.ascii_letters + string.punctuation + string.digits + " "


def animation(target: str, flag: str) -> None:

    label, color = LABELS[flag]

    max_width = shutil.get_terminal_size().columns - len(label) - 1

    # if len(target) > max_width:
    #     target = "None"
    current = [" "] * len(target)
    for i, wanted in enumerate(target):
        for c in ALPHABET:
            current[i] = c
            text = "".join(current)[:max_width]

            sys.stdout.write(f"\r\033[K{KEY}{label}{RESET}{color}{text}{RESET}")
            sys.stdout.flush()
            time.sleep(0.0009)

            if c == wanted:
                break
        else:
            current[i] = wanted

    print()

def parse_arg():
    parse = argparse.ArgumentParser()
    parse.add_argument(
        "--functions_definition", default="data/input/functions_definition.json", help="!!!"
    )
    parse.add_argument(
        "--input", default="data/input/function_calling_tests.json", help="???"
    )
    parse.add_argument(
        "--output", default="data/output/function_calling_results.json", help="```"
    )
    args = parse.parse_args()

    return {
        "functions_definition": args.functions_definition,
        "input": args.input,
        "output": args.output,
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
):
    """Execute function selection and parameter generation."""
    animation(user_query, "prompt")

    selection_prompt = build_selection_prompt(
        registry.get_functions_selection(),
        user_query,
    )

    selection_ids = model.encode(selection_prompt)[0].tolist()

    function_name = generate_function_name(
        model,
        trie,
        selection_ids,
    )
    animation(function_name, flag="func")

    parameters = registry.get_parameters_for_generation(function_name)

    parameters_prompt = build_parameters_prompt(
        parameters,
        user_query,
    )

    parameter_ids = model.encode(parameters_prompt)[0].tolist()

    gen_params = generate_parameters(
        model, parameter_ids, parameters, vocabulary,
    )

    # animation(str(gen_params_type), flag="params")
    # return build_res_json(user_query, function_name, gen_params_type)
    # print(str(gen_params))
    str_params = str(gen_params)
    animation(str_params, flag="params")
    return build_res_json(user_query, function_name, gen_params)

def main() -> None:
    """Run all LLM function-calling tests."""

    error_clr = "\033[1;31m"
    test_clr = "\033[0;34m"
    reset_clr = "\033[0m"
    try:
        from llm_sdk import Small_LLM_Model
        model = Small_LLM_Model()
        vocabulary = VocabularyCache(model)
    except KeyboardInterrupt:
        raise KeyboardInterrupt(f"{error_clr}\nProgram interrupted\n{reset_clr}")
    except Exception as e:
        raise GenerationError(f"Could not initialize the language model: {e}")


    args = parse_arg()
    func_def_path = args.get("functions_definition", None)
    input_path = args.get("input", None)
    output_path = args.get("output", None)

    path_func = Path(func_def_path)
    input_p = Path(input_path)
    output_p = Path(output_path)

    register_func = parse_function(path_func)
    register_prompt = parse_prompts(input_p)

    function_names = register_func.get_function_name()
    prompt = register_prompt.get_prompts()
    encoded_names = encode_function_name(model, function_names)
    trie = build_function_trie(encoded_names)

    result = []
    start_count = perf_counter()
    for index, prompts in enumerate(prompt, start=1):
        print(f"\n{test_clr}Test {index}/{len(prompt)}:{reset_clr}")
        try:
            result.append(generation(model, register_func, trie, vocabulary, prompts))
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
