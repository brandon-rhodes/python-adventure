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

    for i, example in enumerate(examples):
        # Report on internal state.
        print()
        game = getattr(adventure, '_game', None)
        if game is None:
            print('No _game defined yet')
        else:
            state = game.random_generator.getstate()
            print('Seed:', state[0], sum(state[1]), state[2])
        print()

        # Swap in one example at a time.
        test.examples = [example]

        # Keep state intact with `clear_globs=False`.
        result = runner.run(test, clear_globs=False)

if __name__ == '__main__':
    main(sys.argv[1:])
