# Agent Auto-Install Checklist (`INSTALL_FOR_AGENT.md`)

[English](INSTALL_FOR_AGENT.md) | [简体中文](INSTALL_FOR_AGENT.zh-CN.md)

This guide is designed so a user can copy **one prompt** below and paste it directly into their coding agent (such as **Antigravity**) to replicate the local setup automatically, then finish only the 3 human-only login/pairing steps.

---

## One-Click Copy Prompt (Send to Your Agent)

```text
Please set up the tri-agent-workflow system for me by following https://github.com/EdwardGlobal/tri-agent-workflow/blob/main/INSTALL_FOR_AGENT.md:
1. Clone https://github.com/EdwardGlobal/tri-agent-workflow.git into my local projects folder (ask me only if the target path is unclear).
2. Execute all automated local steps in INSTALL_FOR_AGENT.md: install/check prerequisites, set up the shared team-dispatch skill and roster.json, create a dedicated Muse-Bridge folder, append the global GEMINI.md snippet without overwriting my existing rules, and run scripts/doctor.py + tests/test_doctor.py.
3. Do NOT guess credentials or bypass logins. When done with local setup, give me a short checklist of the remaining manual steps (Codex Desktop login, Powertools toggle, Tailscale/MuseLink pairing, and Muse onboarding prompt).
```

---

## Automated Execution Steps (For the Agent)

Execute the steps below in order. Preserve all existing user files and rules; never overwrite unrelated configs.

### Step 1: Clone & Inspect Environment
1. Clone `https://github.com/EdwardGlobal/tri-agent-workflow.git` into the user's chosen workspace directory (e.g., `~/Projects/tri-agent-workflow` or `D:\Projects\tri-agent-workflow`).
2. Check Python (`>= 3.10`) and Node.js (`>= 20`, needed by `agy-fast`). If Node.js `< 20` or missing, warn the user clearly before continuing.

### Step 2: Create Dedicated `Muse-Bridge` Folder
1. Create a dedicated bridge folder **separate** from any scheduled feed/topic folders (e.g., `~/Muse-Bridge` or `D:\Muse-Bridge`).
2. Copy `muse-bridge/README.md` into `<BRIDGE_DIR>/README.md` and `muse-bridge/ONBOARDING-PROMPT.md` into `<BRIDGE_DIR>/ONBOARDING-PROMPT.md` (with `<YOUR_MUSE_BRIDGE_DIR>` replaced by the actual `<BRIDGE_DIR>` path).

### Step 3: Configure `team-dispatch` Skill & `roster.json`
1. Copy `team-dispatch/roster.example.json` to `team-dispatch/roster.json`.
2. Replace `<YOUR_MUSE_BRIDGE_DIR>` in `team-dispatch/roster.json` with the actual `<BRIDGE_DIR>` path (use forward slashes or properly escaped JSON backslashes).
3. Install `team-dispatch/` into the user's shared personal skill directory:
   - Antigravity personal skills: `~/.gemini/antigravity/skills/team-dispatch` (or the user's active Antigravity skills root).
   - If Codex CLI/Desktop skills directory (`~/.agents/skills/`) exists on the machine, create a directory junction / symlink from `~/.agents/skills/team-dispatch` to the installed `team-dispatch` folder so both agents share the exact same `SKILL.md` and `roster.json`.

### Step 4: Append Global Routing Snippet (Non-Destructive)
1. Locate `~/.gemini/GEMINI.md` (create it if missing).
2. If `team-dispatch` is not already referenced in `~/.gemini/GEMINI.md`, **append** the snippet from `snippets/GEMINI.example.md` at the end. Never overwrite existing user rules.

### Step 5: Install Glue Plugins (Where Scriptable)
1. **agy-fast**: If `node >= 20` is available and `agy-fast` is not yet installed, run `npx -y agy-fast install` (or follow [agy-fast Quick Start](https://github.com/INK-Q/agy-fast#quick-start)).
2. **Agy Powertools**: If not yet installed, follow [Agy Powertools Agent Install Guide](https://github.com/WhiteBr1ck/agy-powertools/blob/main/docs/INSTALL_AGENT.md) to install it for Antigravity.

### Step 6: Run Local Verification
Run both checks inside the cloned `tri-agent-workflow` directory:
```bash
python -m unittest discover -s tests -v
python scripts/doctor.py --roster team-dispatch/roster.json --bridge-dir "<BRIDGE_DIR>"
```
Confirm `tests` pass and `doctor.py` exits `0` (`PASS` on Python, templates, `roster.json`, and `bridge-dir`).

---

## Mandatory Human Handoff Checklist (Stop & Present to User)

After Step 6 passes, stop and present these **3 manual steps** that require the user's own accounts and GUI clicks:

1. **Codex Desktop & Powertools Toggle**:
   - Ensure **Codex Desktop** is installed and signed in with your OpenAI account.
   - Restart **Antigravity**, open **Powertools → Settings → Advanced**, enable external subagents, and set default ceiling to `codex::gpt-6.2-sol` (`medium`).
2. **Tailscale & MuseLink Pairing**:
   - Install and sign into [Tailscale](https://tailscale.com/download).
   - Install [MuseLink](https://github.com/Aenvo/MuseLink/releases/latest), grant read/write access to `<BRIDGE_DIR>`, save device name, and generate a pairing token.
3. **Install Chrome Extension & Connect Cloud Muse Agent**:
   - Manually install the **Muse for Chrome** extension in your Chrome browser and sign into your Muse account.
   - Copy the prepared `<BRIDGE_DIR>/ONBOARDING-PROMPT.md` to **Muse Agent**, paste the MuseLink token into the security card it returns, and confirm it replies `"Muse-Bridge connected, protocol confirmed."`
4. **Final Smoke Test**:
   - Open a new Antigravity session and ask it to run a `read-only` check via `codex::gpt-6.2-sol` to confirm the Codex link works.
