#!/usr/bin/env python3

import argparse
import doctest
import sys

import adventure

def main(argv):
    parser = argparse.ArgumentParser(description='Annotate a walkthrough')
    parser.add_argument(
        'walkthrough_path',
        help='path to a "walkthrough.txt" file',
    )
    args = parser.parse_args(argv)

    with open(args.walkthrough_path) as f:
        docstring = f.read()

    parser = doctest.DocTestParser()
    examples = parser.get_examples(docstring)
    runner = doctest.DocTestRunner(verbose=True)

    test = doctest.DocTest(
        examples=[],
        globs={},
        name="step_test",
        filename="<string>",
        lineno=0,
        docstring=None,
    )

    examples = iter(examples)

    # Run the first few examples, waiting for the game to start.

    def step():
        # Swap in one example at a time, while keeping doctest
        # interpreter state intact with `clear_globs=False`.
        test.examples = [example]
        result = runner.run(test, clear_globs=False)

    while getattr(adventure, '_game', None) is None:
        example = next(examples)
        step()

    # Now that a game object exists, prepare some instrumentation.

    # rg = game.random_generator
    # original_random = rg.random
    # original_choice = rg.choice
    outputs = []

    def random():
        r = original_random()
        outputs.append(f'-> {r!r}')
        return r

    def choice(seq):
        outputs.append(f'-> choice of {len(seq)}')
        return original_choice(seq)

    # Run the rest of the game.

    for example in examples:
        # Double-check that the game is instrumented; this gets undone
        # every time the game is reloaded from a save file.
        game = adventure._game
        rg = game.random_generator
        if rg.random is not random:
            original_random = rg.random
            original_choice = rg.choice
            rg.random = random
            rg.choice = choice

        # Report on internal state.
        print()
        if outputs:
            print('\n'.join(outputs))
            del outputs[:]
        state = game.random_generator.getstate()
        print('Seed:', state[0], sum(state[1]), state[2])
        print()

        # Run the example.
        step()

if __name__ == '__main__':
    main(sys.argv[1:])
