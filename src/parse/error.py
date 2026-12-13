#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   error.py                                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 18:32:21 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 20:40:00 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


"""Define custom exceptions and error display utilities."""

import sys

from ..utils.utils import TerminalColors


class Error(Exception):
    """Base exception for application-specific errors.

    This class extends the built-in Exception class and provides
    a custom error display method using the application's terminal
    formatting and color configuration.

    Attributes:
        message (str): Description of the error.
    """

    def __init__(self, msg: str) -> None:
        """Initialize an application-specific exception.

        Args:
            message (str): Description of the error.
        """
        super().__init__(msg)
        self.msg = msg

    def show(self) -> None:
        """Display the error banner and message in the terminal.

        Prints the application's ASCII art error banner followed by
        the exception message. Both are written to standard error
        using the configured error color.
        """
        error = """
░▒▓████████▓▒░▒▓███████▓▒░░▒▓███████▓▒░ ░▒▓██████▓▒░░▒▓███████▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓██████▓▒░ ░▒▓███████▓▒░░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░
░▒▓████████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░
"""
        print(
            f"{TerminalColors.ERROR}{error}{TerminalColors.RESET}",
            file=sys.stderr)
        print(
            f"{TerminalColors.ERROR}Error: {self.msg}\n{TerminalColors.RESET}",
            file=sys.stderr
        )


class FileError(Error):
    """Raised when a required file cannot be opened, accessed, or read."""


class JSONError(Error):
    """Raised when JSON content is malformed or has an unexpected structure."""


class ValidationError(Error):
    """Raised when input data fails schema or application validation."""


class GenerationError(Error):
    """Raised when function selection or parameter generation fails."""


class DuplicateKey(Error):
    """Raised when duplicate keys are detected in a data structure."""


class OutputError(Error):
    """Raised when generated output cannot be serialized or written."""
