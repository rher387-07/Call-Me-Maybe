*This project has been created as part of the 42 curriculum by hery-rak*.

# Call Me Maybe
![call me maybe](/asset/warn.jpeg)


# Description

**Call Me Maybe** explores function calling with Large Language Models (LLMs). It implements a pipeline that transforms a natural-language request into a structured function call: the system selects the most relevant function from a user-defined registry, generates its arguments, and writes the result as JSON.

The main objective is to make model-generated function calls more predictable by constraining token generation instead of asking the model to produce an unrestricted response and validating it only afterward.

The application uses a local language model through the project's `llm_sdk` package. Its default model is `Qwen/Qwen3-0.6B`. Function definitions and input prompts are provided as JSON files, so the same pipeline can be used with different functions and test cases.

## Features
- Select a function from a registry of available function definitions.
- Generate arguments according to their declared JSON types.
- Constrain the generation of function names with a Trie.
- Constrain string and numeric values with token masks.
- Validate function definitions and prompt files with Pydantic models.
- Save generated function calls to a JSON output file.
- Run built-in test suites or provide custom function definitions and prompts.
- Optionally choose another supported model and output visualization mode.


# Instructions

## Requirements
- Python 3.13 (specified in the `.python-version` file).
- `uv` for dependency and environment management.
- A working internet connection on the first run to download the selected model and its required files.
- Sufficient memory and disk space for the language model and its dependencies.

The project uses `uv` and the dependency versions declared in `pyproject.toml` and `uv.lock`. The `llm_sdk` package is included in the repository as a local dependency.

## Installation

#### Clone the repository and enter the project directory:
```bash
git clone git@vogsphere.42antananarivo.mg:vogsphere/intra-uuid-d67706c6-cb79-4ee4-b60f-869b76ba6d11-7690322-hery-rak call_me_maybe
```

```bash
cd call_me_maybe
```

#### Configuration on a 42 workstation

When working on a 42 workstation, it is recommended to store the UV cache, downloaded language models, and virtual environment in the `goinfre` directory to avoid filling up your home directory.

Before running `uv sync`, configure the following environment variables.

**Option 1: Temporary configuration (current terminal session)**

If you do not use the Makefile, execute the following commands directly in your terminal.

*Fish:*
```bash
set -x UV_CACHE_DIR "$HOME/goinfre/call/uv_cache"
set -x HF_HOME "$HOME/goinfre/call/llm"
set -x UV_PROJECT_ENVIRONMENT "$HOME/goinfre/call/venv"
```

*Zsh:*
```bash
export UV_CACHE_DIR="$HOME/goinfre/call/uv_cache"
export HF_HOME="$HOME/goinfre/call/llm"
export UV_PROJECT_ENVIRONMENT="$HOME/goinfre/call/venv"
```

**Option 2: Permanent configuration**

To avoid executing these commands every time you open a terminal, add the corresponding commands to your shell configuration file:

- Fish: `~/.config/fish/config.fish`
- Zsh: `~/.zshrc`

The variables will then be loaded automatically whenever you start a new terminal session.

> These paths are examples. Replace `call` with the directory name used in your environment if necessary.


#### Synchronize the dependencies and create the virtual environment:

```bash
uv sync
```

#### The Makefile also provides an installation target:
```bash
make install
```

## Run the project

#### Run the default function-calling workflow:
```bash
make run
```


#### This is equivalent to:
```bash
uv run python -m src --functions_definition data/input/functions_definition.json --input data/input/function_calling_tests.json --output data/output/function_calling_results.json
```

>The generated results are written to data/output/function_calling_results.json.


#### Command-line options
| Option                     | Argument | Description                                      |
|----------------------------|----------|--------------------------------------------------|
| `--functions_definition`   | `PATH`   | JSON file containing function definitions.       |
| `--input`                  | `PATH`   | JSON file containing prompts to process.         |
| `--output`                 | `PATH`   | Destination JSON file for generated results.      |
| `--bonus`                  | None     | Enables the interactive bonus configuration.    |
| `--test-suit`              | None     | Enables the interactive test-suite selection.   |

<br>

>You can combine the path options to run the program with your own definitions and prompts:
```bash
uv run python -m src --functions_definition path/to/functions.json --input path/to/prompts.json --output path/to/results.json
```


#### Bonus mode

- Run:
```bash
make bonus
```

- or:
```bash
uv run python -m src --bonus --test-suit
```

<br>

> The `bonus` configuration allows you to choose from the `models` listed by the application, select an `output visualization` mode, and optionally `display generation-mask cache information`. The `test-suite` option opens an interactive selector for the available `test categories`.


#### Development commands
|Command            |Description
|------------------ | ------------------------------------------------- |
|make clean         |Removes Python and tool cache directories.         |
|make flake         |Runs Flake8.                                       |
|make lint          |Runs Flake8 and Mypy.                              |
|make lint-strict   |Runs Flake8 and Mypy in strict mode.               |
|make debug         |Starts the application through Python's debugger.  |



