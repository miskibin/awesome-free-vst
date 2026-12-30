<h1 align="center">awesome-free-vst</h1>

<p align="center">
  <b>Free VST3 plugins that are actually tested in a DAW.</b><br>
  Curated instruments and effects, open source first. Every plugin is installed and run automatically
  on Windows and Linux, and has a screenshot of its real editor.
</p>

<p align="center">
  <a href="https://miskibin.github.io/awesome-free-vst/"><b>Browse the catalog with screenshots and filters →</b></a>
</p>

<p align="center">
  <a href="https://github.com/miskibin/awesome-free-vst/actions/workflows/check.yml"><img alt="plugin checks" src="https://github.com/miskibin/awesome-free-vst/actions/workflows/check.yml/badge.svg"></a>
  <a href="CONTRIBUTING.md"><img alt="contributions welcome" src="https://img.shields.io/badge/contributions-welcome-brightgreen"></a>
  <a href="LICENSE"><img alt="CC0" src="https://img.shields.io/badge/list-CC0--1.0-blue"></a>
</p>

---

Most "free plugin" lists are link dumps: dead downloads, plugins that crash on load, "free"
plugins that turn out to need an account. This list is a machine-checked catalog instead:

- **Free, no strings.** No demos, time limits or sign-up walls. Open-source plugins are preferred and marked.
- **Pinned downloads.** Every installable archive is pinned to a version, size and SHA-256. If upstream silently replaces a file, the check fails.
- **Tested for real.** CI downloads each plugin and runs it in the [Synkopa](https://github.com/miskibin/synkopa) VST3 host. It checks loading, audio, sample rates, state recall, the editor and unloading. These are the same checks a DAW user would hit.
- **Weekly re-check.** Broken links and regressions show up within a week, not after someone complains.
- **One JSON per plugin.** The catalog is plain data ([`catalog.json`](catalog.json)). Any tool can use it.
- **One-click install.** In [Synkopa](#install-them-in-one-click-with-synkopa), a free DAW, **File ▸ Get free plugins…** installs any listed archive in one click and tells you first whether it works on your system.

## Legend

| | |
|:-:|---|
| ✅ | **works**: every check passed |
| ⚠️ | **issues**: it runs, but something needs care (for example it is silent by default or has no editor of its own). The details are in [`results/`](results) |
| ❌ | **fails**: crashes, hangs, does not load, or the download no longer matches |
| ⏳ | not checked yet |
| 📦 | installer or download page only: install it yourself; it cannot be checked automatically |
| — | not available on this platform |

## Plugins

<!-- catalog:start -->
_56 plugins · 42 open source · 40 verified working in Synkopa_

### Instruments

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**Aeolus**](https://archie3d.github.io/aeolus_plugin/)<br><sub>Oleg Kapitonov (Archie3d) · synth · v0.3.0 · ★ 174</sub> | Pipe organ synthesizer based on the classic Aeolus engine, with stops, tremulant and a convincing church-organ sound. | [GPL-3.0](https://github.com/Archie3d/aeolus_plugin) | ⚠️ | ⚠️ |
| [**BETONG**](https://phunkshunz.github.io/maskinhallen/#betong)<br><sub>Phunkshunz · drums · v1.11.0</sub> | A polyrhythmic drum machine for off-grid techno, with built-in sounds and pattern variations. | freeware | ✅ | ✅ |
| [**CA-72**](https://github.com/idlefoundry/ca-72)<br><sub>Idle Foundry · synth · v0.3.2 · ★ 242</sub> | Minimoog Model D emulation whose voice is derived from circuit simulations of the original boards, mono or polyphonic. | [GPL-3.0-or-later](https://github.com/idlefoundry/ca-72) | ✅ | ✅ |
| [**Dexed**](https://asb2m10.github.io/dexed/)<br><sub>Pascal Gauthier (asb2m10) · synth · v1.1.1 · ★ 3.7k</sub> | Six-operator FM synth modelled on the DX7 that loads original DX7 sysex patch banks, with an editor that shows every operator. | [GPL-3.0](https://github.com/asb2m10/dexed) | ✅ | ✅ |
| [**Geonkick**](https://geonkick.org/)<br><sub>Iurie Nistor · drums · v3.9.1 · ★ 209</sub> | Percussion synthesizer that builds kicks, snares, hi-hats and claps from oscillators and envelopes instead of samples. | [GPL-3.0](https://github.com/Geonkick-Synthesizer/geonkick) | 📦 | ✅ |
| [**GLAPP**](https://phunkshunz.github.io/maskinhallen/#glapp)<br><sub>Phunkshunz AUDIO · drums · v3.5.0</sub> | A groove machine for loose techno percussion patterns, combining drum voices and a built-in sequencer. | freeware | ✅ | ✅ |
| [**INTERSECT**](https://tucktuckg00se.github.io/INTERSECT/)<br><sub>tucktuckg00se · sampler · v0.20.2 · ★ 369</sub> | Sample slicer that time-stretches nondestructively and gives every slice its own pitch, envelope and filter settings. | [GPL-3.0](https://github.com/tucktuckg00se/INTERSECT) | ⚠️ | ⚠️ |
| [**JC303**](https://midilab.co/jc303)<br><sub>midilab · synth · v0.14.1 · ★ 334</sub> | TB-303 bass line synth based on Open303, with a built-in acid step sequencer, extra oscillator models and an overdrive. | [GPL-3.0](https://github.com/midilab/jc303) | ✅ | ✅ |
| [**OB-Xf**](https://github.com/surge-synthesizer/OB-Xf)<br><sub>Surge Synth Team · synth · v1.0.3 · ★ 573</sub> | Virtual-analog polysynth modelled on the Oberheim OB-X, continuing OB-Xd; imports OB-Xd patches and banks. | [GPL-3.0](https://github.com/surge-synthesizer/OB-Xf) | ✅ | ✅ |
| [**Overtonium**](https://benjamindehli.github.io/overtonium/)<br><sub>Dehli Musikk · synth · v1.19.0 · ★ 92</sub> | Additive synth laid out like a 32-channel mixer: each channel is one harmonic with its own level, tuning, envelope and LFO. | [AGPL-3.0](https://github.com/benjamindehli/overtonium) | ✅ | ✅ |
| [**Plenio VST3**](https://github.com/jplenio/Plenio-Music-Production-System/tree/v2.0.4/vst3)<br><sub>jplenio · creative · v2.0.4 · ★ 198</sub> | A VST3 instrument for generating songs with a local ComfyUI backend and bringing takes, stems, and MIDI into a DAW. | [Apache-2.0](https://github.com/jplenio/Plenio-Music-Production-System) | ⚠️ | — |
| [**RipplerX**](https://github.com/tiagolr/ripplerx)<br><sub>tiagolr · synth · v1.5.20 · ★ 686</sub> | Physically modelled percussion synth: two coupled resonators struck by a mallet or noise, for bells, marimbas, plucks and metal hits. | [GPL-3.0](https://github.com/tiagolr/ripplerx) | ✅ | ✅ |
| [**sfizz**](https://sfz.tools/sfizz/)<br><sub>SFZ Tools · sampler · v1.2.3 · ★ 107</sub> | Sample player for SFZ instruments, the open format behind many free pianos, drum kits and orchestral libraries. | [BSD-2-Clause](https://github.com/sfztools/sfizz-ui) | 📦 | — |
| [**Six Sines**](https://github.com/baconpaul/six-sines)<br><sub>Paul Walker (baconpaul) · synth · v1.2.1 · ★ 319</sub> | Six-operator phase-modulation synth with a free routing matrix, per-operator envelopes and LFOs, and a large preset library. | [MIT](https://github.com/baconpaul/six-sines) | ✅ | ⚠️ |
| [**Stochas**](https://stochas.org/)<br><sub>Surge Synth Team · creative · v1.4.0 · ★ 572</sub> | Probability-driven step sequencer that sends MIDI to other instruments, for evolving patterns that never quite repeat. | [GPL-3.0](https://github.com/surge-synthesizer/stochas) | ⚠️ | ⚠️ |
| [**Surge XT**](https://surge-synthesizer.github.io/)<br><sub>Surge Synth Team · synth · v1.3.4 · ★ 4.3k</sub> | Deep hybrid synth with wavetable, FM, sample and virtual-analog oscillators, two filter units per voice and a large effects rack. | [GPL-3.0](https://github.com/surge-synthesizer/surge) | ✅ | ✅ |
| [**Szaby Keys**](https://iszabyg-oss.github.io/szabykeys/?lang=en)<br><sub>Szaby G · synth · v1.1.1 · ★ 0</sub> | Reggae, ska and dub instrument with bubble organ, skank keys, dub bass, horns, melodica and drums, plus tape echo, spring reverb, a dub filter and sound system FX pads. | freeware | 📦 | — |

### Effects

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**AIDA-X**](https://github.com/AidaDSP/AIDA-X)<br><sub>Aida DSP · amp-sim · v1.1.0 · ★ 280</sub> | Neural amp and pedal model player with cabinet impulse responses; load community AIDA-X/NAM-style captures of real gear. | [GPL-3.0](https://github.com/AidaDSP/AIDA-X) | ✅ | ✅ |
| [**Box Of Bass**](https://plugins.boxofrules.com/plugins/box-of-bass)<br><sub>Box Of Rules · amp-sim · v1.4.2 · ★ 1</sub> | Studio bass tone from a single DI signal, in one plugin. | freeware | 📦 | ✅ |
| [**BR108**](https://plugins.boxofrules.com/plugins/br108)<br><sub>Box Of Rules · eq · v1.1.2 · ★ 3</sub> | One channel of a 1980s British 24-channel console, measured channel by channel. | freeware | ✅ | ✅ |
| [**BYOD**](https://chowdsp.com/products.html)<br><sub>Chowdhury DSP · amp-sim · v1.3.0 · ★ 606</sub> | Build-your-own guitar distortion: wire drives, amps, tone stacks, cabinets and utilities into a pedalboard graph. | [GPL-3.0](https://github.com/Chowdhury-DSP/BYOD) | 📦 | 📦 |
| [**CHOW Tape Model**](https://chowdsp.com/products.html)<br><sub>Chowdhury DSP · distortion · v2.11.4 · ★ 1.5k</sub> | Physical model of a reel-to-reel tape machine: hysteresis saturation, wow and flutter, loss and degradation. | [GPL-3.0](https://github.com/jatinchowdhury18/AnalogTapeModel) | 📦 | 📦 |
| [**ChromaTransientShaper**](https://haidood.github.io/chroma-release/free-vst-plugins/)<br><sub>Chroma Audio · dynamics · v3.0.0 · ★ 1</sub> | Low-CPU drum and percussion transient shaper with responsive attack and sustain sculpting and a live dual-trace envelope scope. | freeware | ✅ | — |
| [**ChromaWidener**](https://haidood.github.io/chroma-release/free-vst-plugins/)<br><sub>Chroma Audio · utility · v3.1.0 · ★ 1</sub> | Comb-free stereo widener with binaural room depth, side air enhancement, a mono-safe sub-bass anchor, and 32 studio presets. | freeware | ✅ | — |
| [**Dragonfly Reverb**](https://michaelwillis.github.io/dragonfly-reverb/)<br><sub>Michael Willis · reverb · v3.2.10 · ★ 1.2k</sub> | Four algorithmic reverbs (hall, room, plate, early reflections) with musical defaults and a low CPU cost. | [GPL-3.0](https://github.com/michaelwillis/dragonfly-reverb) | ✅ | ✅ |
| [**FILT-R**](https://github.com/tiagolr/filtr)<br><sub>tiagolr · filter · v1.3.0 · ★ 189</sub> | Filter whose cutoff follows a drawn envelope, tempo-synced or triggered by audio or MIDI, for rhythmic sweeps and wobbles. | [AGPL-3.0](https://github.com/tiagolr/filtr) | ✅ | ✅ |
| [**Fire**](https://www.bluewingsmusic.com/fire.html)<br><sub>Blue Wings Music (jerryuhoo) · distortion · v2.1.0 · ★ 660</sub> | Multiband distortion and saturation with tube, tape and digital modes, per-band effect chains, macros and several skins. | [AGPL-3.0](https://github.com/jerryuhoo/Fire) | ✅ | ✅ |
| [**Focus**](https://plugins.boxofrules.com/plugins/focus)<br><sub>Box Of Rules · utility · v1.2.1 · ★ 0</sub> | Removes the peripherals of a stereo signal and keeps what sits in the middle. Stereo only. | freeware | ✅ | ✅ |
| [**Gate-12**](https://github.com/tiagolr/gate12)<br><sub>tiagolr · modulation · v1.3.3 · ★ 336</sub> | Trance gate and volume shaper with drawable envelopes, twelve switchable patterns and MIDI or audio triggering. | [GPL-3.0](https://github.com/tiagolr/gate12) | ✅ | ✅ |
| [**GlueMaid**](https://garebear99.github.io/GlueMaid/)<br><sub>GareBear99 · dynamics · v1.0.0-alpha · ★ 7</sub> | Zero-latency bus compressor with pattern-adaptive glue, parallel crushing and a precise gain-reduction range control. | [MIT](https://github.com/GareBear99/GlueMaid) | ✅ | ✅ |
| [**Maim**](https://github.com/ArdenButterfield/Maim)<br><sub>Arden Butterfield · distortion · v1.1.1 · ★ 398</sub> | Distortion that runs audio through MP3 encoding with adjustable bitrate and glitch controls, for crunchy digital artifacts. | [GPL-3.0](https://github.com/ArdenButterfield/Maim) | 📦 | ✅ |
| [**master_me**](https://github.com/trummerschlunk/master_me)<br><sub>Klaus Scheuermann (trummerschlunk) · dynamics · v1.3.1 · ★ 777</sub> | Automatic mastering chain with leveler, compressors, EQ and limiter that evens out loudness for podcasts, streams and quick masters. | [GPL-3.0](https://github.com/trummerschlunk/master_me) | ✅ | ✅ |
| [**Memo Upscale**](https://plugins.boxofrules.com/plugins/memo-upscale)<br><sub>Box Of Rules · utility · v1.1.1 · ★ 0</sub> | Reduces noise in phone recordings of instruments and shapes their tone towards a studio microphone or DI signal. | freeware | 📦 | — |
| [**Nightchain Lite**](https://dystonia.itch.io/fx-lab-lite)<br><sub>DYSTØNIA · delay · v1.0.1</sub> | Tempo-friendly delay, reverb and saturation in one window, with 12 presets aimed at house and techno. | freeware | 📦 | — |
| [**Noise Repellent**](https://github.com/lucianodato/noise-repellent)<br><sub>Luciano Dato · utility · v0.4.1 · ★ 589</sub> | Broadband noise reduction that learns a noise profile and spectrally subtracts it from voice, guitar or field recordings. | [LGPL-3.0](https://github.com/lucianodato/noise-repellent) | ✅ | ✅ |
| [**PeakEater**](https://github.com/vvvar/PeakEater)<br><sub>vvvar · distortion · v0.8.2 · ★ 482</sub> | Wave shaper that clips and folds peaks with adjustable shape, drive and oversampling, for loudness and gritty distortion. | [GPL-3.0](https://github.com/vvvar/PeakEater) | ✅ | ✅ |
| [**PerceptoMap**](https://github.com/hqrrr/PerceptoMap)<br><sub>hqrrr · analyzer · v0.18.2 · ★ 86</sub> | Real-time analyzer that shows perceptual views of audio: Mel spectrogram, MFCCs, chromagram, tempogram and more. | [AGPL-3.0](https://github.com/hqrrr/PerceptoMap) | ⚠️ | ⚠️ |
| [**Picking Fingers**](https://plugins.boxofrules.com/plugins/picking-fingers)<br><sub>Box Of Rules · creative · v1.3.1 · ★ 0</sub> | Gives a fingerstyle bass part the tone of a pick, or a picked part the tone of fingers. | freeware | ✅ | ✅ |
| [**QDelay**](https://github.com/tiagolr/qdelay)<br><sub>tiagolr · delay · v1.2.3 · ★ 179</sub> | Dual delay with independent left and right lines, ping-pong, filtering, saturation and modulation on the repeats. | [GPL-3.0](https://github.com/tiagolr/qdelay) | ✅ | ✅ |
| [**REEV-R**](https://github.com/tiagolr/reevr)<br><sub>tiagolr · reverb · v1.4.0 · ★ 312</sub> | Convolution reverb with drawable pre- and post-envelopes, for gated, swelling or ducked spaces locked to the beat. | [GPL-3.0](https://github.com/tiagolr/reevr) | ✅ | ✅ |
| [**s(M)exoscope**](https://audiodev.blog/smexoscope/)<br><sub>Matthijs Hollemans · analyzer · v1.0.2 · ★ 87</sub> | Modern rebuild of the classic s(M)exoscope oscilloscope, with triggering and freeze for inspecting waveforms in detail. | [GPL-3.0](https://github.com/hollance/sMexoscope) | ✅ | ✅ |
| [**TIME-12**](https://github.com/tiagolr/time12)<br><sub>tiagolr · delay · v1.2.3 · ★ 326</sub> | Delay whose time is modulated by a drawn envelope, for tape-stop, stutter, pitch-bend and reverse-style effects in sync. | [GPL-3.0](https://github.com/tiagolr/time12) | ✅ | ✅ |
| [**Unravel**](https://github.com/themightyzq/unravel-vst)<br><sub>themightyzq · creative · v1.7.0 · ★ 22</sub> | Splits audio live into tonal, transient and noise streams that you rebalance, like a real-time spectral deconstruct tool. | [GPL-3.0](https://github.com/themightyzq/unravel-vst) | ✅ | ✅ |
| [**VD Mid Tube EQ**](https://vd-audio-plugins.com/free-eq.html?src=afv#mid-tube-eq)<br><sub>VD Audio · eq · v1.0.5 · ★ 0</sub> | Model of a passive tube midrange EQ with three bands (low-mid boost, mid dip, high-mid boost) for vocals, guitars and snare. | freeware | ✅ | — |
| [**VD Tube EQ**](https://vd-audio-plugins.com/free-eq.html?src=afv#tube-eq)<br><sub>VD Audio · eq · v1.0.5 · ★ 0</sub> | Model of a passive tube program EQ: low boost and cut on the same frequency, high boost with bandwidth control and a high-cut shelf. | freeware | ✅ | — |
| [**Voxengo SPAN**](https://www.voxengo.com/product/span/)<br><sub>Voxengo · analyzer · v3.24</sub> | Real-time spectrum analyzer with adjustable FFT size, slope, peak hold and multi-channel views, a mixing-bus staple. | freeware | 📦 | — |
| [**WarpCore**](https://manaswolrd.github.io/index.html#warpcore)<br><sub>ManasWolrd · creative · v0.0.12 · ★ 73</sub> | Multiband spectral inversion effect in the style of PiWarp and Wormhole, for robotic voices and inverted harmonies. | [GPL-3.0](https://github.com/ManasWolrd/WarpCore) | ✅ | ✅ |
| [**WetDelay**](https://wetvst.com/wetdelay/)<br><sub>yonie · delay · v1.4.1 · ★ 45</sub> | 1980s studio-rack stereo delay with six fixed times, tap tempo, channel crosstalk and a 12-bit, 24 kHz signal path. | [MIT](https://github.com/yonie/WetDelay) | ✅ | ✅ |
| [**WetReverb**](https://wetvst.com/wetreverb/)<br><sub>yonie · reverb · v1.3.1 · ★ 39</sub> | 1980s rack-style digital reverb with five programs, a 24 kHz internal rate and 12-bit quantisation for a grainy vintage tail. | [MIT](https://github.com/yonie/WetReverb) | ✅ | ✅ |
| [**Wolf Shaper**](https://github.com/wolf-plugins/wolf-shaper)<br><sub>Wolf Plugins · distortion · v1.0.2 · ★ 269</sub> | Waveshaper where you draw the transfer curve yourself with spline points, from gentle saturation to hard folding. | [GPL-3.0](https://github.com/wolf-plugins/wolf-shaper) | ✅ | ✅ |
| [**ZL Compressor**](https://zl-audio.github.io/plugins/zlcompressor/)<br><sub>ZL Audio · dynamics · v0.6.1 · ★ 252</sub> | Compressor with clean, classic, optical and vocal styles, a sidechain EQ, lookahead, oversampling and mid/side modes. | [AGPL-3.0](https://github.com/ZL-Audio/ZLCompressor) | 📦 | ✅ |
| [**ZL Equalizer 2**](https://zl-audio.github.io/plugins/zlequalizer2/)<br><sub>ZL Audio · eq · v1.4.2 · ★ 1.1k</sub> | Parametric and dynamic EQ with up to 24 bands, mid/side and left/right modes, sidechain, a spectrum analyzer and match EQ. | [AGPL-3.0](https://github.com/ZL-Audio/ZLEqualizer) | 📦 | ⚠️ |
| [**ZL Splitter**](https://github.com/ZL-Audio/ZLSplitter)<br><sub>ZL Audio · utility · v0.4.0 · ★ 176</sub> | Splits a signal into left/right, mid/side, low/high, transient/steady or peak/steady parts for separate processing. | [AGPL-3.0](https://github.com/ZL-Audio/ZLSplitter) | 📦 | ⚠️ |

### Bundles

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**Airwindows Consolidated**](https://www.airwindows.com/)<br><sub>Chris Johnson, packaged by Paul Walker · suite · v2026-12-06 · ★ 780</sub> | Every Airwindows processor (hundreds of saturators, consoles, reverbs, EQs and oddities) behind one browsable plugin. | [MIT](https://github.com/baconpaul/airwin2rack) | ❌ | ❌ |
| [**Cardinal**](https://cardinal.kx.studio/)<br><sub>DISTRHO · modular · v26.02 · ★ 3.3k</sub> | Self-contained modular rack based on VCV Rack with over a thousand open-source modules, as an instrument or an effect. | [GPL-3.0](https://github.com/DISTRHO/Cardinal) | 📦 | 📦 |
| [**Uhhyou Plugins**](https://ryukau.github.io/VSTPlugins/)<br><sub>Takamitsu Endo (ryukau) · suite · v0.71.0 · ★ 398</sub> | 38 experimental synths, drum synths and effects: FDN and lattice reverbs, phasers, ring mods, cymbals, snares and a limiter. | [GPL-3.0](https://github.com/ryukau/VSTPlugins) | ✅ | ✅ |

<!-- catalog:end -->

## Install them in one click with Synkopa

[**Synkopa**](https://github.com/miskibin/synkopa) is a free DAW for Windows, Linux and macOS, and the
host these checks run in. Its **File ▸ Get free plugins…** window reads this catalog: it shows each
plugin's screenshot and its check result for your system, downloads the pinned archive, verifies the
checksum and installs it into your VST3 folder. The plugin then appears in the effect picker and
under **+ Channel**. Every plugin here also works in any other VST3 host.

<p align="center"><img src="site/synkopa-store.webp" width="100%" alt="Synkopa's Free plugins window: the plugins from this list with their editor screenshots and GitHub stars, OB-Xf selected with a Works in Synkopa result and an Install button"></p>

<p align="center"><a href="https://github.com/miskibin/synkopa/releases/latest"><b>Download Synkopa</b></a> (free, open source) · <a href="https://miskibin.github.io/synkopa/">synkopa website</a></p>

## What "tested" means

Each archive is unpacked and its `.vst3` bundles are run through
[`synkopa-plugin-check`](https://github.com/miskibin/synkopa/tree/main/crates/plugin-check)
in a separate process, so a crash or a hang is recorded as a result:

| check | passes when |
|---|---|
| scan | the bundle exposes at least one stereo effect or instrument |
| instantiate | every class loads at 48 kHz / 512 samples |
| audio | output stays finite for a test signal (effects) or a held chord (instruments); silence is a warning |
| rates | it also runs at 44.1 kHz / 64 and 96 kHz / 1024 |
| state | its saved state loads into a fresh instance with the same parameters |
| editor | its editor opens and stays open |
| screenshot | the editor actually draws something (the PNG in [`screenshots/`](screenshots)) |
| teardown | it closes and unloads without crashing |

The full report for each platform, including CPU use per block, load time, parameter count and
editor size, is in `results/<id>/<platform>.json`. A passing check means the plugin works in
Synkopa's host. It is **not** a security audit: these are third-party binaries, so install what
you trust.

## Contributing

New plugins, fixes and version bumps are very welcome. The quickest way to add a plugin is the
**[Submit a plugin](https://github.com/miskibin/awesome-free-vst/issues/new?template=submit-plugin.yml)**
form: a bot turns it into a pull request and runs the check. By hand ([CONTRIBUTING.md](CONTRIBUTING.md)):

1. Add `plugins/<id>.json` (copy a similar entry).
2. Run `python scripts/catalog.py pin <id>` to fill in the checksum, size and bundle list.
3. Open a pull request. CI checks the plugin on Windows and Linux and posts the results.

Plugin developers: if your plugin fails here, the report says which stage failed and why.
Open an issue if you think the check is wrong.

## Using the catalog

`catalog.json` is regenerated on every change. Each plugin includes its downloads per platform
(`windows-x64`, `linux-x64`, `macos-*`), the latest check results per platform (`verified`) and
its screenshot (`screenshot.url`, `width`, `height`):

```
https://raw.githubusercontent.com/miskibin/awesome-free-vst/main/catalog.json
```

The format of one entry is described by [`schema/plugin.schema.json`](schema/plugin.schema.json).

## License

The list (manifests, results, `catalog.json`) is [CC0-1.0](LICENSE). Screenshots show each
plugin's own interface and belong to their authors. They are included to identify the plugins.
Plugins keep their own licenses, listed per entry.
