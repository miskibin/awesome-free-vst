# Contributing

Thanks for helping. One plugin per pull request keeps the review and the CI check readable.

## What belongs here

- **Free to download and use**, with no trial, time limit, nag-to-unlock, account or e-mail wall.
- **VST3** for at least Windows x64 or Linux x64. CLAP and LV2 builds can be mentioned in
  `notes`, but the check runs VST3.
- **A stable release**, never a nightly or a build that changes daily (exception: projects that
  only publish rolling builds; say so in `notes`).
- **Open source is preferred.** Use the project's SPDX license id. Freeware is welcome when it is
  good and has no strings attached; set `"license": "freeware"`.
- Downloads come from the developer: their GitHub releases or their own site. No mirrors or
  re-uploads.

## Adding a plugin: the quick way

Fill in the **[Submit a plugin](https://github.com/miskibin/awesome-free-vst/issues/new?template=submit-plugin.yml)**
form. A bot builds `plugins/<id>.json` from it, downloads and pins the archives, and opens a
pull request where the check runs on Windows and Linux. If something is missing it replies on
the issue; edit the issue and it tries again.

## Adding a plugin by hand

1. Create `plugins/<id>.json`. `<id>` is the kebab-case name (`surge-xt`). Start from a
   similar entry:

   ```json
   {
     "$schema": "../schema/plugin.schema.json",
     "id": "my-plugin",
     "name": "My Plugin",
     "developer": "Jane Doe",
     "description": "One sentence, in your own words, about what it is and what it is good at.",
     "kind": "effect",
     "category": "delay",
     "tags": ["tape", "ping-pong"],
     "license": "GPL-3.0-or-later",
     "source": "https://github.com/jane/my-plugin",
     "homepage": "https://jane.dev/my-plugin",
     "version": "1.2.0",
     "released": "2026-10-01",
     "downloads": {
       "windows-x64": { "type": "zip", "url": "https://github.com/jane/my-plugin/releases/download/v1.2.0/my-plugin-win64.zip" },
       "linux-x64": { "type": "tar.xz", "url": "https://github.com/jane/my-plugin/releases/download/v1.2.0/my-plugin-linux-x86_64.tar.xz" }
     }
   }
   ```

2. Pin the archives. This downloads them, records `sha256` and `size`, and lists the `.vst3`
   bundles inside:

   ```sh
   python scripts/catalog.py pin my-plugin
   ```

   If the archive also holds bundles you don't want installed (debug builds, other
   architectures), remove them from `bundles`.

3. Validate:

   ```sh
   python scripts/catalog.py validate
   ```

4. Open a pull request. The `check` workflow runs the plugin on Windows and Linux. The job
   summary shows the result of every check. A failing plugin can still be listed when the
   failure is understood and written in `notes`, but most fails mean "not yet".

### Field guide

| field | notes |
|---|---|
| `kind` | `instrument`, `effect`, or `bundle` (a collection mixing both, or many effects) |
| `category` | one of the values in the schema: `synth`, `sampler`, `drums`, `modular`, `reverb`, `delay`, `eq`, `dynamics`, `distortion`, `modulation`, `filter`, `amp-sim`, `pitch`, `utility`, `analyzer`, `creative`, `suite` |
| `tags` | up to 8 kebab-case words people would search for. Don't repeat the category |
| `description` | 20–200 characters, your own words. No marketing copy pasted from the website |
| `downloads.*.type` | `zip`, `tar.gz` or `tar.xz` for an archive with the `.vst3` inside (one-click install, checked by CI); `installer` for an `.exe`/`.msi`/`.deb`; `page` when the user must pick a file themselves |
| `class` | which plugin in a multi-plugin bundle to screenshot, by part of its name |
| `notes` | anything a user should know before installing (needs sample libraries, outputs MIDI only, …) |

## Updating a plugin

Change `version`, `released` and the URLs, run `pin` again and open a PR. Results for the old
version are no longer shown once the new one is checked.

## Reporting a broken plugin

Open an issue with the "Plugin broken" template, or a PR that fixes the entry. The weekly check
catches most breakage on its own.

## Code of conduct

Be kind and assume good faith. Plugin developers give their work away for free, so report
problems the way you'd want to receive them.
