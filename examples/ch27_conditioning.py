# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 27. A single gated neural unit changes speed at a new sample rate.

The known weights below are hand chosen. The gate depends on a control, the
candidate on the input. Retiming is exact for this cell under piecewise-constant
input and control aligned at common sample boundaries. General recurrent
networks can have state-dependent gates and need separate validation.
"""
from math import exp, log, tanh

REFERENCE_RATE = 48_000


def gate(control):
    """Sigmoid of bias log(4800) plus weight log(2) times control in [0, 1]."""
    return 1 / (1 + exp(-(log(4800) + control * log(2))))


def step(state, sample, keep):
    """One recurrent update and a bounded scalar readout."""
    candidate = tanh(1.5 * sample)
    state = keep * state + (1 - keep) * candidate
    return state, tanh(1.2 * state)


def release(rate, control, retime, duration_ms=100):
    """Observe a zero-input release from h=1, including the initial readout."""
    keep = gate(control)
    if retime:
        # Equal retention over equal physical time: new_keep^rate = keep^48000.
        keep = keep ** (REFERENCE_RATE / rate)
    state = 1.0
    outputs = [tanh(1.2 * state)]
    for _ in range(round(rate * duration_ms / 1000)):
        state, output = step(state, 0.0, keep)
        outputs.append(output)
    return outputs


def experiment():
    """Compare the readouts after 100 ms at two control settings."""
    cases = [(REFERENCE_RATE, False), (2 * REFERENCE_RATE, False),
             (2 * REFERENCE_RATE, True)]
    return {
        c: tuple(release(rate, c, retime)[-1] for rate, retime in cases)
        for c in (0.0, 1.0)
    }


def main():
    print("Control    48 kHz    96 kHz unchanged    96 kHz retimed")
    for control, (base, raw, fixed) in experiment().items():
        print(f"{control:7.1f} {base:9.6f} {raw:19.6f} {fixed:17.6f}")


if __name__ == "__main__":
    main()
