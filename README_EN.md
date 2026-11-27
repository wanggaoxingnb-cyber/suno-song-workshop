# Suno Song Workshop

**A beginner-friendly guide for making your first song with AI. No music theory, coding, or prompt-engineering experience required.**

Suno Song Workshop is an [Agent Skill](https://agentskills.io/) that helps an AI assistant guide you through [Suno](https://suno.com/create): choose an idea, prepare lyrics or instrumental music, describe the sound, generate, revise, and download or share.

[中文说明](README.md) · [Try the prompt helper](https://wanggaoxingnb-cyber.github.io/suno-song-workshop/playground/) · [Read the Skill](SKILL.md) · [Issues](https://github.com/wanggaoxingnb-cyber/suno-song-workshop/issues)

## Two ways to try it

### No installation

[Open the prompt helper online](https://wanggaoxingnb-cyber.github.io/suno-song-workshop/playground/), or download [`playground/index.html`](playground/index.html) and open it locally. Choose a theme and a sound, then copy the generated text into Suno.

The helper only creates text prompts. It does **not** generate audio, require an API key, make network requests, or collect your input.

You can also copy [`SKILL.md`](SKILL.md) into an AI assistant and say:

> Follow this guide and help me make a birthday song in Suno. I am a complete beginner.

### Install for Claude Code

Review the public source, then run:

```bash
git clone https://github.com/wanggaoxingnb-cyber/suno-song-workshop.git
```

```bash
mkdir -p ~/.claude/skills && cp -R suno-song-workshop ~/.claude/skills/
```

Start a new Claude Code session and try:

```text
/suno-song-workshop
```

For other Agents that support the Agent Skills format, install the complete directory using the client's own documentation. Discovery and invocation vary by client.

## What it covers

- Simple mode for a first experiment, or Custom mode for more control.
- AI-assisted lyrics, your own lyrics, or instrumental music.
- A plain-language style formula: language, voice, genre, mood, tempo, and instruments.
- Candidate selection and one-change-at-a-time revisions.
- Practical fixes for rushed or unclear Mandarin vocals.
- Sharing, downloading, and a separate rights check before public or commercial use.

## Important boundaries

This is not an official Suno product, plugin, or API integration. It does not log in, purchase a subscription, publish music, or promise a particular musical result.

Suno features and usage terms change. Consult the current official rules before public distribution, monetization, or commercial use.

## Contribute

Useful contributions include client-specific installation checks, accessible examples, updated UI guidance, and reproducible issue reports. See [CONTRIBUTING.md](CONTRIBUTING.md). Do not submit credentials or other people's private lyrics.

If the guide helped you make your first song, a Star or an Issue describing your experience is welcome.

Author: 王高兴 · [MIT License](LICENSE)
