# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 16. First-order antiderivative antialiasing on a smooth saturator.

The output is the average transfer along a linear ramp between two
normalized input samples. Near zero this behaves like a two-point mean.
The calculation illustrates the local average, without measuring alias
rejection or compensating for its frequency response.
"""

from math import hypot


def shape(x):
    """Smooth transfer with slope one at the origin."""
    return x / hypot(1.0, x)


def adaa_pair(previous, current):
    """Evaluate a divided difference, including its equal-input limit."""
    # F(x) = sqrt(1 + x*x) has derivative shape(x). Multiply
    # (F(b)-F(a))/(b-a) by (F(b)+F(a))/(F(b)+F(a)) and cancel b-a.
    # The remaining expression avoids subtracting nearly equal roots.
    return (previous + current) / (hypot(1.0, previous) + hypot(1.0, current))


def main():
    print("     Previous        Current   Static output   Ramp average")
    for a, b in [(0, 1), (1, 1), (1, 1 + 1e-10), (-1, 1), (0, 0.001)]:
        print(f"{a:13.10f}   {b:12.10f}   {shape(b):13.10f}   {adaa_pair(a, b):12.10f}")


if __name__ == "__main__":
    main()
