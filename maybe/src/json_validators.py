#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   json_validators.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:16 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 21:57:01 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import re


# Number validators
NUMBER_PATTERN = (
    r"-?"
    r"(?:0|[1-9][0-9]*)"
    r"(?:\.[0-9]+)?"
    r"(?:[eE][+-]?[0-9]+)?"
)

NUMBER_PREFIX_PATTERN = (
    r"-?"
    r"(?:0|[1-9][0-9]*)"
    r"(?:\.[0-9]*)?"
    r"(?:[eE][+-]?[0-9]*)?"
)

NUMBER_REGEX = re.compile(NUMBER_PATTERN)
NUMBER_PREFIX_REGEX = re.compile(NUMBER_PREFIX_PATTERN)


def is_complete_json_number(value: str) -> bool:
    return NUMBER_REGEX.fullmatch(value) is not None


def is_valid_json_number_prefix(value: str) -> bool:
    if value == "-":
        return True

    return NUMBER_PREFIX_REGEX.fullmatch(value) is not None


# String validators
JSON_ESCAPE_PATTERN = r'\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4})'
JSON_CHAR_PATTERN = r'[^"\\\x00-\x1f]'

JSON_STRING_PATTERN = (
    r'"'
    r'(?:'
    + JSON_CHAR_PATTERN
    + r'|'
    + JSON_ESCAPE_PATTERN
    + r')*'
    r'"'
)

JSON_STRING_PREFIX_PATTERN = (
    r'"'
    r'(?:'
    + JSON_CHAR_PATTERN
    + r'|'
    + JSON_ESCAPE_PATTERN
    + r')*'
    r'(?:\\(?:u[0-9a-fA-F]{0,3})?)?'
)

JSON_STRING_REGEX = re.compile(JSON_STRING_PATTERN)
JSON_STRING_PREFIX_REGEX = re.compile(JSON_STRING_PREFIX_PATTERN)


def is_complete_json_string(value: str) -> bool:
    return JSON_STRING_REGEX.fullmatch(value) is not None


def is_valid_json_string_prefix(value: str) -> bool:
    if not value or value[0] != '"':
        return False

    if is_complete_json_string(value):
        return True

    return JSON_STRING_PREFIX_REGEX.fullmatch(value) is not None


# Boolean validators
BOOLEAN_PATTERN = r"(?:true|false)"

BOOLEAN_PREFIX_PATTERN = (
    r"(?:t(?:r(?:u(?:e)?)?)?|f(?:a(?:l(?:s(?:e)?)?)?)?)"
)

BOOLEAN_REGEX = re.compile(BOOLEAN_PATTERN)
BOOLEAN_PREFIX_REGEX = re.compile(BOOLEAN_PREFIX_PATTERN)


def is_complete_json_boolean(value: str) -> bool:
    return BOOLEAN_REGEX.fullmatch(value) is not None


def is_valid_json_boolean_prefix(value: str) -> bool:
    if not value:
        return False

    return BOOLEAN_PREFIX_REGEX.fullmatch(value) is not None


NULL_PATTERN = r"null"
NULL_PREFIX_PATTERN = r"n(?:u(?:l(?:l)?)?)?"

NULL_REGEX = re.compile(NULL_PATTERN)
NULL_PREFIX_REGEX = re.compile(NULL_PREFIX_PATTERN)


def is_complete_json_null(value: str) -> bool:
    return NULL_REGEX.fullmatch(value) is not None


def is_valid_json_null_prefix(value: str) -> bool:
    if not value:
        return False

    return NULL_PREFIX_REGEX.fullmatch(value) is not None

INTEGER_PATTERN = r"-?(?:0|[1-9][0-9]*)"
INTEGER_REGEX = re.compile(INTEGER_PATTERN)


def is_complete_json_integer(value: str) -> bool:
    return INTEGER_REGEX.fullmatch(value) is not None


def is_valid_json_integer_prefix(value: str) -> bool:
    if value == "-":
        return True

    return INTEGER_REGEX.fullmatch(value) is not None
