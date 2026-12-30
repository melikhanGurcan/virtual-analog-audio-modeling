# Eight experiments in virtual analog modeling

[Overview](../README.md) · [Chapter evidence](../chapters/README.md) · [How to cite a result](../references/README.md)

Run each command from the repository root using Python 3.10 or later. Before you run it, decide which value should change. Keep a note of the quantity you held fixed. All inputs are constructed for teaching. Numbers below are rounded.

## 03 · Hide a harmonic in plain sight

[Chapter 3, spectral folding](https://xmastering.com/textbook/virtual-analog-audio-modeling/sampling-spectra-and-measurement-error/#fig-03-01) · [Source](../examples/ch03_alias.py) · [Notebook](../notebooks/01-hidden-harmonic.ipynb)

`python3 -B examples/ch03_alias.py`

At 48,000 samples per second, the Nyquist frequency is 24,000 Hz. For a harmonic between 24,000 and 48,000 Hz, subtract its frequency from 48,000 Hz to get its folded location. A 1,000 Hz input gives a line at 1,000 Hz. With 997 Hz the harmonic falls at 46,859 Hz. The sampled line moves to 48,000 − 46,859 = 1,141 Hz. Its displacement is 141 Hz and its distance from the new fundamental is 144 Hz. Which quantity does your spectrum analyzer show?

![Two spectral locations move apart when the input changes from 1,000 to 997 Hz.](../figures/alias.svg)

Coincidence alone says nothing about level. Two components can also cancel. The notebook tests the role of phase and recording duration.

## 12 · Spend a sample in the feedback path

[Chapter 12](https://xmastering.com/textbook/virtual-analog-audio-modeling/linear-tpt-zero-delay-feedback-and-ladder-filters/) · [Source](../examples/ch12_feedback.py)

`python3 -B examples/ch12_feedback.py`

A trapezoidal low-pass stage starts at rest. Its open-stage cutoff is 12 kHz and the sample rate is 48 kHz. With unity negative feedback, solving the loop immediately gives 1/3 for the first step sample. Returning the previous output gives 1/2. Both converge to 1/2. A test of DC gain alone would miss the change.

Set feedback to zero. If the two traces still differ, look for a mismatched initial state. The exercise uses one linear stage.

## 14 · Reverse a current probe

[Chapter 14](https://xmastering.com/textbook/virtual-analog-audio-modeling/wave-digital-filters-for-passive-and-diode-circuits/) · [Source](../examples/ch14_waves.py)

`python3 -B examples/ch14_waves.py`

Send a 1.2 V incident wave into a 600 Ω port terminated by a 300 Ω resistor. The reflected wave is −0.4 V. The absorbed power is still positive at about 0.5333 mW. Check it twice, once as voltage times current and once as the difference between the squared wave amplitudes divided by four times the port resistance.

Reversing only the current probe flips the displayed sign. Matching the load to the port eliminates the reflection. These checks assume a memoryless resistor and current directed into the positive terminal.

## 16 · Average a ramp through a saturator

[Chapter 16](https://xmastering.com/textbook/virtual-analog-audio-modeling/antiderivative-antialiasing-for-waveshapers/) · [Source](../examples/ch16_adaa.py)

`python3 -B examples/ch16_adaa.py`

Let the transfer be x divided by the square root of 1 + x². On a linear ramp from zero to one, the endpoint gives approximately 0.7071 while the interval average is √2 − 1, approximately 0.4142. Substitute identical endpoints and check that the average returns the static value. Then try two adjacent floating-point numbers.

The rationalized expression avoids subtracting nearly equal square roots. This check concerns the divided difference. Measuring alias rejection would require a separate spectral reference.

## 17 · Find an image that survives the output filter

[Chapter 17](https://xmastering.com/textbook/virtual-analog-audio-modeling/oversampling-filters-latency-and-processing-cost/#sec-17-02-interaction) · [Source](../examples/ch17_oversampling.py)

`python3 -B examples/ch17_oversampling.py`

Cube a unit cosine at 17 kHz. At 48 kHz, the third harmonic at 51 kHz folds to 3 kHz with coefficient 0.25. Sampling the cosine analytically at four times the rate and immediately discarding three samples out of four gives the same result. Filtering the cubed signal before decimation reduces that coefficient below 0.000001.

Now inject a 31 kHz image of amplitude 0.1 before cubing. The cross term at twice 17 kHz minus 31 kHz contributes about 0.075. An output filter that passes 3 kHz leaves that contribution in place. Try a negative image amplitude to reverse its sign. The periodic, centered filter omits stream boundaries and causal latency.

## 20 · Put memory on opposite sides of a gain curve

[Chapter 20](https://xmastering.com/textbook/virtual-analog-audio-modeling/dynamics-processors-with-memory/#tab-20-01) · [Source](../examples/ch20_compression.py) · [Notebook](../notebooks/02-release-time.ipynb)

`python3 -B examples/ch20_compression.py`

Send a unit hit, wait 100 control ticks at amplitude 0.1, then send a 0.4 probe. One tick lasts 1 ms. Both designs use a 0.5 threshold, 4:1 ratio, instantaneous attack and 100 ms release. The level smoother has dropped below threshold when the probe arrives. The gain smoother still applies about 1.6446 dB of reduction.

Change the waiting interval. A single time constant does not specify the variable that decays. These control-rate calculations omit audio interpolation, lookahead and detector bandwidth.

## 24 · Set the wrong ceiling

[Chapter 24, export](https://xmastering.com/textbook/virtual-analog-audio-modeling/a-reproducible-mastering-chain/#sec-24-export) · [Source](../examples/ch24_peaks.py)

`python3 -B examples/ch24_peaks.py`

For a periodic cosine at a quarter of the sample rate, a phase of π/4 makes every sample miss a crest. The largest sample magnitude is the amplitude divided by √2. Setting the sample peak to −1 dBFS therefore yields an analytical peak of about +2.0103 dB relative to full scale. If you target the continuous peak instead, the samples reach −4.0103 dBFS.

The 3.0103 dB gap belongs to this phase and frequency under ideal reconstruction. It is neither a general safety margin nor a standardized true-peak measurement.

## 27 · Change the clock of a recurrent cell

[Chapter 27](https://xmastering.com/textbook/virtual-analog-audio-modeling/conditioned-neural-models-across-sample-rates/#tab-27-03) · [Source](../examples/ch27_conditioning.py)

`python3 -B examples/ch27_conditioning.py`

A scalar gated unit has a retention factor per sample. At control zero, the readout after 100 ms is about 0.414888 at 48 kHz. Reusing the factor at 96 kHz gives 0.161022. Taking its square root restores the readout at shared time points. Repeat with control one to see how a slower gate changes the curve.

The weights are hand chosen. The derivation assumes aligned, piecewise-constant inputs and a gate independent of the hidden state. It gives no general conversion rule for trained networks.
