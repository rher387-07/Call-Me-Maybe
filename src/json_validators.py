#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   json_validators.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:16 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/01 15:48:55 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import re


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


def is_complete_json_number(value: str) -> bool:
    return re.fullmatch(NUMBER_PATTERN, value) is not None


def is_valid_json_number_prefix(value: str) -> bool:
    if value == "-":
        return True

    return re.fullmatch(NUMBER_PREFIX_PATTERN, value) is not None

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


def is_complete_json_string(value: str) -> bool:
    return re.fullmatch(JSON_STRING_PATTERN, value) is not None


def is_valid_json_string_prefix(value: str) -> bool:
    if not value or value[0] != '"':
        return False

    if is_complete_json_string(value):
        return True

    return re.fullmatch(JSON_STRING_PREFIX_PATTERN, value) is not None


BOOLEAN_PATTERN = r"(?:true|false)"

BOOLEAN_PREFIX_PATTERN = (
    r"(?:t(?:r(?:u(?:e)?)?)?|f(?:a(?:l(?:s(?:e)?)?)?)?)"
)


def is_complete_json_boolean(value: str) -> bool:
    return re.fullmatch(BOOLEAN_PATTERN, value) is not None


def is_valid_json_boolean_prefix(value: str) -> bool:
    if not value:
        return False

    return re.fullmatch(BOOLEAN_PREFIX_PATTERN, value) is not None


NULL_PATTERN = r"null"

NULL_PREFIX_PATTERN = r"n(?:u(?:l(?:l)?)?)?"


def is_complete_json_null(value: str) -> bool:
    return re.fullmatch(NULL_PATTERN, value) is not None


def is_valid_json_null_prefix(value: str) -> bool:
    if not value:
        return False

    return re.fullmatch(NULL_PREFIX_PATTERN, value) is not None


