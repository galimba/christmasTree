#!/usr/bin/env python3

# christmasTree - an ASCII Christmas tree with blinking lights for your terminal
# Copyright (C) 2024 galimba
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version. See the LICENSE file for details.

# Inspired by Engineer Man - Check out his youtube videos

import threading
import random
import os
import time

mutex = threading.Lock()

tree = list(open('tree2.txt').read().rstrip())

def colored_dot(color):
    if color == 'red':
        return f'\033[91m●\033[0m'
    if color == 'green':
        return f'\033[92m●\033[0m'
    if color == 'yellow':
        return f'\033[93m★\033[0m'
    if color == 'blue':
        return f'\033[94m●\033[0m'



def lights(color, indexes):
    off = True
    while True:
        for idx in indexes:
            tree[idx] = colored_dot(color) if off else '●'

        

        mutex.acquire()
        os.system('cls' if os.name == 'nt' else 'clear')
        print(''.join(tree))
        mutex.release()

        off = not off

        if color=='yellow':
            time.sleep(random.uniform(2, 5))
        else:
            time.sleep(random.uniform(.5, 2.5))

yellow = []
red = []
green = []
blue = []

for i, c in enumerate(tree):
    if c == 'Y':
        yellow.append(i)
        tree[i] = '★'
    if c == 'R':
        red.append(i)
        tree[i] = '●'
    if c == 'G':
        green.append(i)
        tree[i] = '●'
    if c == 'B':
        blue.append(i)
        tree[i] = '●'

ty = threading.Thread(target=lights, args=('yellow', yellow))
tr = threading.Thread(target=lights, args=('red', red))
tg = threading.Thread(target=lights, args=('green', green))
tb = threading.Thread(target=lights, args=('blue', blue))

for t in [ty, tr, tg, tb]:
    t.start()
for t in [ty, tr, tg, tb]:
    t.join()
