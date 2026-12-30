# SPDX-License-Identifier: BSD-3-Clause
"""Independent invariants for the four measurement examples."""
import math
import unittest

from examples import ch17_oversampling as os4
from examples import ch20_compression as dynamics
from examples import ch24_peaks as peaks
from examples import ch27_conditioning as cell


class OversamplingTests(unittest.TestCase):
    def test_filter_is_symmetric_with_unit_dc(self):
        taps = os4.lowpass()
        self.assertEqual(taps, taps[::-1])
        self.assertAlmostEqual(math.fsum(taps), 1.0)
        self.assertEqual(len(os4.decimate([1.0] * 192)), 48)
        for value in os4.decimate([1.0] * 192):
            self.assertAlmostEqual(value, 1.0)

    def test_cubic_and_decimation(self):
        results = os4.experiment()
        # cos³(x) = (3 cos(x) + cos(3x)) / 4.
        self.assertAlmostEqual(results["Base rate"], 0.25)
        self.assertAlmostEqual(results["4x, unfiltered"], 0.25)
        self.assertLess(abs(results["4x, filtered"]), 1e-6)

    def test_inband_image_cross_term(self):
        for image in (-0.1, 0.0, 0.1):
            actual = os4.experiment(image)["4x, residual input image, filtered"]
            # Allow the passband ripple and remaining stopband leakage.
            self.assertAlmostEqual(actual, 0.75 * image, delta=1e-5)


class CompressionTests(unittest.TestCase):
    def test_knee_and_static_ratio(self):
        self.assertEqual(dynamics.reduction_db(0.0), 0.0)
        self.assertEqual(dynamics.reduction_db(0.5), 0.0)
        self.assertAlmostEqual(dynamics.reduction_db(1.0), 15 * math.log10(2))

    def test_gain_and_detector_states_are_distinct(self):
        hit, _ = dynamics.experiment()["Hit"]
        level, gain = dynamics.experiment()["After 100 ms"]
        self.assertEqual(level, 0.0)
        self.assertAlmostEqual(gain, hit / math.e)
        probe_level, probe_gain = dynamics.experiment()["Probe"]
        self.assertEqual(probe_level, 0.0)
        self.assertAlmostEqual(probe_gain, hit * math.exp(-1.01))

    def test_polarity_does_not_change_detector(self):
        x = [1.0, 0.1, 0.2, 0.8]
        self.assertEqual(list(dynamics.reductions(x)),
                         list(dynamics.reductions([-s for s in x])))


class PeakTests(unittest.TestCase):
    def test_quarter_rate_crest_gap_is_gain_invariant(self):
        for sample_db, ideal_db in peaks.experiment().values():
            self.assertAlmostEqual(ideal_db - sample_db, 10 * math.log10(2))

    def test_gain_target_is_specific_to_the_measurement(self):
        results = peaks.experiment(-1.0)
        sample_db, ideal_db = results["Set sample peak"]
        self.assertAlmostEqual(sample_db, -1.0)
        self.assertGreater(ideal_db, 2.0)
        self.assertAlmostEqual(results["Set reconstructed peak"][1], -1.0)


class ConditioningTests(unittest.TestCase):
    def test_known_gate_weights(self):
        self.assertAlmostEqual(cell.gate(0.0), 4800 / 4801)
        self.assertAlmostEqual(cell.gate(1.0), 9600 / 9601)

    def test_release_at_every_shared_time(self):
        for c in (0.0, 0.5, 1.0):
            reference = cell.release(48_000, c, False)
            raw = cell.release(96_000, c, False)
            fixed = cell.release(96_000, c, True)
            self.assertEqual(len(fixed), 2 * len(reference) - 1)
            self.assertLess(raw[-1], reference[-1])
            self.assertAlmostEqual(raw[4800], reference[-1])
            error = max(abs(x - y) for x, y in zip(reference, fixed[::2]))
            self.assertLess(error, 1e-11)

    def test_piecewise_constant_control_and_input(self):
        base = faster = 0.0
        for control, sample in [(0, 1.0), (1, -0.4), (0.25, 0.0)]:
            keep = cell.gate(control)
            base, y = cell.step(base, sample, keep)
            for _ in range(2):
                faster, z = cell.step(faster, sample, math.sqrt(keep))
            self.assertAlmostEqual(base, faster, places=14)
            self.assertAlmostEqual(y, z, places=14)


if __name__ == "__main__":
    unittest.main()
