#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   mask.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 23:19:53 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 21:10:01 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import numpy as np


def mask_logits(
    logits: list[float],
    allowed_tokens: list[int],
) -> np.ndarray:
    masked_logits = np.full(len(logits), -np.inf)
    new_logits = np.asarray(logits)
    masked_logits[allowed_tokens] = new_logits[allowed_tokens]

    return masked_logits


# logits = np.array([1.2, 3.5, 0.8, 4.1, 2.7])

# allowed_tokens = [0, 2, 4]

# masked_logits = mask_logits(logits, allowed_tokens)

# print(masked_logits)