## Input format

### Function definitions

The function-definition file contains a `functions` array. Each function has a unique `name` beginning with fn_, a `description`, a `parameters` schema, and a `returns` type.

```JSON
[
    {
        "name": "fn_add_numbers",
        "description": "Add two numbers together and return their sum.",
        "parameters": {
            "a": {"type": "number"},
            "b": {"type": "number"}
            },
        "returns": {"type": "number"}
    }
]
```

>The data models currently define the JSON types `string`, `number`, `integer`, `boolean`, `null`, `object`, and `array`. The constrained parameter generator has explicit generation paths for `strings`, `numbers`, `integers`, `booleans`, and `null` values.

### Input prompts
```JSON
[
  {"prompt": "What is the sum of 12 and 35?"},
  {"prompt": "What is the sum of 0 and 5?"}
]
```

## Example usage

With the default function definitions and the prompts above, the model should identify `fn_add_numbers` and extract the two numeric arguments.


### Example result:

```JSON
[
    {
        "prompt": "What is the sum of 12 and 35?",
        "name": "fn_add_numbers",
        "parameters": {
            "a": 12.0,
            "b": 35.0
        }
    },
    {
        "prompt": "What is the sum of 0 and 5?",
        "name": "fn_add_numbers",
        "parameters": {
            "a": 0.0,
            "b": 5.0
        }
    }
]
```
>The exact values depend on the prompt and model output. The example illustrates the output structure; it is not a benchmark result.


### visualization with examples
- First example
![normal_mode](/asset/test0.png)

- second example
![bonus_mode](/asset/bonus0.png)


## Performance Analysis

The model’s performance was evaluated using a test set consisting of 11 queries covering 5 different functions provided in the subject matter.

### Test Configuration

| Metric                | Value           |
|-----------------------|-----------------|
| Model                 | Qwen/Qwen3-0.6B |
| Number of prompts     | 11              |
| Number of functions   | 5               |
| Animation             | Disabled        |

### Results

| Function                          | Successful Calls | Accuracy |
|-----------------------------------|------------------|----------|
| `fn_add_numbers`                  | 2/2              | 100%     |
| `fn_greet`                        | 2/2              | 100%     |
| `fn_reverse_string`               | 2/2              | 100%     |
| `fn_get_square_root`              | 2/2              | 100%     |
| `fn_substitute_string_with_regex` | 3/3              | 100%     |
| **Total**                         | **11/11**        | **100%** |

### Execution Time

The total execution time generally ranges from 1 to 2 minutes for this test set. However, it is not constant and may vary depending on the hardware, system load, and execution environment.

This range is indicative and should not be considered a fixed benchmark.

### Accuracy and Reliability

The model successfully generated the expected function names and corresponding arguments for all 11 prompts in this test set.

These results demonstrate that the model can correctly handle the tested function-calling scenarios. However, the test set is relatively small and does not guarantee the same accuracy across all possible prompts or more complex scenarios.

Further testing with larger and more diverse datasets is necessary to evaluate its general reliability.



# Algorithm explanation

The generation process is divided into two main stages: function selection and parameter generation.

## 1. Function selection with a Trie

- The function registry is loaded and validated.
- Every available function name is encoded into the model's token IDs. A $ terminator is appended to each encoded name.
- The encoded names are inserted into a Trie. Each path in the Trie represents a valid prefix of a registered function name.
- Given the user's request and the available function descriptions, the model receives a selection prompt.
- At each decoding step, the Trie returns the token IDs that can legally continue the current prefix.
- The model's logits are masked so that only those allowed tokens can be selected. The token with the highest remaining logit is chosen.
- Generation stops when the terminator token is selected. The resulting token sequence is decoded into the selected function name.

>This means the model cannot generate a function name that is absent from the registered function list.


## 2. Parameter generation with token masks

After selecting a function, the application retrieves its parameter definitions and builds a prompt containing the expected parameter names and types.

The model vocabulary is decoded and cached by VocabularyCache. Tokens are grouped into useful categories by ValueMasks, including numeric tokens, plain-text tokens, and value-ending tokens.

#### The parameter generator then applies type-specific constraints:

- ***String*** : generation is restricted to permitted text tokens and stops at a string terminator.
- ***Number*** and ***integer***: a candidate token is allowed only if appending it keeps the generated text compatible with the numeric-prefix regular expression. Once the accumulated text is a valid number, a terminating token may also be selected. The text is then converted to the declared numeric type.
- ***Boolean*** : the model chooses between the token sequences for true and false.
- ***Null*** : the literal JSON value null is inserted and represented as Python None.


Generated parameter content is appended to the model context as the process moves through the parameters. The final values are assembled into a result containing the original prompt, selected function name, and parameter dictionary.


## 3. Logit masking

