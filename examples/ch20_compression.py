# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 20. Where does a compressor store its release state?

Compare smoothing the linear peak level with smoothing the gain reduction in dB.
Both have instantaneous attack and a 100 ms release constant. Inputs are control
samples one millisecond apart. Positive dB values mean attenuation.
"""
from math import exp, log10

RATE = 1_000
RELEASE = 0.100


def reduction_db(level, threshold=0.5, ratio=4.0):
    """Static hard-knee curve for a nonnegative linear amplitude."""
    if level <= threshold:
        return 0.0
    return (1 - 1 / ratio) * 20 * log10(level / threshold)


def reductions(samples):
    """Yield (level first, gain first) attenuation pairs, starting at rest."""
    decay = exp(-1 / (RATE * RELEASE))
    level = gain_db = 0.0
    for sample in samples:
        magnitude = abs(sample)
        target = reduction_db(magnitude)
        # An upward step takes effect immediately. A downward step decays.
        level = magnitude + decay * max(0.0, level - magnitude)
        gain_db = target + decay * max(0.0, gain_db - target)
        yield reduction_db(level), gain_db


def experiment():
    """A full-scale hit, 100 ms at 0.1, then a subthreshold 0.4 probe."""
    trace = list(reductions([1.0] + [0.1] * 100 + [0.4]))
    return {"Hit": trace[0], "After 100 ms": trace[-2], "Probe": trace[-1]}


def main():
    print("Gain reduction (dB)    Smooth level   Smooth gain")
    for name, (level_db, gain_db) in experiment().items():
        print(f"{name:22} {level_db:12.4f} {gain_db:13.4f}")


if __name__ == "__main__":
    main()
