# tc-call

Drop-in extractor plugin that fixes `Unable to extract next.js data` on TC v2 (Next.js App Router) pages, where `<script id="__NEXT_DATA__">` was removed in favor of Schema.org JSON-LD (`application/ld+json` `@graph`).

No changes to your existing commands or wrapper scripts are needed — once installed, it loads automatically.

---

## Quick Install

Pick the method that matches your OS. Works with standalone binaries, system packages, and Python installs.

### Linux / macOS

**With `git` (recommended, easy to update):**
```bash
mkdir -p ~/.config/yt-dlp/plugins && \
git clone https://github.com/dtnpz/tc-call.git ~/.config/yt-dlp/plugins/tc-call
```

**Without `git` (`curl` one-liner):**
```bash
mkdir -p ~/.config/yt-dlp/plugins/tc-call/yt_dlp_plugins/extractor && \
curl -fsSL https://raw.githubusercontent.com/dtnpz/tc-call/main/yt_dlp_plugins/extractor/tc_v2.py \
  -o ~/.config/yt-dlp/plugins/tc-call/yt_dlp_plugins/extractor/tc_v2.py
```

### Windows (PowerShell)

**With `git`:**
```powershell
New-Item -ItemType Directory -Force "$env:APPDATA\yt-dlp\plugins" | Out-Null
git clone https://github.com/dtnpz/tc-call.git "$env:APPDATA\yt-dlp\plugins\tc-call"
```

**Without `git` (one-liner):**
```powershell
$dir = "$env:APPDATA\yt-dlp\plugins\tc-call\yt_dlp_plugins\extractor"
New-Item -ItemType Directory -Force $dir | Out-Null
Invoke-WebRequest "https://raw.githubusercontent.com/dtnpz/tc-call/main/yt_dlp_plugins/extractor/tc_v2.py" -OutFile "$dir\tc_v2.py"
```

**Manual ZIP (no terminal needed):**
1. Click **Code -> Download ZIP** on this page and extract it.
2. Open `%APPDATA%\yt-dlp\plugins\` (create it if it doesn't exist) — or create a `yt-dlp-plugins\` folder next to your `.exe` for a portable setup.
3. Move the extracted `tc-call-main` folder inside it so the structure looks like:
   ```text
   plugins/
   └── tc-call-main/
       └── yt_dlp_plugins/
           └── extractor/
               └── tc_v2.py
   ```

### Python / `pip` (if installed in a Python environment)

```bash
pip install git+https://github.com/dtnpz/tc-call.git
```

---

## Usage & Verification

Run your normal command or script without changing anything.

To confirm the plugin is active, pass `-v` and look for `tc_v2` in the debug output:

```text
[debug] Extractor Plugins: tc_v2 (...)
```

---

## Update

- **Git install:**
  - Linux/macOS: `git -C ~/.config/yt-dlp/plugins/tc-call pull`
  - Windows: `git -C "$env:APPDATA\yt-dlp\plugins\tc-call" pull`
- **pip install:** `pip install --upgrade git+https://github.com/dtnpz/tc-call.git`
- **curl / PowerShell one-liner:** re-run the install command to overwrite `tc_v2.py`.

## Uninstall

- **Linux/macOS:** `rm -rf ~/.config/yt-dlp/plugins/tc-call`
- **Windows:** `Remove-Item -Recurse -Force "$env:APPDATA\yt-dlp\plugins\tc-call"`
- **pip:** `pip uninstall tc-call`

---

## What it does

- Overrides the built-in episode and series extractors under plugin name `tc_v2`.
- Tries legacy `__NEXT_DATA__` non-fatally first for backwards compatibility, then falls back to `application/ld+json` (`VideoObject`, `TVEpisode`, `TVSeries`) and OpenGraph metadata.
- Strips v2 trailing `| ...` title suffixes and falls back to episode `href` links on series pages when `videoList` is absent.
