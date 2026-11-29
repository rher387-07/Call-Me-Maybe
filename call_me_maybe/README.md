*This project has been created as part of the 42 curriculum by hery-rak.*

# Call Me Maybe

## Description

Call Me Maybe translates natural-language requests into structured function calls. It uses the Qwen3-0.6B model through the provided `llm_sdk`, a Trie-constrained function-name selection phase, and progressive parameter generation.

## Generation pipeline

1. Build a prompt containing the available function names and descriptions.
2. Select a function name with token-by-token Trie-constrained decoding.
3. Build a second model context containing the original request, selected function name, parameter schema, and the beginning of the final JSON object.
4. Generate each parameter value separately. The custom `$` token terminates each value.
5. Validate each completed value against its declared scalar type.
6. Serialize string values with `json.dumps`, so quotation marks and JSON escaping are added by Python. Append each serialized value and the next fixed JSON fragment to the growing context.
7. Return the complete function-call object as valid JSON.

The parameter generator does not use an FSM. Numeric, integer, boolean, and null values are constrained by prefix validators. String values are generated as raw text and safely serialized by the code. The currently implemented parameter generator supports `string`, `number`, `integer`, `boolean`, and `null`. Object and array parameter generation require a separate structured-value decoder and are not silently treated as scalar values.

## Requirements

- Python 3.13 or later (matching the current lockfile)
- `uv`
- The provided `llm_sdk` package

## Installation

```bash
uv sync
```

## Run

Run with the default paths:

```bash
uv run python -m src
```

The command-line interface supports custom input, function-definition, and output
files:

```bash
uv run python -m src \
  --functions_definition data/input/functions_definition.json \
  --input data/input/function_calling_tests.json \
  --output data/output/function_calling_results.json
```

All three arguments are optional. Their defaults are the paths shown above.
The `--functions-definition` spelling is also accepted as an alias for
`--functions_definition`.

Run the focused parameter tests with:

```bash
uv run python -m src.test
```

Run the end-to-end test prompts with:

```bash
uv run python -m src.test_llm
```

## Project structure

- `src/generate_name.py`: function-name generation; unchanged by the parameter redesign.
- `src/generate_param.py`: sequential parameter orchestration and JSON assembly.
- `src/value_generation.py`: one-value-at-a-time constrained decoding.
- `src/value_validator.py`: final JSON value/type validation.
- `src/json_validators.py`: scalar JSON prefix and completion validators.
- `src/vocabulary.py`: decoded vocabulary cache and first-character index.
- `src/mask.py`: logits masking.
- `src/prompt.py`: selection and progressive-generation prompts.

## Testing and limitations

The included LLM tests require the model to be available through `llm_sdk`. The generation logic also depends on the custom terminator token ID `3`, which must decode to `$` in the supplied model vocabulary. Model extraction accuracy is separate from JSON/type validity: constrained decoding guarantees valid scalar syntax and types, not that the extracted semantic value is always correct.

## Resources

- The project subject: `call_me_maybe` (version 1.5).
- The provided `llm_sdk` wrapper and Qwen3-0.6B model.
- AI assistance was used for architecture discussion, implementation review, and test design. All generated code must be understood and validated by the project author.
