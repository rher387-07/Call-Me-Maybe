#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   model.py                                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:04:28 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/02 21:12:45 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from enum import Enum
from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class JSONType(str, Enum):
    STRING = "string"
    NUMBER = "number"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    NULL = "null"


class StrictBaseModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ParameterDefinition(StrictBaseModel):
    type: JSONType


class ReturnDefinition(StrictBaseModel):
    type: JSONType


class FunctionDefinition(StrictBaseModel):
    name: str = Field(min_length=4, pattern=r"^fn_[a-zA-Z0-9][a-zA-Z0-9_]*$")
    description: str = Field(min_length=1)
    parameters: dict[str, ParameterDefinition]
    returns: ReturnDefinition


from pydantic import field_validator


class FunctionRegistry(StrictBaseModel):
    functions: list[FunctionDefinition] = Field(min_length=1)

    @field_validator("functions")
    @classmethod
    def validate_unique_names(
        cls,
        functions: list[FunctionDefinition],
    ) -> list[FunctionDefinition]:
        names = [function.name for function in functions]

        if len(names) != len(set(names)):
            raise ValueError("Duplicate function names")

        return functions

    def get_function(
        self,
        name: str,
    ) -> FunctionDefinition:
        for function in self.functions:
            if function.name == name:
                return function

        raise ValueError(f"Function '{name}' not found")


    def get_function_name(self) -> list[str]:
        return [
            func["name"] for func in self.get_functions_dict()
        ]


    def get_functions_dict(self) -> list[dict[str, Any]]:
        return [
            function.model_dump()
            for function in self.functions
        ]


    def get_functions_selection(self) -> list[dict[str, str]]:
        return [
            {
                "name": function.name,
                "description": function.description,
            }
            for function in self.functions
        ]

    def get_parameters_for_generation(
        self,
        function_name: str,
    ) -> list[dict[str, str]]:
        function = self.get_function(function_name)

        return [
            {
                "name": name,
                "type": parameter.type.value,
            }
            for name, parameter in function.parameters.items()
        ]

    def get_validate_type(
        self,
        function_name: str,
        generated_parameters: dict[str, Any],
    ):
        function = self.get_function(function_name)

        if not isinstance(generated_parameters, dict):
            raise ValueError("Generated parameters must be a JSON object")

        for name, parameter in function.parameters.items():
            value = generated_parameters[name]
            type = parameter.type

            if type == JSONType.STRING:
                value=str(value)
            elif type == JSONType.INTEGER:
                value=int(value)
            elif type == JSONType.NUMBER:
                value=float(value)
            generated_parameters[name]=value

        return generated_parameters

class Prompt(StrictBaseModel):
    prompt: str = Field(min_length=1)


class PromptRegistry(StrictBaseModel):
    prompt: list[Prompt] = Field(min_length=1)

    def get_prompts(self) -> list[str]:
        return [test.prompt for test in self.prompt]