At each constrained decoding step, the application obtains the model logits and replaces the logits of disallowed tokens with negative infinity. An argmax operation then selects the highest-scoring token among the allowed candidates.

This approach constrains token selection during generation rather than relying exclusively on post-generation JSON parsing.

Scope of the guarantee: the Trie constrains the selected function name to a registered name, and the parameter-generation logic constrains supported value types. This does not mean that every possible JSON schema feature or every semantic mistake is automatically handled. In particular, the implementation should be evaluated against the schemas and prompts used by the project.


# Design decisions

- **Trie for function names**: a Trie naturally represents the valid prefixes of a finite set of function names. It makes the allowed next-token set depend on the prefix already generated.
- **Token-level constraints**: masking logits prevents the model from selecting tokens outside the allowed set at each decoding step.
- **Vocabulary caching**: decoded token strings and token categories are cached to avoid repeatedly decoding and classifying the full vocabulary.
- **Pydantic validation**: strict models validate function definitions, parameter types, return types, and prompt collections before generation. Extra fields are rejected, and duplicate function names are not accepted.
- **Separate modules**: parsing, generation, token constraints, prompt construction, and shared utilities are separated into modules to keep responsibilities distinct.
- **JSON input and output**: function definitions and prompts are data files, making it possible to change test cases without modifying the generation code.


# Performance analysis

The application measures the elapsed time of the prompt-generation loop and reports the total for the processed prompts. Model initialization, input parsing, vocabulary caching, Trie construction, and output-file writing are excluded from that timer.

The implementation includes two optimizations that affect generation overhead:
- The vocabulary is decoded once and stored in `VocabularyCache`.
- The generated token masks are cached with `lru_cache`, avoiding repeated mask construction for the same vocabulary.

The function-name Trie also limits each selection step to valid continuations instead of considering the entire vocabulary.

Reliability is improved structurally by constraining function-name generation, restricting value tokens, and validating input definitions. However, syntactically constrained output does not by itself guarantee that the selected function or extracted values are semantically correct.


# Challenges faced
The main technical challenges addressed by the implementation include:
- Tokenization boundaries: a word or value can be represented by multiple tokens. The implementation therefore constrains token sequences and prefixes instead of assuming one token per character or word.
- Valid function selection: unrestricted generation could produce a function name that does not exist. Encoding the registered names into a Trie restricts generation to known names.
- Typed parameter values: strings, numeric values, booleans, and null values require different generation rules. The parameter generator uses separate constraints and conversion logic for these types.
- Generation termination: constrained generation needs to know when a value or function name is complete. The implementation uses terminator tokens and a maximum token limit for string and numeric generation.
- Repeated vocabulary processing: decoding and classifying a model vocabulary can be expensive. Caching avoids repeating this work during subsequent generations.


# Testing strategy
### The repository contains prompt suites under `test/` for different situations:
| Test directory                        | Purpose                                                |
| ------------------------------------- | ------------------------------------------------------ |
| `function_tests/`                     | Standard function-calling cases.                       |
| `multiple_functions_tests/`           | Selection when several functions are available.        |
| `ambiguous_tests/`                    | Ambiguous user requests.                               |
| `edge_case_tests/`                    | Edge cases in prompt handling.                         |
| `out_of_context_tests/`               | Requests outside the available function context.       |
| `Invalid_missing_parameter_tests/`    | Requests with missing parameter information.           |
| `prompt_injection_instruction_tests/` | Prompts containing instruction-injection attempts.     |
| `regex_specific_tests/`               | Requests involving regular-expression-specific values. |
| `other_language/`                     | Prompts written in another language.                   |
| `custom_function_tests/`              | Custom function definitions and matching prompts.      |

### Run the interactive test-suite selector with:
```bash
make bonus
```

>The application also supports individual custom input and function-definition files through --input and --functions_definition.


# Resources

Documentation and references
- [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers/index) - loading and running transformer language models.
- [Qwen3 model documentation](https://huggingface.co/Qwen/Qwen3-0.6B) - model used by default in this project.
- [Python re documentation](https://docs.python.org/3/library/re.html) and [regex101](https://regex101.com/) - regular expressions used to constrain numeric prefixes.
- [NumPy documentation](https://numpy.org/doc/2.5/user/index.html#user) - numerical operations used for logit masking.
- [Pydantic documentation](https://pydantic.dev/docs/validation/latest/get-started/) - validation of function definitions and input data.
- [uv documentation](https://docs.astral.sh/uv/) - Python dependency and environment management.
- [Trie (Wikipedia)](https://en.wikipedia.org/wiki/Trie) - overview of the Trie data structure.


# Use of AI
AI tools were used as a development aid throughout the project. They helped to:
- Understand concepts related to function calling, tokenization, and constrained decoding
- Discuss implementation approaches
- Analyze errors and debug issues encountered during development
- Improve documentation and docstrings.
- Identifying possible edge cases
