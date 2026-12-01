#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   mask.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 23:19:53 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/30 17:35:39 by hery-rak           ###   ########.fr      #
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
