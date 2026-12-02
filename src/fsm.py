#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   fsm.py                                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:04 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/02 13:35:38 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json

from .json_validators import (
    is_complete_json_number,
    is_complete_json_string,
    is_complete_json_boolean,
    is_complete_json_null,
    is_valid_json_number_prefix,
    is_valid_json_string_prefix,
    is_valid_json_boolean_prefix,
    is_valid_json_null_prefix,
)


class JSONState:
    START_OBJECT = "START_OBJECT"
    KEY = "KEY"
    COLON = "COLON"
    VALUE = "VALUE"
    SEPARATOR = "SEPARATOR"
    TERMINATOR = "TERMINATOR"
    DONE = "DONE"


class JSONParameterFSM:
    """Finite State Machine for constrained JSON generation."""

    def __init__(
        self,
        parameters: list[dict[str, str]],
    ) -> None:
        self.parameters = parameters
        self.index = 0
        self.state = JSONState.START_OBJECT
        self.key_buffer = ""
        self.value_buffer = ""
        self.value_complete = False

    def clone(self) -> "JSONParameterFSM":
        """Create a lightweight copy of the FSM."""

        candidate = object.__new__(JSONParameterFSM)

        candidate.parameters = self.parameters
        candidate.index = self.index
        candidate.state = self.state
        candidate.key_buffer = self.key_buffer
        candidate.value_buffer = self.value_buffer
        candidate.value_complete = self.value_complete

        return candidate

    def snapshot(self) -> tuple[int, str, str, str, bool]:
        """Save the current FSM state."""

        return (
            self.index,
            self.state,
            self.key_buffer,
            self.value_buffer,
            self.value_complete,
        )

    def restore(
        self,
        snapshot: tuple[int, str, str, str, bool],
    ) -> None:
        """Restore a previously saved FSM state."""

        (
            self.index,
            self.state,
            self.key_buffer,
            self.value_buffer,
            self.value_complete,
        ) = snapshot

    def is_complete_value(self) -> bool:
        """Check whether the current value is complete."""

        value_type = self.parameters[self.index]["type"]

        if value_type == "number":
            return (
                is_complete_json_number(self.value_buffer)
                and (
                    "." in self.value_buffer
                    or "e" in self.value_buffer.lower()
                )
            )

        if value_type == "integer":
            return (
                is_complete_json_number(self.value_buffer)
                and "." not in self.value_buffer
                and "e" not in self.value_buffer.lower()
            )

        if value_type == "string":
            return is_complete_json_string(self.value_buffer)

        if value_type == "boolean":
            return is_complete_json_boolean(self.value_buffer)

        if value_type == "null":
            return is_complete_json_null(self.value_buffer)

        return False

    def is_valid_value_prefix(self) -> bool:
        """Check whether the current value is a valid prefix."""

        value_type = self.parameters[self.index]["type"]

        if value_type == "number":
            return is_valid_json_number_prefix(self.value_buffer)

        if value_type == "integer":
            return (
                is_valid_json_number_prefix(self.value_buffer)
                and "." not in self.value_buffer
                and "e" not in self.value_buffer.lower()
            )

        if value_type == "string":
            return is_valid_json_string_prefix(self.value_buffer)

        if value_type == "boolean":
            return is_valid_json_boolean_prefix(self.value_buffer)

        if value_type == "null":
            return is_valid_json_null_prefix(self.value_buffer)

        return False

    def _consume_value_character(self, char: str) -> bool:
        """Consume one character belonging to a JSON value."""

        self.value_buffer += char

        if not self.is_valid_value_prefix():
            return False

        self.value_complete = self.is_complete_value()

        return True

    def _is_valid_value_candidate(self, candidate: str) -> bool:
        """Check whether a candidate extends the current value."""

        value_type = self.parameters[self.index]["type"]

        if value_type == "number":
            return is_valid_json_number_prefix(candidate)

        if value_type == "integer":
            return (
                is_valid_json_number_prefix(candidate)
                and "." not in candidate
                and "e" not in candidate.lower()
            )

        if value_type == "string":
            return is_valid_json_string_prefix(candidate)

        if value_type == "boolean":
            return is_valid_json_boolean_prefix(candidate)

        if value_type == "null":
            return is_valid_json_null_prefix(candidate)

        return False

    def _consume_separator(self, char: str) -> bool:
        """Consume the separator after a parameter value."""

        if char.isspace():
            return True

        last_parameter = self.index == len(self.parameters) - 1

        if last_parameter:
            if char == "}":
                self.state = JSONState.TERMINATOR
                return True
            return False

        if char == ",":
            self.index += 1
            self.key_buffer = ""
            self.value_buffer = ""
            self.value_complete = False
            self.state = JSONState.KEY
            return True

        return False

    def feed(self, content: str) -> bool:
        """Feed text into the FSM."""

        for char in content:

            if self.state == JSONState.START_OBJECT:
                if char.isspace():
                    continue

                if char == "{":
                    self.state = JSONState.KEY
                    continue

                return False

            if self.state == JSONState.KEY:
                expected_key = json.dumps(
                    self.parameters[self.index]["name"],
                    ensure_ascii=False,
                )

                if not self.key_buffer and char.isspace():
                    continue

                self.key_buffer += char

                if not expected_key.startswith(self.key_buffer):
                    return False

                if self.key_buffer == expected_key:
                    self.state = JSONState.COLON

                continue

            if self.state == JSONState.COLON:
                if char.isspace():
                    continue

                if char == ":":
                    self.state = JSONState.VALUE
                    continue

                return False

            if self.state == JSONState.VALUE:

                if not self.value_buffer and char.isspace():
                    continue

                if self.value_complete:
                    if char.isspace():
                        self.state = JSONState.SEPARATOR
                        continue

                    if char in ",}":
                        self.state = JSONState.SEPARATOR

                        if not self._consume_separator(char):
                            return False

                        continue

                    # A complete value may still be extended.
                    if self._is_valid_value_candidate(
                        self.value_buffer + char
                    ):
                        self.value_buffer += char
                        self.value_complete = self.is_complete_value()
                        continue

                    return False
                if not self._consume_value_character(char):
                    return False

                continue

            if self.state == JSONState.SEPARATOR:
                if not self._consume_separator(char):
                    return False

                continue

            if self.state == JSONState.TERMINATOR:
                if char == "$":
                    self.state = JSONState.DONE
                    continue

                return False

            if self.state == JSONState.DONE:
                return False

        return True

    def can_feed(self, content: str) -> bool:
        """Check content without modifying the current FSM."""

        snapshot = self.snapshot()

        try:
            return self.feed(content)
        finally:
            self.restore(snapshot)

    def get_allowed_initial_chars(
        self,
        available_chars: set[str],
    ) -> set[str]:
        """Return possible first characters for the current FSM state."""

        allowed: set[str] = set()

        if self.state == JSONState.START_OBJECT:
            return {"{"} & available_chars

        if self.state == JSONState.KEY:
            if not self.key_buffer:
                allowed.update(
                    char
                    for char in available_chars
                    if char.isspace()
                )

            expected = json.dumps(
                self.parameters[self.index]["name"],
                ensure_ascii=False,
            )

            if expected.startswith(self.key_buffer):
                next_index = len(self.key_buffer)

                if next_index < len(expected):
                    allowed.add(expected[next_index])

            return allowed & available_chars

        if self.state == JSONState.COLON:
            allowed.update(
                char
                for char in available_chars
                if char.isspace()
            )
            allowed.add(":")
            return allowed & available_chars

        if self.state == JSONState.VALUE:

            if not self.value_buffer:
                allowed.update(
                    char
                    for char in available_chars
                    if char.isspace()
                )

            else:
                value_type = self.parameters[self.index]["type"]

                if self.is_complete_value():
                    allowed.update(
                        char
                        for char in available_chars
                        if char.isspace()
                    )

                    last_parameter = (
                        self.index == len(self.parameters) - 1
                    )

                    separator = "}" if last_parameter else ","
                    allowed.add(separator)

                for char in available_chars:

                    if char in ",}":
                        continue

                    if char.isspace():
                        if value_type == "string":
                            if self._is_valid_value_candidate(
                                self.value_buffer + char
                            ):
                                allowed.add(char)

                        elif self.is_complete_value():
                            allowed.add(char)

                        continue

                    if self._is_valid_value_candidate(
                        self.value_buffer + char
                    ):
                        allowed.add(char)

            if not self.value_buffer:
                value_type = self.parameters[self.index]["type"]

                initial_chars = {
                    "number": set("-0123456789"),
                    "integer": set("-0123456789"),
                    "string": {'"'},
                    "boolean": {"t", "f"},
                    "null": {"n"},
                }

                allowed.update(initial_chars.get(value_type, set()))

            return allowed & available_chars

        if self.state == JSONState.SEPARATOR:
            allowed.update(
                char
                for char in available_chars
                if char.isspace()
            )

            last_parameter = self.index == len(self.parameters) - 1
            allowed.add("}" if last_parameter else ",")

            return allowed & available_chars

        if self.state == JSONState.TERMINATOR:
            return {"$"} & available_chars

        return set()
