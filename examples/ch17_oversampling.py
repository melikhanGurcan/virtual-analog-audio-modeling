# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 17. Can an output filter repair a poor interpolator?

One periodic millisecond, no transients. The 4× input is sampled analytically.
A second trial adds a controlled image at 48 − 17 = 31 kHz before cubing.
Centered circular filtering omits the delay and boundaries of a causal system.
"""
from math import cos, fsum, pi, sin, tau

RATE = 48_000
FACTOR = 4
TONE = 17_000
FOLD = 3 * TONE - RATE  # 51 kHz sampled at 48 kHz appears at 3 kHz.


def lowpass(radius=48):
    """Unity-DC Hann-windowed sinc at the output Nyquist frequency."""
    cutoff = 0.5 / FACTOR  # cycles per high-rate sample
    taps = []
    for k in range(-radius, radius + 1):
        sinc = sin(tau * cutoff * k) / (pi * k) if k else 2 * cutoff
        taps.append(sinc * (0.5 + 0.5 * cos(pi * k / radius)))
    dc = fsum(taps)
    return [tap / dc for tap in taps]


def decimate(block):
    """Convolve the periodic block at just the retained sample positions."""
    taps = lowpass()
    center = len(taps) // 2
    return [
        fsum(h * block[(n + center - k) % len(block)] for k, h in enumerate(taps))
        for n in range(0, len(block), FACTOR)
    ]


def cosine_amplitude(samples, hz):
    """Signed cosine projection for coherent, zero-phase test components."""
    return 2 * fsum(x * cos(tau * hz * n / RATE)
                    for n, x in enumerate(samples)) / len(samples)


def experiment(image=0.1):
    """Return the 3 kHz coefficients in four processing paths."""
    high_rate = FACTOR * RATE
    times = [n / high_rate for n in range(high_rate // 1000)]
    clean = [cos(tau * TONE * t) for t in times]
    dirty = [x + image * cos(tau * (RATE - TONE) * t)
             for x, t in zip(clean, times)]
    cubed = [x ** 3 for x in clean]
    paths = {
        "Base rate": [x ** 3 for x in clean[::FACTOR]],
        "4x, unfiltered": cubed[::FACTOR],
        "4x, filtered": decimate(cubed),
        "4x, residual input image, filtered": decimate([x ** 3 for x in dirty]),
    }
    # The cross term 3 * image * cos²(17k) * cos(31k) contributes
    # 3 * image / 4 at 2 * 17 − 31 = 3 kHz, already inside the passband.
    return {name: cosine_amplitude(x, FOLD) for name, x in paths.items()}


def main():
    print("Cubic distortion: signed amplitude at 3 kHz")
    for name, value in experiment().items():
        print(f"{name:38} {value:+.8f}")


if __name__ == "__main__":
    main()
