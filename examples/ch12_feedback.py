# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 12. Compare two feedback paths around one linear low-pass stage.

Use a trapezoidal integrator at rest. At a quarter-rate stage cutoff and
unity negative feedback, a unit step starts at 1/3 with a solved loop and
1/2 with one sample of delay. Those first samples describe the transient.
Both examples settle to 1/2.
"""

from math import pi, tan


def one_pole(samples, cutoff, sample_rate, feedback, *, delayed=False):
    """Filter a sequence. Frequencies are in Hz. Cutoff is for the open stage."""
    if not 0 < cutoff < sample_rate / 2:
        raise ValueError("cutoff must lie strictly between DC and Nyquist")
    if not 0 <= feedback <= 1:
        raise ValueError("use a feedback gain from 0 to 1 for this experiment")

    g = tan(pi * cutoff / sample_rate)
    state = previous = 0.0
    result = []
    for x in samples:
        # Stage equation: (1 + g)y = g(x - feedback * return_signal) + state.
        if delayed:
            y = (g * (x - feedback * previous) + state) / (1 + g)
        else:
            # With return_signal = y, collect all terms in y on the left.
            y = (g * x + state) / (1 + g * (1 + feedback))
        state = 2 * y - state
        previous = y
        result.append(y)
    return result


def main():
    step = [1.0] * 96
    solved = one_pole(step, 12000, 48000, 1)
    delayed = one_pole(step, 12000, 48000, 1, delayed=True)
    print("Sample     Solved    Delayed")
    for n in (0, 1, 2, 3, 4, 5, 95):
        print(f"{n:6}   {solved[n]:8.5f}   {delayed[n]:8.5f}")


if __name__ == "__main__":
    main()
