#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   trie.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 23:00:24 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/12 17:57:52 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Provide a Trie data structure for storing token sequences."""

from typing import Any


class Trie:
    """Represent a Trie for storing and retrieving token sequences.

    Each node contains token IDs as keys and child nodes as values.
    The special key "end" indicates the end of a stored sequence.

    Example:
        Given the sequences [1, 2] and [1, 2, 3], the Trie looks like:

            1
            └── 2
                ├── end: True
                └── 3
                    └── end: True

        The "end" marker indicates that [1, 2] is a complete sequence,
        even though another sequence continues with token 3.
    """

    def __init__(self) -> None:
        """Initialize an empty Trie."""
        self.graph: dict[Any, Any] = {}

    def add(self, sequence: list[int]) -> None:
        """Insert a token sequence into the Trie.

        Creates the necessary nodes for tokens that do not already exist.
        Marks the final node to indicate the end of the sequence.

        Args:
            sequence (list[int]): Token sequence to insert.
        """
        node = self.graph

        for token in sequence:
            if token not in node:
                node[token] = {}
            node = node[token]

        node["end"] = True

    def get_next_tokens(self, prefix: list[int]) -> list[int]:
        """Return the possible next tokens for a given prefix.

        Traverses the Trie using the provided prefix. If the prefix
        exists, returns the tokens available at the next level.

        Args:
            prefix (list[int]): Token sequence used to navigate the Trie.

        Returns:
            list[int]: Available next token IDs, or an empty list if
                the prefix does not exist or has no possible continuation.
        """
        node = self.graph
        list_token = []

        for token in prefix:
            if token not in node:
                return []

            node = node[token]

        for token in node:
            if token == "end":
                continue
            list_token.append(token)

        return list_token

    @classmethod
    def build_function_trie(
        cls,
        sequences: list[list[int]],
    ) -> "Trie":
        """Build a Trie from multiple token sequences.

        Args:
            sequences (list[list[int]]): Token sequences to insert
                into the Trie.

        Returns:
            Trie: Trie containing all provided token sequences.
        """
        trie = cls()

        for sequence in sequences:
            trie.add(sequence)

        return trie
