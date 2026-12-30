[![Virtual Analog Audio Modeling by Melikhan Gürcan. Published by dizzyaudio.](figures/book.jpg)](https://xmastering.com/textbook/virtual-analog-audio-modeling/)

# Virtual Analog Audio Modeling

**Melikhan Gürcan** · Published by dizzyaudio · Web reading edition 1

[Read the free textbook](https://xmastering.com/textbook/virtual-analog-audio-modeling/) · [Find a worked example](chapters/README.md) · [Run the labs](experiments/README.md) · [Cite the book](references/README.md)

Why does changing a test tone from 1,000 Hz to 997 Hz reveal an extra spectral line? At a sampling rate of 48 kHz, the 47th harmonic of a 1,000 Hz tone folds directly onto the fundamental. Lower the tone by just 3 Hz and that harmonic lands at 1,141 Hz. The two lines are now **144 Hz apart**.

![At 1,000 Hz the two lines coincide. At 997 Hz the input and its folded 47th harmonic separate by 144 Hz.](figures/alias.svg)

## Reproduce the result

From the root of this repository, use Python 3.10 or later. The eight scripts and their tests need only the standard library. They generate numbers in memory and use no recordings, network services or audio devices.

~~~sh
python3 -B examples/ch03_alias.py
python3 -B -m unittest discover -s tests -v
~~~

The script predicts frequency locations. To vary the inputs, open the notebooks in Jupyter with a Python 3 kernel and run the cells in order. The [first notebook](notebooks/01-hidden-harmonic.ipynb) checks what a finite recording can resolve. The [second notebook](notebooks/02-release-time.ipynb) asks why two devices with the same stated release time recover differently.

## Choose an experiment

| Chapter | Change one thing | Quantity to check |
| --- | --- | --- |
| [03](examples/ch03_alias.py) | Lower the input frequency by 3 Hz | Separation of the spectral lines |
| [12](examples/ch12_feedback.py) | Insert a sample of delay in a feedback loop | First output of a unit step |
| [14](examples/ch14_waves.py) | Change the resistance at a port | Reflected wave and absorbed power |
| [16](examples/ch16_adaa.py) | Replace a point sample with a ramp average | Output as the two endpoints approach each other |
| [17](examples/ch17_oversampling.py) | Add an image before cubic distortion | Residual amplitude at 3 kHz |
| [20](examples/ch20_compression.py) | Move smoothing across the gain curve | Reduction on the next hit |
| [24](examples/ch24_peaks.py) | Normalize samples or a reconstructed cosine | Peak between adjacent samples |
| [27](examples/ch27_conditioning.py) | Double the sample rate of a recurrent cell | State recovery after 100 ms |

The [lab guide](experiments/README.md) gives the prediction, the numerical check and the limits of each example. Each program isolates one mechanism. None models a commercial processor.

## Read by chapter

The full text lives on XMASTERING. Each link below opens a chapter. Use the [evidence guide](chapters/README.md) to go straight to a figure, equation, table or worked argument.

### I · Evidence and mathematical foundations

- [01 · What does a model reproduce?](https://xmastering.com/textbook/virtual-analog-audio-modeling/what-does-a-model-reproduce/)
- [02 · Linear systems and their limits](https://xmastering.com/textbook/virtual-analog-audio-modeling/linear-systems-and-their-limits/)
- [03 · Sampling, spectra and measurement error](https://xmastering.com/textbook/virtual-analog-audio-modeling/sampling-spectra-and-measurement-error/)
- [04 · Continuous dynamics and discretization](https://xmastering.com/textbook/virtual-analog-audio-modeling/continuous-dynamics-and-discretization/)
- [05 · Identifiability and experiment design](https://xmastering.com/textbook/virtual-analog-audio-modeling/identifiability-and-experiment-design/)
- [06 · Listening as an experiment](https://xmastering.com/textbook/virtual-analog-audio-modeling/listening-as-an-experiment/)

### II · Oscillators, controls and filters

- [07 · Phase, Fourier references and naive oscillators](https://xmastering.com/textbook/virtual-analog-audio-modeling/phase-fourier-references-and-naive-oscillators/)
- [08 · BLIT, BLEP and polynomial edge corrections](https://xmastering.com/textbook/virtual-analog-audio-modeling/blit-blep-and-polynomial-edge-corrections/)
- [09 · Hard sync, pulse width and frequency modulation](https://xmastering.com/textbook/virtual-analog-audio-modeling/hard-sync-pulse-width-and-frequency-modulation/)
- [10 · Envelopes, control voltages, VCAs and drift](https://xmastering.com/textbook/virtual-analog-audio-modeling/envelopes-control-voltages-vcas-and-drift/)
- [11 · State coordinates in time-varying filters](https://xmastering.com/textbook/virtual-analog-audio-modeling/time-varying-filter-states/)
- [12 · Linear TPT, zero-delay feedback and ladder filters](https://xmastering.com/textbook/virtual-analog-audio-modeling/linear-tpt-zero-delay-feedback-and-ladder-filters/)

### III · Nonlinear circuits and numerical methods

- [13 · Implicit nonlinear feedback and Newton solvers](https://xmastering.com/textbook/virtual-analog-audio-modeling/implicit-nonlinear-feedback-and-newton-solvers/)
- [14 · Wave digital filters for passive and diode circuits](https://xmastering.com/textbook/virtual-analog-audio-modeling/wave-digital-filters-for-passive-and-diode-circuits/)
- [15 · Modified nodal analysis and SPICE verification](https://xmastering.com/textbook/virtual-analog-audio-modeling/modified-nodal-analysis-and-spice-verification/)
- [16 · Antiderivative antialiasing for waveshapers](https://xmastering.com/textbook/virtual-analog-audio-modeling/antiderivative-antialiasing-for-waveshapers/)
- [17 · Oversampling filters, latency and processing cost](https://xmastering.com/textbook/virtual-analog-audio-modeling/oversampling-filters-latency-and-processing-cost/)
- [18 · Resonance and self-oscillation in the Moog ladder](https://xmastering.com/textbook/virtual-analog-audio-modeling/resonance-and-self-oscillation-in-the-moog-ladder/)

### IV · Instruments and mastering processors

- [19 · Polyphony, control routing and performance](https://xmastering.com/textbook/virtual-analog-audio-modeling/polyphony-control-routing-and-performance/)
- [20 · Dynamics processors with memory](https://xmastering.com/textbook/virtual-analog-audio-modeling/dynamics-processors-with-memory/)
- [21 · Equalization under automation](https://xmastering.com/textbook/virtual-analog-audio-modeling/equalization-under-automation/)
- [22 · Magnetic memory in tape and transformers](https://xmastering.com/textbook/virtual-analog-audio-modeling/magnetic-memory-in-tape-and-transformers/)
- [23 · Peak limiting and reconstruction](https://xmastering.com/textbook/virtual-analog-audio-modeling/peak-limiting-and-reconstruction/)
- [24 · A reproducible mastering chain](https://xmastering.com/textbook/virtual-analog-audio-modeling/a-reproducible-mastering-chain/)

### V · Identification and machine learning

- [25 · Hardware calibration and unit variability](https://xmastering.com/textbook/virtual-analog-audio-modeling/hardware-calibration-and-unit-variability/)
- [26 · Nonlinear identification and Volterra kernels](https://xmastering.com/textbook/virtual-analog-audio-modeling/nonlinear-identification-and-volterra-kernels/)
- [27 · Conditioned neural models across sample rates](https://xmastering.com/textbook/virtual-analog-audio-modeling/conditioned-neural-models-across-sample-rates/)
- [28 · Differentiable DSP and recursive gradients](https://xmastering.com/textbook/virtual-analog-audio-modeling/differentiable-dsp-and-recursive-gradients/)
- [29 · Gray-box models and neural state space](https://xmastering.com/textbook/virtual-analog-audio-modeling/gray-box-models-and-neural-state-space/)
- [30 · Model selection under distribution shift](https://xmastering.com/textbook/virtual-analog-audio-modeling/model-selection-under-distribution-shift/)

### VI · Real-time systems and research validation

- [31 · Real-time C++ and event scheduling](https://xmastering.com/textbook/virtual-analog-audio-modeling/real-time-cpp-and-event-scheduling/)
- [32 · Precision, SIMD and computational budgets](https://xmastering.com/textbook/virtual-analog-audio-modeling/precision-simd-and-computational-budgets/)
- [33 · WebAssembly and interactive audio](https://xmastering.com/textbook/virtual-analog-audio-modeling/webassembly-and-interactive-audio/)
- [34 · Perceptual validation and model ranking](https://xmastering.com/textbook/virtual-analog-audio-modeling/perceptual-validation-and-model-ranking/)
- [35 · Interaction, latency and musical agency](https://xmastering.com/textbook/virtual-analog-audio-modeling/interaction-latency-and-musical-agency/)
- [36 · Replication and an original research claim](https://xmastering.com/textbook/virtual-analog-audio-modeling/replication-and-an-original-research-claim/)

[Eight appendices and six reference pages](chapters/README.md#appendices-and-reference-pages) · [Author](https://xmastering.com/textbook/virtual-analog-audio-modeling/author) · [Edition and errata](https://xmastering.com/textbook/virtual-analog-audio-modeling/edition/)

## Cite and contribute

Gürcan, M. (2026). *Virtual analog audio modeling* (Web reading edition 1). dizzyaudio. [Read online](https://xmastering.com/textbook/virtual-analog-audio-modeling/).

[Book BibTeX](references/book.bib) · [Chapter BibTeX](references/chapters.bib) · [Citation metadata](CITATION.cff) · [Report a correction](CONTRIBUTING.md) · [Changes](CHANGELOG.md)

ChatGPT assisted with drafting, coding and internal checks. Independent peer review has not been completed.

## Reuse

Original educational text and diagrams are available under [CC BY 4.0](LICENSE-CONTENT). The original example code and tests use [BSD-3-Clause](LICENSE). The [rights notice](THIRD_PARTY_NOTICES.md) explains the scope, including notebook cells and cover artwork. XMASTERING and XMASTERING BASS product code, services and trademarks are outside these grants.
