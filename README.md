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
- **One JSON per plugin.** The catalog is plain data ([`catalog.json`](catalog.json)). Any tool can use it. Synkopa's built-in Plugin Store reads it for one-click installs.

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
_18 plugins · 18 open source · 4 verified working in Synkopa_

### Instruments

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**Dexed**](https://asb2m10.github.io/dexed/)<br><sub>Pascal Gauthier (asb2m10) · synth · v1.1.1</sub> | Six-operator FM synth modelled on the DX7 that loads original DX7 sysex patch banks, with an editor that shows every operator. | [GPL-3.0](https://github.com/asb2m10/dexed) | ⚠️ | ⚠️ |
| [**Geonkick**](https://geonkick.org/)<br><sub>Iurie Nistor · drums · v3.9.1</sub> | Percussion synthesizer that builds kicks, snares, hi-hats and claps from oscillators and envelopes instead of samples. | [GPL-3.0](https://github.com/Geonkick-Synthesizer/geonkick) | 📦 | ❌ |
| [**RipplerX**](https://github.com/tiagolr/ripplerx)<br><sub>tiagolr · synth · v1.5.20</sub> | Physically modelled percussion synth: two coupled resonators struck by a mallet or noise, for bells, marimbas, plucks and metal hits. | [GPL-3.0](https://github.com/tiagolr/ripplerx) | ⚠️ | ⚠️ |
| [**sfizz**](https://sfz.tools/sfizz/)<br><sub>SFZ Tools · sampler · v1.2.3</sub> | Sample player for SFZ instruments, the open format behind many free pianos, drum kits and orchestral libraries. | [BSD-2-Clause](https://github.com/sfztools/sfizz-ui) | 📦 | — |
| [**Stochas**](https://stochas.org/)<br><sub>Surge Synth Team · creative · v1.4.0</sub> | Probability-driven step sequencer that sends MIDI to other instruments, for evolving patterns that never quite repeat. | [GPL-3.0](https://github.com/surge-synthesizer/stochas) | ⚠️ | ⚠️ |
| [**Surge XT**](https://surge-synthesizer.github.io/)<br><sub>Surge Synth Team · synth · v1.3.4</sub> | Deep hybrid synth with wavetable, FM, sample and virtual-analog oscillators, two filter units per voice and a large effects rack. | [GPL-3.0](https://github.com/surge-synthesizer/surge) | ⚠️ | ⚠️ |

### Effects

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**AIDA-X**](https://github.com/AidaDSP/AIDA-X)<br><sub>Aida DSP · amp-sim · v1.1.0</sub> | Neural amp and pedal model player with cabinet impulse responses; load community AIDA-X/NAM-style captures of real gear. | [GPL-3.0](https://github.com/AidaDSP/AIDA-X) | ❌ | ✅ |
| [**BYOD**](https://chowdsp.com/products.html)<br><sub>Chowdhury DSP · amp-sim · v1.3.0</sub> | Build-your-own guitar distortion: wire drives, amps, tone stacks, cabinets and utilities into a pedalboard graph. | [GPL-3.0](https://github.com/Chowdhury-DSP/BYOD) | 📦 | 📦 |
| [**CHOW Tape Model**](https://chowdsp.com/products.html)<br><sub>Chowdhury DSP · distortion · v2.11.4</sub> | Physical model of a reel-to-reel tape machine: hysteresis saturation, wow and flutter, loss and degradation. | [GPL-3.0](https://github.com/jatinchowdhury18/AnalogTapeModel) | 📦 | 📦 |
| [**Dragonfly Reverb**](https://michaelwillis.github.io/dragonfly-reverb/)<br><sub>Michael Willis · reverb · v3.2.10</sub> | Four algorithmic reverbs (hall, room, plate, early reflections) with musical defaults and a low CPU cost. | [GPL-3.0](https://github.com/michaelwillis/dragonfly-reverb) | ✅ | ✅ |
| [**FILT-R**](https://github.com/tiagolr/filtr)<br><sub>tiagolr · filter · v1.3.0</sub> | Filter whose cutoff follows a drawn envelope, tempo-synced or triggered by audio or MIDI, for rhythmic sweeps and wobbles. | [AGPL-3.0](https://github.com/tiagolr/filtr) | ❌ | ❌ |
| [**Gate-12**](https://github.com/tiagolr/gate12)<br><sub>tiagolr · modulation · v1.3.3</sub> | Trance gate and volume shaper with drawable envelopes, twelve switchable patterns and MIDI or audio triggering. | [GPL-3.0](https://github.com/tiagolr/gate12) | ❌ | ❌ |
| [**REEV-R**](https://github.com/tiagolr/reevr)<br><sub>tiagolr · reverb · v1.4.0</sub> | Convolution reverb with drawable pre- and post-envelopes, for gated, swelling or ducked spaces locked to the beat. | [GPL-3.0](https://github.com/tiagolr/reevr) | ❌ | ❌ |
| [**TIME-12**](https://github.com/tiagolr/time12)<br><sub>tiagolr · delay · v1.2.3</sub> | Delay whose time is modulated by a drawn envelope, for tape-stop, stutter, pitch-bend and reverse-style effects in sync. | [GPL-3.0](https://github.com/tiagolr/time12) | ❌ | ❌ |
| [**Wolf Shaper**](https://github.com/wolf-plugins/wolf-shaper)<br><sub>Wolf Plugins · distortion · v1.0.2</sub> | Waveshaper where you draw the transfer curve yourself with spline points, from gentle saturation to hard folding. | [GPL-3.0](https://github.com/wolf-plugins/wolf-shaper) | ⚠️ | ✅ |

### Bundles

| Plugin | What it is | License | Windows | Linux |
|---|---|---|:-:|:-:|
| [**Airwindows Consolidated**](https://www.airwindows.com/)<br><sub>Chris Johnson, packaged by Paul Walker · suite · v2026-12-06</sub> | Every Airwindows processor (hundreds of saturators, consoles, reverbs, EQs and oddities) behind one browsable plugin. | [MIT](https://github.com/baconpaul/airwin2rack) | ✅ | ✅ |
| [**Cardinal**](https://cardinal.kx.studio/)<br><sub>DISTRHO · modular · v26.02</sub> | Self-contained modular rack based on VCV Rack with over a thousand open-source modules, as an instrument or an effect. | [GPL-3.0](https://github.com/DISTRHO/Cardinal) | 📦 | 📦 |
| [**ZamAudio Plugins**](https://www.zamaudio.com/)<br><sub>Damien Zammit · suite · v4.5</sub> | Mixing and mastering collection: compressors, multiband dynamics, a tube saturator, graphic and parametric EQs, a delay and more. | [GPL-2.0](https://github.com/zamaudio/zam-plugins) | ❌ | ❌ |

<!-- catalog:end -->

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

New plugins, fixes and version bumps are very welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md). In short:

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
