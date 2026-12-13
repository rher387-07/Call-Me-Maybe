#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   vocabulary.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/23 22:33:38 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 14:40:40 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


"""Provide vocabulary caching and token indexing utilities."""

import json
from typing import Any


class VocabularyCache:
    """Cache decoded vocabulary tokens and index them by first character.

    The vocabulary is loaded from the model's vocabulary file. Each token
    ID is decoded individually and stored in token_cache. A secondary
    index maps each token's first character to its corresponding token IDs.

    Example:
        Given the following decoded tokens:

            token_cache = [
                "Hello",
                "Help",
                "World",
                "Hi",
                "",
                "House",
            ]

        The resulting token_index is:

            {
                "H": [0, 1, 3, 5],
                "W": [2],
            }

        Each key represents the first character of the tokens, and its
        value contains the corresponding token IDs. Empty tokens are ignored.

    Attributes:
        token_cache (list[str]): Decoded text associated with each token ID.
        token_index (dict[str, list[int]]): Mapping of first characters
            to token IDs starting with those characters.
    """

    def __init__(self, model: Any) -> None:
        """Initialize the vocabulary cache for a model.

        Builds the decoded token cache and its first-character index.

        Args:
            model (Any): Model providing access to its vocabulary file
                and token decoding functionality.
        """
        self.token_cache = self._build_token_cache(model)
        self.token_index = self._build_token_index()

    @staticmethod
    def _get_vocab_size(model: Any) -> int:
        """Retrieve the number of tokens in the model vocabulary.

        Loads the vocabulary JSON file specified by the model and
        counts the number of entries.

        Args:
            model (Any): Model providing the vocabulary file path.

        Returns:
            int: Number of entries in the vocabulary file.
        """
        vocab_path = model.get_path_to_vocab_file()

        with open(vocab_path, "r", encoding="utf-8") as file:
            vocab = json.load(file)

        return len(vocab)

    def _build_token_cache(self, model: Any) -> list[str]:
        """Decode and cache all tokens from the model vocabulary.

        Each token ID is decoded individually and stored at the
        corresponding position in the cache.

        Args:
            model (Any): Model providing token decoding functionality.

        Returns:
            list[str]: Decoded token texts indexed by token ID.
        """
        vocab_size = self._get_vocab_size(model)

        return [
            model.decode([token_id])
            for token_id in range(vocab_size)
        ]

    def _build_token_index(self) -> dict[str, list[int]]:
        """Build an index of token IDs grouped by their first character.

        Empty decoded tokens are ignored. Each non-empty token is
        associated with its first character in the index.

        Returns:
            dict[str, list[int]]: Mapping of first characters to
                their corresponding token IDs.
        """
        token_index: dict[str, list[int]] = {}

        for token_id, token_text in enumerate(self.token_cache):
            if not token_text:
                continue

            first_char = token_text[0]
            if first_char not in token_index:
                token_index[first_char] = []

            token_index[first_char].append(token_id)
        return token_index
