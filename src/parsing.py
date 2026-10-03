import json
from pathlib import Path
from typing import Any

from model import FunctionDefinition


def parse_functions(path: str) -> list[FunctionDefinition]:
    """Load and validate function definitions from a JSON file.

    Args:
        path: Path to the functions definition JSON file.

    Returns:
        A list of validated function definitions.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the JSON structure is invalid.
    """
    file_path = Path(path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Function file not found: {path}")

    try:
        with file_path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON: {e}") from e

    if not isinstance(data, list):
        raise ValueError("Function definitions must be a JSON array.")

    try:
        return [FunctionDefinition.model_validate(item) for item in data]
    except Exception as e:
        raise ValueError(
            f"Invalid function definition: {e}"
        ) from e
        
        
def build_prompt(
    user_prompt: str,
    functions: list[FunctionDefinition],
) -> str:
    """Build the prompt sent to the LLM."""

    function_descriptions = []

    for function in functions:
        parameters = []

        for name, parameter in function.parameters.items():
            parameters.append(
                f"{name}: {parameter.type}"
            )

        params = ", ".join(parameters)

        function_descriptions.append(
            f"{function.name}({params}) - "
            f"{function.description}"
        )

    available_functions = "\n".join(function_descriptions)

    return f"""You are a function calling assistant.

    Your task is to select the function that matches the user's request.

    Available functions:
    {available_functions}

    User request:
    {user_prompt}

    Select the most appropriate function and provide "
    "the required parameters.
    """