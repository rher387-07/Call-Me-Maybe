#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   mask.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 23:19:53 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 17:54:36 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Provide utilities for selecting the highest allowed logit."""

from typing import Any

import numpy as np
from numpy.typing import NDArray


def get_max_logit_index(
    model: Any,
    input_ids: list[int],
    allowed: list[int],
) -> int:
    """Return the index of the highest logit among allowed tokens.

    Args:
        model (Any): Model used to compute logits from input token IDs.
        input_ids (list[int]): Token IDs provided as input to the model.
        allowed (list[int]): Indices of tokens allowed during selection.

    Returns:
        int: Index of the allowed token with the highest logit.

    Raises:
        ValueError: If no allowed tokens are provided.
    """
    logits = model.get_logits_from_input_ids(input_ids)

    return int(np.argmax(mask_logits(logits, allowed)))


def mask_logits(
    logits: list[float] | NDArray[np.floating[Any]],
    allowed_tokens: list[int],
) -> NDArray[np.floating[Any]]:
    """Mask logits corresponding to tokens that are not allowed.

    Args:
        logits (list[float] | NDArray[np.floating[Any]]):
            Original logit values for each token.
        allowed_tokens (list[int]): Indices of tokens whose logits
            should remain unchanged.

    Returns:
        NDArray[np.floating[Any]]: Array containing the original logits
            at allowed indices and negative infinity elsewhere.

    Raises:
        ValueError: If no allowed tokens are provided.
        IndexError: If an allowed token index is out of range.
    """
    if not allowed_tokens:
        raise ValueError("At least one allowed token is required.")

    logits_array = np.asarray(logits)
    if any(
        index < 0
        or index >= len(logits_array)
        for index in allowed_tokens
    ):
        raise IndexError("An allowed token index is out of range.")

    masked_logits = np.full_like(logits_array, -np.inf, dtype=float)
    masked_logits[allowed_tokens] = logits_array[allowed_tokens]

    return masked_logits
