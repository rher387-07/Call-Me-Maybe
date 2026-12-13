#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   prompt.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 21:37:04 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 17:54:49 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Build prompts for function selection and parameter generation."""


class BuildPrompt:
    """Build prompts used to interact with a function-calling model.

    Attributes:
        user_query (str): Original request provided by the user.
    """

    def __init__(self, user_query: str) -> None:
        """Initialize the prompt builder.

        Args:
            user_query (str): User's original request.
        """
        self.user_query = user_query

    def build_selection_prompt(
        self,
        func: list[dict[str, str]],
    ) -> str:
        """Build a prompt for selecting the most appropriate function.

        Each available function is represented by its name and description.
        The user's request is included to provide context for the selection.

        Args:
            func (list[dict[str, str]]): Available functions, each containing
                a name and a description.

        Returns:
            str: Formatted prompt requesting the selection of a function.
        """
        prompt = "You are a function selection assistant.\n"
        prompt += "Choose the most appropriate function "
        prompt += "for the user's request.\n\n"
        prompt += "Available functions:\n"

        for function in func:
            prompt += (
                f"- {function['name']}: "
                f"{function['description']}\n"
            )

        prompt += f"\nUser request: {self.user_query}\n"
        prompt += "\nSelected function:"

        return prompt

    def build_parameters_prompt(
        self,
        parameters: list[dict[str, str]],
    ) -> str:
        """Build a prompt for generating function parameters.

        Instructs the model to extract parameter values from the user's
        request and respect the expected parameter types and regex patterns.

        Args:
            parameters (list[dict[str, str]]): Parameters to generate,
                each containing a name and a type.

        Returns:
            str: Formatted prompt requesting JSON parameter generation.
        """
        prompt = (
            "You are a JSON parameter generation wizard.\n"
            "Extract the required values by strictly adhering to "
            "the specified parameters, without making any modifications."
            "Match a regular expression pattern within a string if it "
            "corresponds to the user's request"
            "(e.g.: digit-> regex=[0-9]+; subscription: regex=subscribe).\n\n"
            "Parameters:"
        )

        for parameter in parameters:
            prompt += (
                f"- {parameter['name']}: "
                f"{parameter['type']}"
            )

        prompt += (
            f"\nUser request: {self.user_query}\n"
            "Generated parameters:"
        )

        return prompt
