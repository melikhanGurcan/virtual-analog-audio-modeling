# SPDX-License-Identifier: BSD-3-Clause
"""Small checks against analytic results for Chapters 3, 12, 14 and 16."""

import math
import unittest

from examples.ch03_alias import fold_hz
from examples.ch12_feedback import one_pole
from examples.ch14_waves import scatter
from examples.ch16_adaa import adaa_pair, shape


class Sampling(unittest.TestCase):
    def test_collision_and_separation(self):
        self.assertEqual(fold_hz(47 * 1000, 48000), 1000)
        self.assertEqual(fold_hz(47 * 997, 48000), 1141)

    def test_multiple_zones(self):
        for f, expected in [(0, 0), (-20, 20), (72000, 24000), (96000, 0)]:
            self.assertEqual(fold_hz(f, 48000), expected)
        with self.assertRaises(ValueError):
            fold_hz(47, 0)


class Feedback(unittest.TestCase):
    def test_solved_and_delayed_step(self):
        for delay, first in [(False, 1 / 3), (True, 0.5)]:
            y = one_pole([1.0] * 96, 12000, 48000, 1, delayed=delay)
            self.assertAlmostEqual(y[0], first)
            self.assertAlmostEqual(y[-1], 0.5, places=12)

    def test_no_return_signal(self):
        impulse = [1.0, 0.0, 0.0, 0.0]
        for delay in (False, True):
            y = one_pole(impulse, 12000, 48000, 0, delayed=delay)
            # At g=1 the open stage is a two-tap moving average.
            for actual, expected in zip(y, [0.5, 0.5, 0.0, 0.0], strict=True):
                self.assertAlmostEqual(actual, expected)

    def test_cutoff_at_nyquist(self):
        with self.assertRaises(ValueError):
            one_pole([0], 24000, 48000, 0.5)


class ResistivePort(unittest.TestCase):
    def test_match_and_short(self):
        self.assertEqual(scatter(2, 600, 600), (0, 1, 1 / 600))
        self.assertEqual(scatter(2, 0, 600), (-2, 0, 2 / 600))

    def test_passivity_and_power_balance(self):
        for a in (-1.2, 0.0, 1.2):
            for load in (0, 300, 600, 1200):
                b, v, i = scatter(a, load, 600)
                self.assertAlmostEqual(v, load * i)
                self.assertGreaterEqual(v * i, 0)
                self.assertAlmostEqual(v * i, (a * a - b * b) / (4 * 600))

    def test_nonphysical_inputs(self):
        for load, port in [(-1, 600), (600, 0)]:
            with self.assertRaises(ValueError):
                scatter(1, load, port)


class Antiderivative(unittest.TestCase):
    def test_equal_and_adjacent_floats(self):
        for x in (-1.0, 0.0, 0.25, 1.0):
            self.assertAlmostEqual(adaa_pair(x, x), shape(x), places=15)
            nearby = math.nextafter(x, math.inf)
            self.assertAlmostEqual(adaa_pair(x, nearby), shape(x), places=15)

    def test_ramp_direction_and_symmetry(self):
        self.assertEqual(adaa_pair(-1, 1), 0)
        for a, b in [(0, 1), (1, 0)]:
            self.assertAlmostEqual(adaa_pair(a, b), math.sqrt(2) - 1)

    def test_small_signal_average(self):
        self.assertAlmostEqual(adaa_pair(0, 1e-6) / 1e-6, 0.5, places=12)


if __name__ == "__main__":
    unittest.main()
