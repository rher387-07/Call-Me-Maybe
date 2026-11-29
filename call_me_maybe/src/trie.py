#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   trie.py                                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/17 23:00:24 by hery-rak            #+#    #+#            #
#   Updated: 2026/11/18 00:44:26 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Trie:
    def __init__(self):
        self.graph = {}

    def insert(self, sequence: list[int]) -> None:
        node = self.graph
        for token in sequence:
            if token not in node:
                node[token] = {}
            node = node[token]
        node["end"] = True

    def get_next_tokens(self, prefix: list[int]) -> list[int]:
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
    
    def is_terminal(self, prefix: list[int]) -> bool:
        node = self.graph

        for token in prefix:
            if token not in node:
                return False

            node = node[token]

        return node.get("end", False)
    
# @staticmethod
def build_function_trie(
    sequences: list[list[int]],
) -> Trie:
    trie = Trie()

    for sequence in sequences:
        trie.insert(sequence)

    return trie