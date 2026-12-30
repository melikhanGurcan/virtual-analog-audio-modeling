# From a question to the evidence

[Book contents](https://xmastering.com/textbook/virtual-analog-audio-modeling/) · [Companion overview](../README.md) · [Experiments](../experiments/README.md)

Try to answer each question before following its link. Note which observation would change your mind. The links lead to individual passages from *Virtual Analog Audio Modeling*, Web reading edition 1. Chapter questions and evidence labels are adapted from Melikhan Gürcan’s [web edition](https://xmastering.com/textbook/virtual-analog-audio-modeling/) under [CC BY 4.0](../LICENSE-CONTENT).

### I · Evidence and mathematical foundations

| Chapter | Question | Evidence |
| --- | --- | --- |
| 01 | How can you tell two filter models apart if they match on every note? | [Compare the two response surfaces](https://xmastering.com/textbook/virtual-analog-audio-modeling/what-does-a-model-reproduce/#fig-01-01) |
| 02 | Why can a short impulse response make sustained bass too quiet? | [Calculate the loss from truncating to 64 taps](https://xmastering.com/textbook/virtual-analog-audio-modeling/linear-systems-and-their-limits/#eq-02-20) |
| 03 | Can an alias hide under the fundamental? | [Follow the alias from 1,000 to 1,141 Hz](https://xmastering.com/textbook/virtual-analog-audio-modeling/sampling-spectra-and-measurement-error/#fig-03-01) |
| 04 | Why might a simulated capacitor oscillate on a steady supply? | [Compare four capacitor step responses](https://xmastering.com/textbook/virtual-analog-audio-modeling/continuous-dynamics-and-discretization/#fig-04-01) |
| 05 | Can a voltage sweep identify both resistance and capacitance? | [Recover R and C with a known load](https://xmastering.com/textbook/virtual-analog-audio-modeling/identifiability-and-experiment-design/#eq-05-10) |
| 06 | What does a correct ABX answer tell you about preference? | [Compare identification and preference tasks](https://xmastering.com/textbook/virtual-analog-audio-modeling/listening-as-an-experiment/#sec-06-three) |

### II · Oscillators, controls and filters

| Chapter | Question | Evidence |
| --- | --- | --- |
| 07 | How can aliasing hide in a sawtooth spectrum with the expected harmonic frequencies? | [Calculate the combined harmonic coefficient](https://xmastering.com/textbook/virtual-analog-audio-modeling/phase-fourier-references-and-naive-oscillators/#sec-07-collision) |
| 08 | Which samples does a two-sample polyBLEP change at a sawtooth reset? | [Work out both polyBLEP corrections](https://xmastering.com/textbook/virtual-analog-audio-modeling/blit-blep-and-polynomial-edge-corrections/#eq-08-13) |
| 09 | What happens when a sawtooth wraps exactly as a hard-sync command arrives? | [Trace a simultaneous wrap and reset](https://xmastering.com/textbook/virtual-analog-audio-modeling/hard-sync-pulse-width-and-frequency-modulation/#sec-09-schedule) |
| 10 | Can two oscillators drift in pitch while staying in unison? | [See why shared drift cancels](https://xmastering.com/textbook/virtual-analog-audio-modeling/envelopes-control-voltages-vcas-and-drift/#eq-10-12) |
| 11 | Why can a filter click when its cutoff moves despite a perfect sweep test? | [Convert the stored filter state](https://xmastering.com/textbook/virtual-analog-audio-modeling/time-varying-filter-states/#sec-11-convert) |
| 12 | What does zero-delay feedback mean in a digital filter? | [Solve the ladder loop for the current sample](https://xmastering.com/textbook/virtual-analog-audio-modeling/linear-tpt-zero-delay-feedback-and-ladder-filters/#eq-12-10) |

### III · Nonlinear circuits and numerical methods

| Chapter | Question | Evidence |
| --- | --- | --- |
| 13 | Why can Newton’s method keep jumping past a unique solution? | [Trace a cycle of Newton steps](https://xmastering.com/textbook/virtual-analog-audio-modeling/implicit-nonlinear-feedback-and-newton-solvers/#sec-13-cycle) |
| 14 | Why might a passive diode appear to supply power in a simulation? | [Reverse the diode current probe](https://xmastering.com/textbook/virtual-analog-audio-modeling/wave-digital-filters-for-passive-and-diode-circuits/#sec-14-faults) |
| 15 | Why can two circuit simulations diverge as you shorten the time step? | [Separate interpolation and integration errors](https://xmastering.com/textbook/virtual-analog-audio-modeling/modified-nodal-analysis-and-spice-verification/#sec-15-05) |
| 16 | Can antiderivative antialiasing change a signal below the clipping threshold? | [Derive the gain below the clipping threshold](https://xmastering.com/textbook/virtual-analog-audio-modeling/antiderivative-antialiasing-for-waveshapers/#sec-16-linear) |
| 17 | Why does the filter before an oversampled distortion stage matter? | [Trace two contributions to one spectral line](https://xmastering.com/textbook/virtual-analog-audio-modeling/oversampling-filters-latency-and-processing-cost/#sec-17-02-interaction) |
| 18 | Why can two ladder filters start oscillating at the same setting but settle at different levels? | [See how the same period survives amplitude scaling](https://xmastering.com/textbook/virtual-analog-audio-modeling/resonance-and-self-oscillation-in-the-moog-ladder/#eq-18-08) |

### IV · Instruments and mastering processors

| Chapter | Question | Evidence |
| --- | --- | --- |
| 19 | Which note disappears when you play a fifth note on a four-voice synth? | [Compare which notes each policy interrupts](https://xmastering.com/textbook/virtual-analog-audio-modeling/polyphony-control-routing-and-performance/#tab-19-02) |
| 20 | Why do compressors with identical release settings treat the next hit differently? | [Compare gain at the second burst](https://xmastering.com/textbook/virtual-analog-audio-modeling/dynamics-processors-with-memory/#tab-20-01) |
| 21 | Will an equal and opposite EQ cut undo a boost during automation? | [Check the residuals during an EQ sweep](https://xmastering.com/textbook/virtual-analog-audio-modeling/equalization-under-automation/#tab-21-02) |
| 22 | Can a transformer winding reveal the starting magnetic flux? | [Locate the unknown initial flux in the integral](https://xmastering.com/textbook/virtual-analog-audio-modeling/magnetic-memory-in-tape-and-transformers/#eq-22-02) |
| 23 | Why can a peak rise after sample-rate conversion? | [Isolate the peak change at a fixed sample rate](https://xmastering.com/textbook/virtual-analog-audio-modeling/peak-limiting-and-reconstruction/#tab-23-03) |
| 24 | Should EQ come before or after saturation? | [Swap EQ and saturation in a two-sample example](https://xmastering.com/textbook/virtual-analog-audio-modeling/a-reproducible-mastering-chain/#sec-24-02) |

### V · Identification and machine learning

| Chapter | Question | Evidence |
| --- | --- | --- |
| 25 | How can two engineers rank the same hardware units in opposite order? | [Compare rankings after swapping recorder inputs](https://xmastering.com/textbook/virtual-analog-audio-modeling/hardware-calibration-and-unit-variability/#fig-25-01) |
| 26 | What can two adjacent pulses reveal that isolated impulses miss? | [Calculate the cross term from adjacent pulses](https://xmastering.com/textbook/virtual-analog-audio-modeling/nonlinear-identification-and-volterra-kernels/#eq-26-09) |
| 27 | Why can a neural compressor release twice as fast at 96 kHz? | [Compare recovery times in milliseconds](https://xmastering.com/textbook/virtual-analog-audio-modeling/conditioned-neural-models-across-sample-rates/#tab-27-03) |
| 28 | Can two training runs match every sample but disagree on the gradient? | [Trace a gradient sign reversal](https://xmastering.com/textbook/virtual-analog-audio-modeling/differentiable-dsp-and-recursive-gradients/#eq-28-15) |
| 29 | Does a learned circuit element that absorbs power always give a unique numerical update? | [Check the slope of the learned current](https://xmastering.com/textbook/virtual-analog-audio-modeling/gray-box-models-and-neural-state-space/#sec-29-network) |
| 30 | Why might a model follow a smooth sweep but fail on a two-position switch? | [Compare two paths to the same control value](https://xmastering.com/textbook/virtual-analog-audio-modeling/model-selection-under-distribution-shift/#sec-30-collision) |

### VI · Real-time systems and research validation

| Chapter | Question | Evidence |
| --- | --- | --- |
| 31 | Which audio block owns a MIDI event exactly on a block boundary? | [Assign an event at the block boundary](https://xmastering.com/textbook/virtual-analog-audio-modeling/real-time-cpp-and-event-scheduling/#sec-31-halfopen) |
| 32 | How can a SIMD optimization accidentally silence the last voice? | [Calculate the contribution of the omitted voices](https://xmastering.com/textbook/virtual-analog-audio-modeling/precision-simd-and-computational-budgets/#sec-32-tail) |
| 33 | Why might a browser render differ when its WebAssembly filter matches the native code? | [Inspect the error from holding gain for 128 frames](https://xmastering.com/textbook/virtual-analog-audio-modeling/webassembly-and-interactive-audio/#fig-33-01) |
| 34 | Does an inconclusive listening test establish that two models sound equivalent? | [Test both limits of the equivalence interval](https://xmastering.com/textbook/virtual-analog-audio-modeling/perceptual-validation-and-model-ranking/#eq-34-24) |
| 35 | Why can identical MIDI renders feel different to a player? | [Trace the delay from gesture to output](https://xmastering.com/textbook/virtual-analog-audio-modeling/interaction-latency-and-musical-agency/#sec-35-endpoints) |
| 36 | Can a filter reproduce a published curve and still fail a performance test? | [Compare error bounds for rising and falling sweeps](https://xmastering.com/textbook/virtual-analog-audio-modeling/replication-and-an-original-research-claim/#tab-36-03) |

## Appendices and reference pages

- [Mathematical tools for dynamical models](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-a/)
- [Sampling, spectra and level calibration](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-b/)
- [Circuit conventions and solver diagnostics](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-c/)
- [Test signals, alignment and listening files](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-d/)
- [Statistical decisions and equivalence](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-e/)
- [Reproducing a computation](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-f/)
- [A documentary history of virtual analog design](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-g/)
- [English glossary and Turkish search terms](https://xmastering.com/textbook/virtual-analog-audio-modeling/appendix-h/)
- [Notation and local conventions](https://xmastering.com/textbook/virtual-analog-audio-modeling/notation/)
- [Subject index](https://xmastering.com/textbook/virtual-analog-audio-modeling/subjects/)
- [Figure index](https://xmastering.com/textbook/virtual-analog-audio-modeling/figures/)
- [Experiment and algorithm index](https://xmastering.com/textbook/virtual-analog-audio-modeling/experiments/)
- [Annotated bibliography](https://xmastering.com/textbook/virtual-analog-audio-modeling/bibliography/)
- [Edition record and errata](https://xmastering.com/textbook/virtual-analog-audio-modeling/edition/)
