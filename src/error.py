#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   error.py                                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 18:32:21 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 18:15:58 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Application-specific exceptions and error formatting."""

import sys


class Error(Exception):
    """Base exception for configuration, parsing, generation, and I/O errors"""

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
        self.error_clr = "\033[1;31m"
        self.reset_clr = "\033[0m"

    def show(self) -> None:
        error = """
░▒▓████████▓▒░▒▓███████▓▒░░▒▓███████▓▒░ ░▒▓██████▓▒░░▒▓███████▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓██████▓▒░ ░▒▓███████▓▒░░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░
"""
        print(f"{self.error_clr}{error}{self.reset_clr}", file=sys.stderr)
        print(f"{self.error_clr}Error: {self.message}\n{self.reset_clr}",
              file=sys.stderr)


class FileError(Error):
    """Raised when a required file cannot be opened or read."""


class JSONError(Error):
    """Raised when JSON content is malformed or has the wrong top-level type"""


class ValidationError(Error):
    """Raised when Pydantic or application validation fails."""


class GenerationError(Error):
    """Raised when function or parameter generation cannot continue."""


class DuplicatKey(Error):
    """"""

class OutputError(Error):
    """Raised when generated output cannot be serialized or written."""


def validation_error(e: Exception) -> str:
    """Convert a Pydantic-style validation exception into a readable message"""
    errors = getattr(e, "errors", None)
    if not callable(errors):
        return str(e)

    details = []
    for item in errors():
        location = ".".join(str(part) for part in item.get("loc", ()))
        message = item.get("msg", str(e))
        details.append(f"{location}: {message}" if location else message)
    return "\n\t".join(details) if details else str(e)
