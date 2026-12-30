# SPDX-License-Identifier: BSD-3-Clause
"""Chapter 14. Does a reflected voltage wave imply a source of power?

At a resistive port, a matched load reflects nothing. A smaller resistance
can reflect a negative wave and still absorb power. Define current into
the load at its positive voltage terminal.
"""


def scatter(incident, load, port):
    """Return reflected wave (V), voltage (V) and current (A).

    The incident wave is in volts. Use finite resistances in ohms.
    The wave definitions are a = v + port*i and b = v - port*i.
    """
    if port <= 0 or load < 0:
        raise ValueError("port must be positive and load nonnegative")
    reflected = incident * ((load - port) / (load + port))
    voltage = (incident + reflected) / 2
    current = (incident - reflected) / (2 * port)
    return reflected, voltage, current


def main():
    incident, port = 1.2, 600
    print("Load (ohm)   Reflected (V)   Absorbed (mW)   Reversed probe (mW)")
    for load in (0, 300, 600, 1200):
        reflected, v, i = scatter(incident, load, port)
        power = 1000 * v * i
        reversed_power = -power if power else 0.0
        print(f"{load:10}   {reflected:13.3f}   {power:13.4f}   {reversed_power:19.4f}")


if __name__ == "__main__":
    main()
