#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   vocabulary.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:38 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/24 21:28:22 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import json
from typing import Any


class VocabularyCache:
    """Cache decoded vocabulary tokens and their index."""

    def __init__(self, model: Any) -> None:
        self.token_cache = self._build_token_cache(model)
        self.token_index = self._build_token_index()

        # Compute available initial characters only once.
        self.initial_chars = set(self.token_index)

    @staticmethod
    def _get_vocab_size(model: Any) -> int:
        vocab_path = model.get_path_to_vocab_file()

        with open(vocab_path, "r", encoding="utf-8") as file:
            vocab = json.load(file)

        return len(vocab)

    def _build_token_cache(self, model: Any) -> list[str]:
        vocab_size = self._get_vocab_size(model)

        return [
            model.decode([token_id])
            for token_id in range(vocab_size)
        ]

    def _build_token_index(self) -> dict[str, list[int]]:
        token_index: dict[str, list[int]] = {}

        for token_id, token_text in enumerate(self.token_cache):
            if not token_text:
                continue

            first_char = token_text[0]

            if first_char not in token_index:
                token_index[first_char] = []

            token_index[first_char].append(token_id)

        return token_index
