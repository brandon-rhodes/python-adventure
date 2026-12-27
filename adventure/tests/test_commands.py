"""Test suite.

Copyright 2010-2015 Brandon Rhodes.  Licensed as free software under the
Apache License, Version 2.0 as detailed in the accompanying README.txt.

"""
from unittest import TestCase
from adventure import load_advent_dat
from adventure.game import Game

class CommandTest(TestCase):

    def setUp(self):
        game = Game()
        load_advent_dat(game)
        self.words = set(w.synonyms[0].text for w in game.vocabulary.values())
        self.words.remove('suspend')

    def test_intransitive_commands_should_not_throw_exceptions(self):
        for word in self.words:
            game = Game()
            load_advent_dat(game)
            game.start()
            game.do_command(['no'])  # WOULD YOU LIKE INSTRUCTIONS?
            game.do_command([word])

    def test_transitive_commands_should_not_throw_exceptions(self):
        for word in self.words:
            game = Game()
            load_advent_dat(game)
            game.start()
            game.do_command(['no'])  # WOULD YOU LIKE INSTRUCTIONS?
            game.do_command(['enter'])  # so we are next to lamp
            game.do_command([word, 'lamp'])

class CarryLimitTest(TestCase):

    def start_game(self, names):
        game = Game()
        load_advent_dat(game)
        game.start()
        game.do_command(['no'])  # WOULD YOU LIKE INSTRUCTIONS?
        for name in names:
            getattr(game, name).carry()
        game.lamp.drop(game.loc)
        return game

    def test_liquid_in_bottle_does_not_count_toward_limit(self):
        for liquid in 'water', 'oil':
            game = self.start_game(
                ['keys', 'food', 'cage', 'rod', 'axe', 'bottle', liquid])
            game.do_command(['get', 'lamp'])
            self.assertTrue(game.lamp.is_toting)

    def test_seven_objects_are_the_limit(self):
        for names in (
            ['keys', 'food', 'cage', 'rod', 'axe', 'pillow', 'magazine'],
            ['keys', 'food', 'cage', 'bird', 'rod', 'axe', 'bottle', 'water'],
        ):
            game = self.start_game(names)
            game.do_command(['get', 'lamp'])
            self.assertFalse(game.lamp.is_toting)
