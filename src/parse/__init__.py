#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __init__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/10 17:44:09 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 18:14:41 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Expose the public parsing and error-handling components.

This module provides access to the parser and the exceptions used
throughout the parsing package.
"""

from .error import (
    Error,
    OutputError,
    GenerationError,
)
from .parser import Parser

__all__ = ["Parser", "Error", "OutputError", "GenerationError"]
