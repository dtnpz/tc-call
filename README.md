# tc-call

Plugin that fixes `Unable to extract next.js data` on TC v2 pages.  
Once installed, your existing commands and scripts work automatically — no code changes needed.

## Install

Pick your platform and paste into a terminal:

### Windows (PowerShell)

```powershell
$p = "$env:APPDATA\yt-dlp\plugins\tc-call\yt_dlp_plugins\extractor"
New-Item -ItemType Directory -Force $p | Out-Null
Invoke-WebRequest "https://raw.githubusercontent.com/dtnpz/tc-call/main/yt_dlp_plugins/extractor/tc_v2.py" -OutFile "$p\tc_v2.py"
```

### Linux / macOS

```bash
mkdir -p ~/.config/yt-dlp/plugins/tc-call/yt_dlp_plugins/extractor && \
curl -fsSL https://raw.githubusercontent.com/dtnpz/tc-call/main/yt_dlp_plugins/extractor/tc_v2.py \
  -o ~/.config/yt-dlp/plugins/tc-call/yt_dlp_plugins/extractor/tc_v2.py
```

### Python (`pip`)

```bash
pip install git+https://github.com/dtnpz/tc-call.git
```

---

<details>
<summary><b>Other install options (Git / Manual ZIP)</b></summary>

**Git clone**
- **Windows:** `git clone https://github.com/dtnpz/tc-call.git "$env:APPDATA\yt-dlp\plugins\tc-call"`
- **Linux / macOS:** `git clone https://github.com/dtnpz/tc-call.git ~/.config/yt-dlp/plugins/tc-call`

**Manual ZIP (no terminal)**
1. Click **Code -> Download ZIP** and extract it.
2. Move the `tc-call-main` folder into `%APPDATA%\yt-dlp\plugins\` (Windows) or `~/.config/yt-dlp/plugins/` (Linux/macOS).
3. Final path should end with: `plugins/tc-call-main/yt_dlp_plugins/extractor/tc_v2.py`

</details>

<details>
<summary><b>Check if it's working</b></summary>

Run with `-v` and look for:

```text
[debug] Extractor Plugins: tc_v2 (...)
```

</details>

<details>
<summary><b>Update or Uninstall</b></summary>

**Update:** re-run the install command above (or `git pull` if cloned).

**Uninstall:**
- **Windows:** `Remove-Item -Recurse -Force "$env:APPDATA\yt-dlp\plugins\tc-call"`
- **Linux / macOS:** `rm -rf ~/.config/yt-dlp/plugins/tc-call`
- **pip:** `pip uninstall tc-call`

</details>
