#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   model.py                                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:04:28 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 17:44:36 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Define and validate function definitions and prompt registries.

This module uses Pydantic to validate function schemas, parameter types,
return types, and prompt collections.

It provides strict data models, duplicate function name validation,
and helper methods to retrieve and serialize registered definitions.
"""

from enum import Enum
from importlib import import_module

try:
    pydantic = import_module("pydantic")
    BaseModel = getattr(pydantic, "BaseModel")
    ConfigDict = getattr(pydantic, "ConfigDict")
    Field = getattr(pydantic, "Field")
    field_validator = getattr(pydantic, "field_validator")
except (ImportError, AttributeError) as e:
    raise ImportError(
        "Pydantic is required to validate function definitions"
    ) from e


class JSONType(str, Enum):
    """Represent the supported JSON data types.

    Inheriting from both `str` and `Enum` allows enum members to behave
    like strings while retaining the benefits of enumerations.

    For example:
        JSONType.STRING == "string"
        JSONType.STRING.value == "string"

    Attributes:
        STRING: String data type.
        NUMBER: Numeric data type.
        INTEGER: Integer data type.
        BOOLEAN: Boolean data type.
        NULL: Null data type.
        OBJECT: JSON object data type.
        ARRAY: JSON array data type.
    """

    STRING = "string"
    NUMBER = "number"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    NULL = "null"
    OBJECT = "object"
    ARRAY = "array"


class StrictBaseModel(BaseModel):  # type: ignore
    """Provide a strict base model for all data schemas.

    Extra fields are forbidden to ensure that input data only contains
    explicitly declared attributes.
    """

    model_config = ConfigDict(extra="forbid")


class BonusConfig(StrictBaseModel):
    """Define and validate the configuration for bonus mode.

    Attributes:
        model: Name of the selected language model.
        confirmation: Whether the user confirmed the configuration.
        visualisation: Selected output visualization mode.
        caching: Whether cache information should be displayed.
    """

    model: str
    confirmation: bool
    visualisation: str
    caching: bool


class TestSuiteConfig(StrictBaseModel):
    """Define and validate the configuration for the test suite mode.

    Attributes:
        type_test: Selected test suite category.
        confirmation: Whether the user confirmed the selection.
    """

    type_test: str
    confirmation: bool


class ParameterDefinition(StrictBaseModel):
    """Define the expected data type of a function parameter.

    Attributes:
        type: JSON data type expected for the parameter.
    """

    type: JSONType


class ReturnDefinition(StrictBaseModel):
    """Define the expected return type of a function.

    Attributes:
        type: JSON data type expected as the function result.
    """

    type: JSONType


class FunctionDefinition(StrictBaseModel):
    """Define the structure and metadata of a function.

    The function name must follow the `fn_` prefix convention.
    The description must not be empty.

    An empty parameters dictionary is allowed, meaning that a function
    can be defined without parameters.

    Attributes:
        name: Unique function identifier starting with `fn_`.
        description: Human-readable description of the function.
        parameters: Mapping of parameter names to their definitions.
        returns: Definition of the function return type.
    """

    name: str = Field(
        min_length=4,
        pattern=r"^fn_[a-zA-Z0-9][a-zA-Z0-9_]*$",
    )
    description: str = Field(min_length=1)
    parameters: dict[str, ParameterDefinition]
    returns: ReturnDefinition


class FunctionRegistry(StrictBaseModel):
    """Store and manage a collection of function definitions.

    Ensures that the registry contains at least one function and that
    all function names are unique.

    Attributes:
        functions: List of registered function definitions.
    """

    functions: list[FunctionDefinition] = Field(min_length=1)

    @field_validator("functions")
    @classmethod
    def validate_unique_names(
        cls,
        functions: list[FunctionDefinition],
    ) -> list[FunctionDefinition]:
        """Validate that all function names are unique.

        Args:
            functions: List of function definitions to validate.

        Raises:
            ValueError: If duplicate function names are found.

        Returns:
            The validated list of function definitions.
        """
        names = [function.name for function in functions]

        if len(names) != len(set(names)):
            raise ValueError("Duplicate function names")

        return functions

    def get_function(
        self,
        name: str,
    ) -> FunctionDefinition:
        """Retrieve a function definition by its name.

        Args:
            name: Name of the function to retrieve.

        Raises:
            ValueError: If no function with the given name exists.

        Returns:
            The matching function definition.
        """
        for function in self.functions:
            if function.name == name:
                return function

        raise ValueError(f"Function '{name}' not found")

    def get_function_name(self) -> list[str]:
        """Retrieve the names of all registered functions.

        Returns:
            A list containing the names of all registered functions.
        """
        return [
            function.name for function in self.functions
        ]

    def get_functions_selection(self) -> list[dict[str, str]]:
        """Retrieve function names and descriptions for selection.

        Returns:
            A list of dictionaries containing each function's name
            and description.
        """
        return [
            {
                "name": function.name,
                "description": function.description,
            }
            for function in self.functions
        ]

    def get_parameters_generation(
        self,
        function_name: str,
    ) -> list[dict[str, str]]:
        """Retrieve parameter names and types for a specific function.

        Args:
            function_name: Name of the function whose parameters
                should be retrieved.

        Returns:
            A list of dictionaries containing each parameter's name
            and JSON data type.
        """
        function = self.get_function(function_name)

        return [
            {
                "name": name,
                "type": parameter.type.value,
            }
            for name, parameter in function.parameters.items()
        ]


class Prompt(StrictBaseModel):
    """Define and validate a single prompt.

    Attributes:
        prompt: Non-empty text content of the prompt.
    """

    prompt: str = Field(min_length=1)


class PromptRegistry(StrictBaseModel):
    """Store and manage a collection of prompts.

    Ensures that the registry contains at least one prompt.

    Attributes:
        prompt: List of validated prompt definitions.
    """

    prompt: list[Prompt] = Field(min_length=1)

    def get_prompts(self) -> list[str]:
        """Retrieve the text content of all registered prompts.

        Returns:
            A list containing the text of each registered prompt.
        """
        return [test.prompt for test in self.prompt]
