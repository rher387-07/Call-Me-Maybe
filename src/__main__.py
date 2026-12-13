#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   __main__.py                                          :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: hery-rak <hery-rak@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/10/04 10:02:14 by hery-rak            #+#    #+#            #
#   Updated: 2026/12/13 17:10:30 by hery-rak           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

"""Main entry point for the function-calling application."""

import json
from importlib import import_module
from pathlib import Path
from time import perf_counter
from typing import Any


DEFAULT_MODEL = "Qwen/Qwen3-0.6B"
DEFAULT_VISUALISATION = "standard output"


def print_M(msg: str = "Are you trying to crash the program or what?") -> None:
    """Display a customize message if the program stops.

    Args:
        msg (str, optional): customize message
        Defaults to "Are you trying to crash the program or what?".
    """
    ascii_art = '''
⣿⢪⢨⠢⡣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣\
⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⢌⣢⣑⣥⣥⣥⣥⣑⣑⢌⠪⣂⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡨
⣿⢱⠨⡪⡘⢜⢌⢪⢘⢔⢑⢕⠸⡨⢢⠣⡱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆\
⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⢌⣢⣵⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣬⣪⢨⠪⡘⢔⡑⢕⢸⠨⡢⢣⢑
⣿⢅⢣⠪⡘⡔⡱⢨⢢⢑⠕⡌⢎⠜⢔⢱⢨⠢⢣⢑⢅⢣⠱⡘⡌⢆⢣⠱⡘⡌⡆⡣⡱⡘⡌⢆⢣⠱⡘⡌⡆⡣⡱⡘⡌⢆⢣⠱⡘⡌⢆⢣⠱⡘⡌\
⡆⡣⡱⢸⠨⡢⢣⠱⡘⡌⢆⢣⢱⢘⢌⢆⢣⠱⡘⡌⡆⢇⠣⡊⢎⠢⡣⡱⡘⡌⢆⠇⡕⢜⠌⢆⣧⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣬⠒⡜⢌⢆⢣⠪⡢⡃
⣿⢜⠰⡑⢕⢌⠪⡢⡑⡅⡣⡊⢎⠜⡌⢆⢕⢑⠥⡱⡘⡔⢕⠱⡘⡌⢎⢪⠸⡐⢕⢌⢆⠣⡊⡎⢜⠌⢎⢢⠱⡘⡔⡱⡘⢜⢌⠪⡪⡘⡌⢎⠜⡌⢆\
⢕⠜⡌⢆⢣⢑⢅⢣⠱⡸⡘⡌⢆⢕⢑⢌⢆⠣⡣⠱⡘⡌⢎⠪⡊⡪⢢⠪⡨⡊⢆⢣⢑⢅⣵⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢿⢻⢿⣿⣿⣿⣿⣿⣧⡊⢆⢕⢌⠪⡢⠪
⣿⢪⢘⢌⢆⢣⢑⠕⡌⡪⢢⠱⡡⠣⡊⢎⠢⡣⢱⠨⡒⢜⢌⠪⡪⡘⡌⢆⢣⢑⠕⢔⢅⢣⠱⡘⡔⢍⠪⡂⡇⢕⢜⠰⡑⡱⡨⡊⢆⠕⡜⢔⠱⡡⠣\
⡢⠣⡊⢎⠜⢌⡊⢆⢣⢊⠆⡕⡱⡘⡌⢆⢕⢱⢨⠱⡑⢜⢌⢪⢘⢌⢆⢣⠱⡘⡌⡆⢕⣾⣿⣿⣿⣿⣿⣿⡿⠿⢟⣛⣏⣯⣽⠵⣗⣗⣻⣛⣟⣻⣽⣽⣿⣿⣿⣿⡧⡑⡔⢅⢇⠪⡪
⣿⡊⢆⠕⡜⡰⡡⠣⡪⡘⢔⢱⢨⠱⡑⢕⠱⡘⡔⡱⢡⢃⠎⡜⡰⡑⢜⠌⡆⡣⡱⡑⡌⢆⢣⠱⡘⡌⢎⠜⢌⢆⠕⡅⡣⡊⢆⠕⡅⢇⠪⡪⡘⡌⢎\
⢜⠸⡘⡌⡪⡒⢜⠌⡆⢕⢅⠣⡊⢆⢎⢊⢆⠕⡌⢎⠜⢔⢱⠨⣊⢢⠱⡨⢪⢘⠔⢅⣾⣿⣿⡿⢿⣻⣫⠵⣗⣿⣻⣻⣫⣷⡾⢿⣛⣟⣽⣽⣾⣵⣭⣿⣿⣿⣿⣿⣿⢐⢅⠣⡊⡪⠢
⣿⠜⡌⡪⢢⠱⡘⢜⠰⡑⡅⢇⠪⡪⡘⡌⢎⢜⠰⡑⡅⡕⡱⡘⢔⢅⢣⠱⡘⡔⢜⠰⡑⡅⡣⡱⡑⢜⢌⠪⡊⡢⡱⡘⢔⡑⡅⢇⠪⡪⡘⡔⡱⡘⢔\
⢅⢣⠱⡘⢔⢅⢣⠱⡘⡌⢆⢣⠱⡑⡌⡆⢕⠱⡘⡌⢎⠪⡂⡇⢆⢣⢑⢅⢣⢡⠣⢹⣿⣯⣶⣺⠽⢭⣲⣟⣟⣟⣽⣽⣾⣶⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⢌⢆⠣⡣⡑⢕
⣿⡱⡘⡌⢆⢣⠱⡑⢕⠱⡘⡌⢎⢢⠱⡘⡌⢆⢣⠱⡨⡢⡱⡘⡔⡱⡨⢪⠨⡊⢆⢣⠱⡘⡔⡱⡘⢔⠁⠃⠑⠑⠈⠊⢒⢌⢪⢘⢌⢆⠕⠈⠂⠱⠑\
⠈⠂⠃⢕⠱⠨⠢⢣⠱⡘⡌⠂⠃⠑⡌⢎⢜⢘⢌⠪⠘⠈⠊⠈⠎⠂⠃⢑⠕⢔⡑⢽⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⣷⣷⣾⣶⣿⣶⣶⣾⣿⣿⣿⣿⡇⡪⢸⢐⢕⢑
⣿⢢⠱⡘⡌⢆⢣⠱⡡⢣⠱⡘⣌⣢⣥⣵⣬⣬⣤⣕⣑⣌⠢⡱⡨⡒⢜⢔⠱⡑⡅⡣⡱⡑⡌⢆⠎⡆⢐⣿⣧⢐⣿⡇⠈⢂⣁⡑⠈⢆⠅⢸⡷⢠⣾\
⡿⢿⣷⡀⢰⣶⡄⠁⡃⠑⡀⣺⣿⡀⢜⠐⠁⠑⢅⢁⣾⡿⢿⣷⡄⢸⡇⠠⢣⠱⣘⢸⣿⣿⣿⣿⣿⢿⢿⢿⢿⢿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⡪⢢⠱⡨⡢
⣿⢅⢣⠱⡸⡘⢌⠪⣘⣤⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣔⣅⠣⡢⢣⠱⡘⡔⡑⡌⡪⡂⢇⠪⢀⣿⣿⣴⣿⡇⢰⣿⠋⣿⣧⠀⢅⢈⠁⢸⣿\
⡇⠸⠿⠇⢻⣿⡏⢸⣿⣿⡇⣺⣿⡀⢂⢀⣿⡀⡁⢸⣿⡇⠸⠿⠇⠈⡁⢌⢆⢣⢢⠩⣿⣿⣟⣭⣾⣿⣿⣿⢿⣷⣿⣿⣿⣿⢿⡿⡱⢞⠛⠉⢩⡝⣿⣿⣿⣿⣿⣿⣿⡧⢣⢑⢅⢇⠪
⣿⡊⢆⢣⠱⡘⣬⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣮⣂⢣⠱⡘⡌⡪⢢⠱⡑⠕⠠⣿⡿⣿⣿⡃⢽⣿⠀⣿⣿⠀⠕⡅⡃⢸⣿\
⡇⢠⣤⡀⢸⣿⡆⢸⣿⠇⠀⣺⣿⡀⠛⠛⣿⠛⠉⢸⣿⡇⢠⣤⡄⠨⡘⢔⠱⡨⡂⢇⢻⣿⣿⣿⡿⣫⠉⠉⢑⣓⢦⢹⣿⣿⢼⣿⣎⣛⣄⣤⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⠐⡕⢔⢅⠣
⣿⠜⡌⠆⣵⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣇⡱⡨⡊⢆⢣⠱⡑⢈⣿⡇⢹⣿⡇⢹⣿⣤⣿⡏⠠⡱⡘⠄⠸⣿\
⣧⣼⣿⠃⢸⣿⣆⢸⣿⡃⠀⣺⣿⠄⢌⢀⢉⢀⠆⠘⣿⣧⣸⣿⠇⠠⡱⡑⢕⢑⠜⡌⡪⣿⣿⣿⣷⣚⣀⢀⣐⣫⣾⡜⣿⣿⡝⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠨⡊⢆⢕⢑
⣿⡱⣘⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣎⠸⡨⠢⡣⡑⣀⢉⢁⢈⢉⢀⢄⢈⢉⠁⡄⢎⢢⠱⡩⡠⡈\
⡉⢉⢀⢔⢀⢉⢉⢈⢉⠠⡠⢈⢉⠠⡘⡔⡱⠰⡑⡅⢄⢉⠉⡁⡠⡊⢆⢎⠪⡂⡇⡪⢌⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⣿⣿⣿⢽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢑⢕⠱⡨⡊
⣿⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣌⠎⡢⡑⡆⢕⢅⢣⢑⠕⡌⢆⢕⠱⡘⡌⢆⢣⠱⡨⡒\
⠜⡌⢆⠕⡅⡕⡌⢆⢕⠱⡘⡌⢆⠇⡕⡌⢆⠲⣬⣈⡢⢑⠅⢕⠜⡌⢆⢣⢑⠕⡌⡪⠢⡹⣿⣿⣿⣿⣿⣿⣿⣿⣿⢣⣿⣿⣿⣷⣝⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⢔⢅⠣⡪⡨
⣿⣿⣿⣛⣟⣻⣛⣟⣟⣻⣻⣛⣟⣻⣻⡻⣿⢿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡑⢕⠸⡐⢕⠌⡆⡣⡊⡪⡂⢇⠕⡜⢌⢆⢣⠱⡘\
⢜⠌⡆⡣⡱⢨⢊⢆⢕⢑⠕⢜⢌⠪⡢⠪⡢⡑⢌⢻⣿⣿⣿⣦⣡⣘⣈⠆⠣⢱⢘⢌⢎⢌⢻⣿⣿⣿⣿⣿⣿⣿⣗⣿⣿⣿⣿⣿⡿⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠃⡑⡌⢎⢢⠱
⣿⣿⣿⣿⣿⢿⣛⢯⣭⣯⣭⣯⣛⣛⣻⠿⣿⣿⣿⣷⣷⣾⣾⣵⣷⣿⣾⢾⣾⣭⣭⣏⣟⢿⣿⣿⣿⡈⢎⠪⡢⢣⠱⡨⡊⢆⠕⡅⢇⢪⠢⡱⡘⡌⢎\
⢢⠣⡱⢨⢊⢆⢕⢢⢑⢅⢇⠣⡪⡘⡌⢎⠢⡣⠡⣹⣿⣿⣿⣿⣿⣿⣿⣿⣷⣷⣦⣦⣤⣌⣘⣿⣿⣿⣿⣿⣿⣿⣿⣮⣭⣷⣷⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⣏⠈⣧⠪⡘⡔⢕
⣿⣿⣟⡽⣚⣝⣭⣿⣾⣾⣾⣽⣽⣯⣟⡻⣷⣽⣭⣯⣯⣯⣯⣾⢾⠾⢾⠿⢾⢾⣾⣮⡻⢷⣿⣿⣿⣷⡡⡃⢎⢢⠣⡱⡘⡌⢎⠜⡌⢆⢣⠱⡨⢪⢘\
⢔⠱⡘⡌⢆⢕⠔⡅⡕⡢⡑⢕⠌⡆⡣⡑⡕⠜⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡡⠻⣿⣿⣿⣿⣿⣟⣿⡟⢻⢙⣿⡟⣿⡿⣿⣿⣿⣿⣿⡿⡛⡱⣇⠁⢅⣼⣷⣮⣌⡢
⣿⣿⣏⣾⣿⠿⣻⣻⣛⡿⢿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣯⣷⣷⣿⣿⣿⣿⣿⣷⣷⣯⣝⢷⣿⣿⣿⣿⡧⡊⡪⡂⢇⠪⡢⡑⠥⡱⡘⡌⢆⢣⢑⠕⡌\
⢆⢣⠱⡘⡌⢆⠣⡊⢆⠕⡜⢌⠪⢌⢆⠣⡊⢆⢌⢔⠰⣈⢙⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣄⢿⣿⣿⣿⢫⣵⡟⠀⠉⠙⠉⠉⠿⣧⣟⢿⡯⣿⣿⢏⡔⣹⠁⢿⣆⢿⣿⣿⣿⣿
⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣷⣝⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣻⣫⣯⣯⡻⣿⣿⣿⣿⣿⣿⢨⠢⡱⢡⠣⡪⠸⡘⢔⠱⡘⡌⢆⢣⠱⡘\
⡌⡆⡣⡱⡘⡌⢎⠪⡪⡘⡌⡪⡊⡪⡂⢇⢕⢱⠨⡢⠣⡊⡆⢕⢄⠝⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠉⣿⢣⠿⣿⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣷⢨⣟⣿⣾⠃⢬⣳⣯⣾⣿⣿⣿⣿
⣿⣿⠿⠿⠿⠿⠿⠿⠿⡿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⣿⣿⢅⢣⠪⡢⠣⡪⡑⢕⢑⢕⠱⡘⡌⢆⢣⠱\
⡑⡌⡪⢢⠱⡘⡌⢎⢢⠱⡨⢢⢃⢎⠜⢔⠱⡨⢪⢘⠜⡌⡪⢢⠱⡘⢔⢈⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡝⠂⢰⢿⣆⠀⠀⠀⠀⠀⣠⢢⣿⣿⣿⣽⣶⡗⠩⣲⣾⣿⣿⣿⣿⣿⣿⣿
⣿⣢⣶⣶⣷⢶⣺⣢⣦⣦⣒⡴⣬⣍⣉⠍⢯⣯⣯⣯⣯⣟⣟⠛⣙⣉⡍⣕⡲⣒⢞⣪⣉⢋⠛⠿⢿⢿⣿⡊⡢⡃⢎⠪⡢⡑⡅⡣⢪⢘⢌⢪⠸⡐⢕\
⢑⢌⢎⠢⡣⢱⢘⢌⢆⢣⠱⡑⡌⢆⠣⡣⡑⡅⡣⡑⢕⢌⠪⡂⢇⢕⢑⢅⢇⢂⢻⣿⣿⣿⣿⣿⣿⣿⣿⣥⣎⠼⣽⣿⣖⠶⡶⡶⡞⣵⣿⣿⣿⣿⣟⠏⢠⡃⣼⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣷⢛⡝⠉⠋⠛⠿⣿⣮⡻⣿⣿⣖⢽⣿⣿⢿⣿⢰⣿⣿⣏⡽⠶⠿⠾⣾⣶⣝⣿⣿⣶⣦⡱⣷⢴⢐⢕⢑⠕⡌⢆⢣⢊⢎⠢⡣⡡⢣⠱⡑\
⠥⡱⢰⠱⡘⡌⢆⢕⢌⢆⢣⠱⡘⡌⢎⢢⠱⡘⡌⡪⢢⢑⢅⠇⡕⢜⠌⡆⢕⠅⡕⢜⢻⣿⣿⣿⣿⣿⣿⣿⣿⣇⠘⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⢁⢀⢾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣮⡁⠀⠀⠀⠸⡾⢮⣹⣿⣿⢇⣟⢡⣶⣦⡙⠼⣿⡿⣛⡀⠀⠀⠈⡷⣎⣿⣿⣿⣿⣿⡇⣿⢺⢐⢅⢕⠱⡘⡌⢆⠣⡪⡘⡔⢜⢔⠱⡑\
⠕⡅⡣⡑⢕⢸⠨⡢⢱⠨⡢⢣⠱⡘⡌⢆⢣⠱⡘⡌⡪⢢⢑⢕⠸⡐⡕⠜⡔⡱⡘⡔⡢⡙⣿⣿⣿⣿⣿⣿⣿⣿⣷⣸⣅⡻⠛⣿⠿⠛⡿⠹⡛⣀⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣝⠿⣿⣿⣿⠾⢏⣿⣿⡿⣣⡞⣡⣾⣿⣿⣷⣱⣙⢷⡳⣤⣤⣤⣶⣾⡿⠟⣿⣿⣿⣿⠇⣥⢉⠆⡕⢌⠎⡜⢌⠪⡊⢆⠕⡜⡰⢡⠣⡑\
⢕⠱⡨⡊⡪⡂⢇⢪⠪⡘⡌⢆⢣⠱⡸⡘⢔⠱⡑⢜⢌⠪⡢⡑⡅⢇⠪⡊⡆⡕⡌⢆⢕⢌⢢⢙⢿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣧⡀⣦⣤⣦⣴⣵⣻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣍⡟⠿⣿⣿⣿⣶⣷⣾⣿⠿⠿⠟⢡⣫⡮⣾⣿⣿⣿⣿⣧⢻⣶⡹⢶⣯⣯⣷⣶⣾⣿⠿⠟⣟⡋⣼⣿⢐⠕⡜⢌⢪⢘⢌⢎⢪⢘⢌⢆⠕⡅⡣⡱\
⡑⡅⡣⡊⢆⠕⡅⡣⡑⢕⢸⠨⡢⢣⠱⡘⡌⢎⠪⡢⡑⢕⠌⡆⡣⡱⡑⢕⠌⡆⢎⢊⠆⡕⢌⠆⡆⢝⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣷⣽⣽⣴⣤⣤⣤⣤⣤⣦⣶⣶⣿⣿⣿⢧⣿⣿⣿⣿⣿⣿⡖⣶⣯⣴⣤⣤⣤⣤⣤⣦⣶⣷⣶⣾⣿⣗⠌⡎⢜⢌⠪⡢⢱⠰⡡⡱⡨⢢⠣⡱⡨⢢\
⠪⡨⡢⢣⢑⢅⢇⢪⠸⡨⢢⠣⢪⠢⡣⢱⢘⢌⢎⠢⡣⡑⢕⢸⠰⡨⡊⢆⢣⢊⠎⡜⢌⢪⢘⢌⠪⡢⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣸⣿⣿⣿⣿⣿⣿⣇⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣗⠱⡘⡔⢅⢣⠪⢢⠣⡱⢨⢊⢆⠣⡪⡨⢢\
⠣⡱⡘⢔⢱⠨⡢⡑⢕⠸⡐⡕⢅⢣⠪⡘⡔⡱⠰⡱⡘⡌⢎⠢⡃⡎⢜⠌⡆⢕⠱⡘⡌⢆⢣⢑⢕⠸⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢯⣿⣿⣿⣿⣿⣿⣿⣿⢼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣗⢅⠣⣊⠪⡂⡇⢕⠱⡘⡌⢆⢕⠱⡨⡊⢆\
⢣⠪⡘⡌⢆⢣⠱⡘⡌⢎⢪⢨⢊⢆⢣⠱⡨⡊⡪⢢⠱⡘⡌⢎⠜⡌⢆⢣⠪⡊⡪⡘⡌⡪⢢⠱⡘⡌⡅⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣏⢿⠿⣿⣿⣿⡿⢟⣭⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠗⢌⢎⠢⡣⢱⢘⢌⠎⡜⢌⢆⢣⢑⢕⠸⡨\
⠢⡣⢱⢘⢌⢆⢣⠱⡘⡌⢆⢕⢌⢆⠕⡅⡣⡊⡪⡂⡇⢕⠜⢔⠕⢜⠌⡆⡣⡑⠥⡱⡘⡌⢆⢣⠱⡘⡌⡪⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣷⣷⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⠠⢱⠰⡱⡘⡔⡱⡨⢪⢘⢔⠱⡨⡢⡑⢕⢌\
⢕⠜⡌⢆⠣⡊⢆⢣⠱⡘⡌⡆⢕⠔⢕⠸⡐⢕⠌⡆⡣⡑⢕⢅⢣⢑⠕⡌⢆⢣⠣⡱⢨⠪⡘⡔⢕⠱⡨⡒⠜⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⣾⣿⣿⢿⣿⡿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇⠀⢕⢑⢌⢆⠕⡌⡪⢢⠱⡘⡌⡒⡌⢎⢢⢑\
⢢⠣⡊⢎⢪⠸⡨⢢⢃⠇⡕⡸⢨⢊⢎⠪⡊⢆⢣⠱⡘⡌⢆⢕⢌⠆⡇⢎⠪⡂⢇⢪⠢⡣⢱⢘⢌⢎⢢⠱⣑⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢯⣿⣾⣿⣵⣯⣾⣿⢟⡈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠇⠠⡩⢪⢘⠔⡅⡣⡱⡘⡔⢕⠱⡘⡌⡪⡘⡌⡪\
⡂⢇⢕⢱⠨⡪⡘⡔⢅⢣⠪⡸⡐⢕⢌⢪⠸⡨⢢⠣⡱⡘⡌⢆⢕⠱⡘⡌⢎⠪⡊⢆⢣⢊⢎⢢⠱⡨⢢⠣⡢⢃⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⣱⣿⣿⡿⣫⠽⠼⣮⣮⣭⡻⢮⡳⡜⣿⣿⣿⣿⣿⣿⣿⣿⣿⡥⠀⡐⢜⠌⡆⡣⡱⢨⠢⡱⡘⢔⢕⠱⡘⡌⡪⡨⡢\
⢱⢑⢌⢆⢣⠱⡨⢪⢘⢔⢱⠨⡊⡆⢕⢅⠣⡪⠢⡣⢱⢘⢌⠪⡂⢇⠕⢜⢌⢪⠸⡨⢢⢑⢢⢑⠕⢜⢔⠱⡘⡌⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣗⣿⣿⣿⣿⣿⣿⣿⣿⣿⡺⣼⣿⢟⠎⠀⠀⠀⠀⠀⠙⢿⣷⢹⣹⢝⣿⣿⣿⣿⣿⣿⢟⡿⠉⢀⢜⠰⡑⢕⢌⠪⡂⡇⢕⠜⢔⢅⢣⠱⡘⢔⠱⡘\
⢔⢱⠨⡢⡑⢕⢸⢐⠕⡌⢆⢣⠱⡘⡔⢅⢣⠪⢪⢘⢔⠱⡘⡌⢎⠢⡍⢆⢣⢡⠣⡊⢎⠜⡌⢆⢍⢆⠕⡅⡣⠪⡸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣷⡟⣾⣿⣿⣿⣿⣿⣿⡷⣱⡿⡱⠃⠀⠀⠀⠀⠀⠀⠀⠘⣿⢺⢿⣺⣿⣿⡿⣿⠟⣟⠙⠏⠠⡑⢔⢕⢑⠕⡌⢎⠜⡌⢆⠣⡃⢎⠢⡣⢱⢑⢕⢑\
⢅⢣⠱⡘⡌⢎⠢⡣⢱⢘⢌⠆⡇⢕⠜⡌⢆⢣⠣⡱⡘⡌⡪⡘⡌⢎⠜⡌⢆⠕⡅⡣⡑⢕⢸⠨⡢⡑⢕⠸⡨⢪⠨⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⡯⣶⡽⣿⣿⣿⣿⣿⣿⢽⣿⣷⣳⣄⠀⠀⠀⠀⠀⠀⠀⢨⡇⣿⣿⣿⣺⣿⣿⢉⣴⠹⠀⠈⠆⡪⢢⢑⢅⢣⠪⡢⠣⣊⠪⡪⡘⡌⢎⠜⢔⠱⡨⠢\
⡣⡡⢣⠱⡘⡌⢎⢜⢰⢡⢑⢕⢸⠨⡪⡘⡌⢆⠣⣊⢢⠱⡘⡌⡜⢔⢱⢘⢌⢎⢢⢑⠕⡅⢕⢱⠨⡊⢎⢪⢘⢌⢪⢹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⢡⣿⣯⣿⣿⣿⣿⣿⡿⣨⣿⣿⡞⣿⣷⠀⠀⠀⠀⠀⠀⣼⢇⣿⣿⡯⣵⡿⣷⢻⠃⠃⣰⡘⢌⠪⡂⡇⠕⡅⢕⠜⡌⢆⢣⢊⢆⢣⢑⢕⢑⢅⢇⠣\
⡪⡘⡔⡱⡑⢜⢔⠱⡨⢢⢃⢎⠢⡃⢎⢢⠱⡡⢣⠢⡣⡑⢕⢌⢪⢨⠢⡃⢎⢢⢑⢅⢕⠜⡌⢆⢣⠱⡡⡱⡨⢢⠣⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⡯⣿⣿⣇⣿⣎⣿⣿⢣⣷⣿⣺⣿⡎⣿⣷⣤⣠⣤⣴⣿⣿⣝⣿⣿⡯⣿⣴⣯⠼⠃⢺⠸⡘⡌⢎⢪⢘⢌⢎⠢⡣⡊⢎⢢⠱⡨⢢⢃⠎⡜⡰⡘⡌\
⢆⢕⢌⢆⢕⠱⡨⢪⠸⡐⢕⢌⢪⠸⡨⢢⠣⡑⡅⡣⢪⢘⠔⡅⡕⠜⡌⡪⡊⢆⢕⢌⢆⠣⡊⢎⠢⡣⢱⠨⡊⢆⢣⠑⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⢯⢹⠮⣷⡽⣵⣿⡷⣿⣿⣿⡸⢼⣿⡽⣿⣿⣿⣿⣿⣿⢟⣼⡿⡟⣿⣺⣿⠏⢀⣷⡄⢎⠜⡌⡪⢢⢑⢢⢑⠕⡌⡪⡘⡔⡱⢡⢃⢎⠜⡌⡢⡱⡘\
⡌⢆⠕⡔⢅⢣⢑⢅⢣⢑⠕⡌⢆⢣⠱⡡⢣⠱⡘⡌⢆⢣⢑⢕⠸⡘⡌⢆⢎⠪⡢⢱⠨⡊⢎⢊⠎⡜⢌⠪⡊⡪⡘⡌⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣧⣘⠱⣻⣯⢻⣿⣹⣾⣿⢸⣷⣻⡿⣿⣮⣭⣽⣮⢶⣷⣿⣿⡏⣳⣿⢾⠋⣠⣮⢸⡇⡣⡱⡨⡊⢆⢣⢑⢅⢣⠱⡘⡌⢆⢕⠱⡨⢢⢃⢎⢢⢱⠨\
⡪⡘⡌⡪⡸⡐⡅⡣⡡⢣⠱⡘⡌⢆⢇⢪⠢⢣⠱⡘⡌⢆⠣⡪⢸⢐⢅⢣⠪⡘⡌⢆⢣⠱⡡⢣⠱⡘⡌⢎⢪⢨⠢⠅⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣻⣿⢱⣨⡛⢦⣛⡇⠻⣿⢸⣿⢼⣯⡻⣿⢽⣿⣿⢽⡯⣿⣟⣰⣿⢻⢡⡌⢺⣿⣷⢇⠕⡌⢆⢎⠪⣂⢣⠱⡘⡌⡪⡨⡢⠣⡑⡅⢇⠪⡢⢱⠨⡊\
⡆⢕⢜⠰⡑⡌⡪⢢⠱⡡⢣⠱⡘⡌⢆⢕⢑⢅⢣⠱⡘⢜⢌⠪⡂⢇⠪⡂⡇⢕⠜⡌⢆⢣⠱⡡⢣⠱⡘⡌⢆⢣⠱⡁⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣺⣿⣿⣿⣿⣮⣟⠑⠀⣿⢼⣿⣻⡗⢿⢻⣽⡿⣷⡽⣹⣿⣿⣻⠇⠁⣺⣾⣿⣿⡿⡑⡕⡸⢨⢂⠇⡆⡣⡑⢕⠸⡨⢢⠪⡊⡪⡘⡌⢎⠜⢔⠱⡑\
⢜⠔⡅⡣⡱⡘⡌⢆⢣⠪⡢⢣⠱⡘⡌⢆⢣⢑⢅⢣⠱⡑⢜⠌⡎⡪⠪⡘⡌⢆⢣⢊⢎⠢⡣⡊⢆⢣⠱⡸⢨⠢⡣⡡⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
⣿⣺⣿⣿⣿⣿⣿⣿⣷⠄⣚⠺⣺⡊⣿⠸⢸⡿⡗⣿⠿⢑⢸⡿⠠⢰⣼⣾⣿⣿⣿⣪⣇⠪⡘⡌⢆⢣⠱⡨⡊⡪⠪⡘⡔⡑⡅⡣⡱⡘⡌⢎⠪⡊⡪\
⠢⡣⡊⡆⢕⢌⢪⢘⢔⠱⡘⡔⡱⡑⢜⢌⢆⠣⡊⡆⡣⡱⢡⢃⠎⡜⡘⡌⡪⡘⡔⡱⢨⢊⢆⢕⢑⢅⢇⠪⡪⡘⡔⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿'''
    print(f"{"\033[1;3m"}{"\033[93m"}{ascii_art}{"\033[0m"}")
    print(f"\n{"\033[1;3m"}{"\033[93m"}{msg}{"\033[0m"}\n")


try:
    from .utils import (
        VocabularyCache,
        TerminalColors,
        Trie,
        TestConfig,
        Paths
    )
    from .generation import GenerateFunc, ProcessGenerate, get_masks
    from .parse import (
        GenerationError,
        OutputError,
        Parser,
        Error,
    )
except KeyboardInterrupt:
    print(
        f"{"\033[1;31m"}\n"
        f"Program interrupted"
        f"{"\033[0m"}"
    )
    print_M()
    import sys
    sys.exit(0)


def init_llm(llm_model: str) -> Any:
    """Initialize and return the language model.

    Args:
        llm_model (str): Identifier or path of the language model.

    Raises:
        GenerationError: If the SDK cannot be imported or the model
            cannot be initialized.

    Returns:
        Any: Initialized language model instance.
    """
    try:
        print(TerminalColors.BASIC)
        llm_sdk = import_module("llm_sdk")
        small_llm_model = getattr(llm_sdk, "Small_LLM_Model")

        model = small_llm_model(llm_model)
        print(TerminalColors.RESET)

        return model

    except KeyboardInterrupt:
        raise KeyboardInterrupt

    except Exception as error:
        raise GenerationError(
            f"Could not initialize the language model: {error}"
        ) from error


def load_configuration(
    args: dict[str, Any],
) -> tuple[Path, Path, Path]:
    """Load the input configuration and validate the output path.

    Args:
        args (dict[str, Any]): Parsed command-line arguments.

    Returns:
        tuple[Path, Path, Path]: Function definitions path,
            input prompts path, and validated output path.
    """
    function_path = Path(
        args.get(
            "functions_definition",
            Paths.FUNCTIONS_DEFINITION
        )
    )
    input_path = Path(
        args.get(
            "input",
            Paths.DEFAULT_INPUT
        )
    )

    output_path = Path(args.get("output", ""))
    output_path = Parser.check_output_path(output_path)

    return function_path, input_path, output_path


def load_bonus(args: dict[str, Any]) -> tuple[str, str, bool]:
    """Load optional bonus configuration.

    Args:
        args (dict[str, Any]): Parsed command-line arguments.

    Returns:
        tuple[str, str, bool]: Model identifier, visualisation mode,
            and cache information setting.
    """
    model = DEFAULT_MODEL
    visualisation = DEFAULT_VISUALISATION
    info_cache = False

    if args.get("bonus"):
        bonus = Parser.parse_bonus().model_dump()

        if bonus.get("confirmation", False):
            model = bonus.get("model", DEFAULT_MODEL)
            visualisation = bonus.get(
                "visualisation",
                DEFAULT_VISUALISATION,
            )
            info_cache = bonus.get("caching", False)

    return model, visualisation, info_cache


def load_test_suite(
    args: dict[str, Any],
    function_path: Path,
    input_path: Path,
    output_path: Path,
) -> tuple[Path, Path, Path]:
    """Load an optional test suite.

    Custom suites can provide their own function definitions,
    prompts, and output destination. Existing suites only
    replace the prompt path.

    Args:
        args (dict[str, Any]): Parsed command-line arguments.
        function_path (Path): Current function definitions path.
        input_path (Path): Current prompts path.
        output_path (Path): Current output path.

    Returns:
        tuple[Path, Path, Path]: Selected function definitions,
            prompts, and output paths.
    """
    if not args.get("test"):
        return function_path, input_path, output_path

    test = Parser.parse_test_suit().model_dump()

    if not test.get("confirmation", False):
        return function_path, input_path, output_path

    type_of_test = test.get("type_test", "")

    custom_suite = TestConfig.CUSTOM_TEST_SUITES.get(type_of_test)

    if custom_suite is not None:
        return (
            custom_suite["functions"],
            custom_suite["prompts"],
            custom_suite["output"],
        )

    input_path = TestConfig.LIST_TEST.get(
        type_of_test,
        input_path,
    )

    return function_path, input_path, output_path


def build_function_trie(
    model: Any,
    register_func: Any,
) -> Trie:
    """Encode function names and build the function selection Trie.

    Args:
        model (Any): Initialized language model.
        register_func (Any): Parsed function registry.

    Returns:
        Trie: Trie containing the encoded function names.
    """
    function_names = register_func.get_function_name()

    encoded_names = GenerateFunc.encode_function_name(
        model,
        function_names,
    )

    return Trie.build_function_trie(encoded_names)


def generate_results(
    process_generate: ProcessGenerate,
    register_func: Any,
    trie: Trie,
    vocabulary: VocabularyCache,
    prompts: list[Any],
    visualisation: str,
) -> tuple[list[Any], float]:
    """Generate responses and measure generation time.

    The timer covers only the generation loop. Model initialization,
    parsing, Trie construction, and output writing are excluded.

    Args:
        process_generate (ProcessGenerate): Generation processor.
        register_func (Any): Parsed function registry.
        trie (Trie): Function selection Trie.
        vocabulary (VocabularyCache): Model vocabulary cache.
        prompts (list[Any]): Prompts to process.
        visualisation (str): Selected visualisation mode.

    Raises:
        GenerationError: If a prompt generation fails.
        Error: If a known application error occurs.

    Returns:
        tuple[list[Any], float]: Generated results and elapsed time.
    """
    results = []

    start_time = perf_counter()

    for index, prompt in enumerate(prompts, start=1):
        process_generate.title(
            content=f"Prompt {index}/{len(prompts)}",
            color=TerminalColors.BASIC,
        )

        try:
            result = process_generate.generation(
                register_func,
                trie,
                vocabulary,
                prompt,
                visualisation,
            )

            results.append(result)
            print()

        except Error:
            raise

        except Exception as error:
            raise GenerationError(
                f"Test {index} failed: {error}"
            ) from error

    elapsed_time = perf_counter() - start_time

    return results, elapsed_time


def save_results(results: list[Any], output_path: Path) -> None:
    """Save generated results to a JSON file.

    Args:
        results (list[Any]): Generated results.
        output_path (Path): Destination JSON file.

    Raises:
        OutputError: If the output directory or file cannot be written.
    """
    try:
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        with output_path.open("w", encoding="utf-8") as file:
            json.dump(
                results,
                file,
                indent=4,
                ensure_ascii=False,
            )

    except (OSError, TypeError, ValueError) as error:
        raise OutputError(
            f"Could not write output file {output_path}: {error}"
        ) from error


def display_generation_time(
    process_generate: ProcessGenerate,
    elapsed_time: float,
    prompt_count: int,
    visualisation: str,
) -> None:
    """Display the generation time and visualisation mode.

    Args:
        process_generate (ProcessGenerate): Generation processor.
        elapsed_time (float): Time spent generating responses.
        prompt_count (int): Number of processed prompts.
        visualisation (str): Selected visualisation mode.
    """
    animation = (
        "with animation"
        if visualisation == "animated output"
        else "without animation"
    )

    formatted_time = process_generate.format_duration(elapsed_time)

    print()
    print(
        f"{TerminalColors.BASIC}Total generation time: "
        f"{formatted_time} ({prompt_count} prompts) "
        f"{animation}\n{TerminalColors.RESET}"
    )


def display_cache_info() -> None:
    """Display the generation mask cache statistics."""
    info = get_masks.cache_info()

    total_cache = info.misses + info.hits

    success = (
        (info.hits / total_cache) * 100
        if total_cache != 0
        else 0
    )

    print(
        f"{TerminalColors.BASIC}Cache: "
        f"{info.currsize}/{info.maxsize} elements"
        f" | Success: {success:0.2f}% "
        f"(hits: {info.hits}, misses: {info.misses})"
        f"{TerminalColors.RESET}"
    )
    print()


def main() -> None:
    """Run the complete function-calling workflow.

    Load the application configuration, initialize the language model,
    parse function definitions and prompts, and generate responses.

    The generation timer measures only the response generation loop.
    """
    args = Parser.parse_arg()

    function_path, input_path, output_path = load_configuration(args)

    llm, visualisation, info_cache = load_bonus(args)

    function_path, input_path, output_path = load_test_suite(
        args,
        function_path,
        input_path,
        output_path
    )

    parser = Parser(function_path, input_path)

    model = init_llm(llm)
    vocabulary = VocabularyCache(model)

    register_func = parser.parse_function()
    register_prompt = parser.parse_prompts()
    prompts = register_prompt.get_prompts()

    trie = build_function_trie(model, register_func)

    process_generate = ProcessGenerate(model)

    process_generate.title(
        "INFORMATION",
        TerminalColors.BASIC,
    )

    process_generate.information(
        llm,
        function_path,
        input_path,
        output_path,
    )

    results, elapsed_time = generate_results(
        process_generate,
        register_func,
        trie,
        vocabulary,
        prompts,
        visualisation,
    )

    save_results(results, output_path)

    display_generation_time(
        process_generate,
        elapsed_time,
        len(prompts),
        visualisation,
    )

    if info_cache:
        display_cache_info()


if __name__ == "__main__":
    try:
        banner = '''
 ░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓██████████████▓▒░░▒▓████████▓▒░  ░▒▓██████████████▓▒░\
 ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░░▒▓████████▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░         ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░         ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░
░▒▓█▓▒░      ░▒▓████████▓▒░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓██████▓▒░    ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓████████▓▒░░▒▓██████▓▒░░▒▓███████▓▒░░▒▓██████▓▒░
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░         ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░
░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░         \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░         ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░
 ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░▒▓████████▓▒░  \
░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓████████▓▒░  ░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒\
░▒▓█▓▒░░▒▓█▓▒░  ░▒▓█▓▒░   ░▒▓███████▓▒░░▒▓████████▓▒░
'''
        print(f"{TerminalColors.ASCII}{banner}{TerminalColors.RESET}")
        main()

    except KeyboardInterrupt:
        print(
            f"{TerminalColors.ERROR}\n"
            f"Program interrupted"
            f"{TerminalColors.RESET}"
        )
        print_M()

    except Error as error:
        error.show()

    except Exception as error:
        Error(
            f"{error.__class__.__name__}: {error}"
        ).show()
