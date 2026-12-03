#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   vocab_bpe.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/03 10:14:36 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/03 19:12:05 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import pathlib
import json
import llm_sdk
# import tiktoken


# model = tiktoken.get_encoding("cl100k_base")


class BPE:
    def __init__(self, model):
        self.model = model
        self._new_vocab = {}

    def build_vocab(self):
        vocab = pathlib.Path(self.model.get_path_to_vocab_file())
        with vocab.open("r", encoding="utf-8") as f:
            token_to_id = json.load(f)
        self._new_vocab = {i: t for t, i in token_to_id.items()}

        return self._new_vocab
