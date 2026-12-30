# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 3. A harmonic can share a frequency bin with the input.

Assume uniform sampling at 48 kHz. The 47th harmonic folds to 1,000 Hz
for a 1,000 Hz input and to 1,141 Hz for a 997 Hz input. Frequency alone
cannot tell us whether overlapping components reinforce or cancel.
"""

from math import remainder


def fold_hz(frequency, sample_rate):
    """Return the unsigned frequency of a sampled real sinusoid, in Hz."""
    if sample_rate <= 0:
        raise ValueError("sample rate must be positive")
    # Subtract the nearest integer multiple of the sampling frequency.
    return abs(remainder(frequency, sample_rate))


def main():
    print("Input (Hz)   Harmonic 47 (Hz)   Folded (Hz)   Gap to input (Hz)")
    for tone in (1000, 997):
        harmonic = 47 * tone
        folded = fold_hz(harmonic, 48000)
        print(f"{tone:10}   {harmonic:16}   {folded:11.0f}   {abs(folded-tone):17.0f}")


if __name__ == "__main__":
    main()
