# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 24. Does a sample ceiling also bound the reconstructed peak?

Assume an indefinitely repeated cosine below Nyquist and ideal bandlimited
reconstruction. This calculation applies to that one signal. It is neither a
general true-peak meter nor a prediction of any converter's response.
"""
from math import cos, log10, pi, tau


def dbfs(peak):
    """Amplitude in dB relative to 1.0, for positive peak magnitudes."""
    return 20 * log10(peak)


def experiment(ceiling_db=-1.0):
    """Return (sample peak, analytical peak) in dBFS for each gain choice."""
    # At Fs/4 and phase pi/4 the samples miss the crest by half a sample.
    amplitude = 0.8
    period = [amplitude * cos(tau * n / 4 + pi / 4) for n in range(4)]
    sample_peak = max(map(abs, period))
    target = 10 ** (ceiling_db / 20)
    gains = {
        "Original": 1.0,
        "Set sample peak": target / sample_peak,
        "Set reconstructed peak": target / amplitude,
    }
    return {name: (dbfs(g * sample_peak), dbfs(g * amplitude))
            for name, g in gains.items()}


def main():
    print("Gain choice             Sample dBFS    Reconstructed dBFS")
    for name, (sample_db, ideal_db) in experiment().items():
        print(f"{name:23} {sample_db:11.4f} {ideal_db:21.4f}")


if __name__ == "__main__":
    main()
