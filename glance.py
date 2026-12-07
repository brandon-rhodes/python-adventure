#!/usr/bin/env python
#
# Tiny script that lets me take a look at the game's internal data while
# doing debugging.

from adventure import load_advent_dat
from adventure.game import Game

game = Game()
load_advent_dat(game)
game.start()

room = game.rooms[5]
for move in room.travel_table:
    print(move)
