#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   generate_name.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/18 00:04:03 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/07 09:38:33 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import numpy as np
from typing import Any

from .trie import Trie
from .mask import mask_logits
from .error import GenerationError


def generate_function_name(
    model: Any,
    trie: Trie,
    ids: list[int],
) -> str:

    prefix = []
    input_ids = ids.copy()
    terminator_id = model.encode("$")[0].tolist()[0]
    # print(terminator_id[0])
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

def encode_function_name(
    model: Any,
    function_names: list[str],
) -> list[list[int]]:
    try:
        return [model.encode(func + '$')[0].tolist() for func in function_names]
    except Exception as e:
        raise GenerationError(f"Could not encode function names: {e}")
