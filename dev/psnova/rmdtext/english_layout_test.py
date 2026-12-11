"""Regression tests for the PS Nova English layout planner."""

import unittest

from english_layout import _boundary_reward, reflow


class ReflowTests(unittest.TestCase):
    def test_sentence_boundary_can_make_the_second_line_wider(self):
        text = (
            "Wait, Sail... Could you be 'Sail the Unfallen'? They say you\n"
            'never went down once in academy drills.'
        )
        items = [('nl',) if char == '\n' else ('ch', char) for char in text]
        output = reflow(
            items,
            lambda line: 5 * sum(item[0] == 'ch' for item in line),
            'dialogue',
        )
        lines = [[]]
        for item in output:
            if item[0] == 'nl':
                lines.append([])
            else:
                lines[-1].append(item)
        line_text = [''.join(item[1] for item in line if item[0] == 'ch') for line in lines]
        widths = [5 * sum(item[0] == 'ch' for item in line) for line in lines]

        self.assertEqual(line_text, [
            "Wait, Sail... Could you be 'Sail the Unfallen'?",
            'They say you never went down once in academy drills.',
        ])
        self.assertTrue(all(width <= 483 for width in widths))
        self.assertGreater(widths[1], widths[0])

    def test_boundary_reward_recognizes_closing_quotes(self):
        self.assertEqual(_boundary_reward([('ch', '!'), ('ch', '”')]), 180)
        self.assertEqual(_boundary_reward([('ch', '?'), ('ch', "'")]), 180)
        self.assertEqual(_boundary_reward([('ch', ','), ('ch', '”')]), 72)
        self.assertEqual(_boundary_reward([('ch', '?'), ('ctl',)]), 180)


if __name__ == '__main__':
    unittest.main()
