#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_name.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/18 00:04:03 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/18 00:42:31 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import numpy as np
from typing import Any

from .trie import Trie
from .mask import mask_logits

def generate_function_name(
    model: Any,
    trie: Trie,
    ids: list[int],
    terminator_id: int = 3,
) -> str:

    prefix = []
    input_ids = ids.copy()

    while True:
        allowed_tokens = trie.get_next_tokens(prefix)
        if not allowed_tokens:
            raise RuntimeError("No valid continuation in Trie")

        logits = model.get_logits_from_input_ids(input_ids)
        masked_logits = mask_logits(logits, allowed_tokens)
        next_token = int(np.argmax(masked_logits))
        prefix.append(next_token)
        input_ids.append(next_token)

        if next_token == terminator_id:
            break

    return model.decode(prefix[:-1])