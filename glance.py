#!/usr/bin/env python
#
# Tiny script that lets me take a look at the game's internal data while
# doing debugging.

from adventure import load_advent_dat
from adventure.game import Game

game = Game()
load_advent_dat(game)
game.start()

#room = game.rooms[65]
#room = game.rooms[66]
room = game.rooms[80]

print(f'Travel table for {room}:\n')
for move in room.travel_table:
    print(move)
