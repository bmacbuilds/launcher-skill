# Launcher

**Your Product Hunt launch team, weeks before launch day: the launchers to know, the plan and the page, each on your yes.** Free and open source, for Claude and ChatGPT. Version 0.7.6.

No sign-up, no install and nothing sent to us.

`/launcher` is the whole skill, so you don't need to remember the commands. Each command also works on its own, and
any AI can read a command's own instructions from its link.

<!-- directory:start (written by scripts/sync.py) -->
| What it does | Ask for | Command | Its instructions |
| --- | --- | --- | --- |
| **Launchers list** | Find launchers to connect with | `/launcher-people` | [people](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/launcher-people/SKILL.md) |
| **Launcher today** | Comment on today's Product Hunt launches | `/launcher-today` | [today](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/launcher-today/SKILL.md) |
| **Launch plan** | Plan my launch | `/launcher-plan` | [plan](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/launcher-plan/SKILL.md) |
| **Launch kit** | Make my launch kit | `/launcher-kit` | [kit](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/launcher-kit/SKILL.md) |
<!-- directory:end -->

## Connect Product Hunt

Launcher works best with Product Hunt's own connector: it finds the makers who launched in your space, and the links
they published, in seconds. It is free and there is no key. Reading launches, makers and leaderboards needs no
Product Hunt sign-in; keeping your own launch as a draft on Product Hunt asks you to sign in there the first time.

| Your app | How |
| --- | --- |
| **Claude** (web, desktop, phone) | [Add to Claude](https://claude.com/marketplace/connectors/product-hunt), select **Connect**, and approve on Product Hunt. Or **Customize → Connectors → Add → Custom → Web**, name it Product Hunt, and paste `https://mcp.producthunt.com/mcp`. |
| **Claude Code** | `claude mcp add --transport http --scope user producthunt https://mcp.producthunt.com/mcp`, then start Claude Code again, type `/mcp`, choose **producthunt** and **Authenticate**. |
| **ChatGPT** | [Add to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6af3cf4a66f88191a85850f12e044517), select **Install plugin**, and approve. |
| **Other apps** (Cursor, Codex, Gemini CLI, VS Code and more) | Add the server `https://mcp.producthunt.com/mcp`; Product Hunt's steps for each app are at https://www.producthunt.com/mcp. |

Without it, your plan and your page are the same. For launchers and today's comments, Launcher tries the same
public Product Hunt pages with your AI app's web tools. Where they will not open, it asks you for one launch link
or a screenshot of Product Hunt's front page, and works from that.

## Install, update and remove

You don't need any of this to start: the link is enough. Install Launcher to have `/launcher` ready in Claude
Code, or keep it in the Claude app.

<details>
<summary><b>Claude Code plugin</b></summary>

Type these two lines in Claude Code:

```text
/plugin marketplace add bmacbuilds/launcher-skill
/plugin install launcher@launcher-skill
```

Then type `/launcher`. If another skill already uses that name, type `/launcher:launcher` instead.

**Update:** `claude plugin update launcher@launcher-skill`. **Remove:**
`claude plugin uninstall launcher@launcher-skill`. Nothing you made with it is ever touched.

</details>

<details>
<summary><b>Install script (Mac, Linux, Windows)</b></summary>

**Mac or Linux.** Paste this into Terminal:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/install.sh | bash
```

**Windows.** Paste this into PowerShell:

```powershell
irm https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/install.ps1 -OutFile "$env:TEMP\launcher-install.ps1"; powershell -ExecutionPolicy Bypass -File "$env:TEMP\launcher-install.ps1"
```

You can read the [Mac and Linux installer](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/install.sh) or the
[Windows installer](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/install.ps1) first. Each adds Launcher's own folders to
your Claude Code skills and changes nothing else, and never replaces a skill that is not Launcher without asking you.

Then open Claude Code and type `/launcher`.

**Update** to this version, 0.7.6 (Mac or Linux):

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/install.sh | bash -s -- --update
```

On Windows, add ` -Update` to the end of the Windows install line.

**Another skill already uses `/launcher`?** Install Launcher as `/bmac-launcher` instead:

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/install.sh | bash -s -- --name bmac-launcher
```

On Windows, add ` -Name bmac-launcher` to the end of the Windows install line.

**Remove it.** Nothing you made with it is ever touched.

```bash
curl -fsSL https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/uninstall.sh | bash
```

On Windows, run [uninstall.ps1](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/uninstall.ps1) the same way as the installer.

</details>

<details>
<summary><b>Copy the folders</b></summary>

```bash
git clone https://github.com/bmacbuilds/launcher-skill.git
mkdir -p ~/.claude/skills && cp -R launcher-skill/launcher launcher-skill/launcher-* ~/.claude/skills/
```

To use it in one project only, copy the same folders into that project's `.claude/skills/` folder instead.

**Update:** copy them again from the newest release. **Remove:** delete the `launcher` folders.

</details>

<details>
<summary><b>Keep it in the Claude app</b></summary>

Claude can't save a skill to your account from a chat, so you add it yourself, once:

1. Download [launcher.zip](https://github.com/bmacbuilds/launcher-skill/releases/download/v0.7.6/launcher.zip).
2. In Claude, open **Customize → Skills → Upload** and choose that file.

To update it, download the newest launcher.zip and upload it again. To remove it, delete it in Claude's skill
settings.

</details>

<details>
<summary><b>Keep it in ChatGPT</b></summary>

On a ChatGPT Business, Enterprise, Healthcare or Edu plan, ChatGPT takes the same launcher.zip: open **Plugins**, the
**Skills** tab, then **Add → Upload from your computer**, and choose the file. ChatGPT checks it first; most skills
are ready right away. OpenAI does not offer skill uploads on Free, Plus or Pro yet ([OpenAI's page](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)): there,
paste this page's link into a new chat whenever you want Launcher.

</details>

## The rules it follows

- It never asks anyone for a vote, an upvote or a comment, and it says no when asked. A gift is never tied to one.
- Nothing is sent, posted, followed or submitted without your yes to that exact one.
- It emails only addresses people published themselves, never a guessed one, and keeps every opt-out for good.
- It never builds an X handle or a LinkedIn page from a name: a profile is shown only once a page proves it is theirs.
- It never invents a number, a user, a quote or a result.
- It asks before it installs anything, and says what and where.
- It stops only what it started.
- You create every account and key. It never types a password or a card.

## What it runs, sends and fetches

- **Runs:** in Claude Code, your AI runs commands on the computer it works on, and uses the small Python 3 helper that
  comes with the skill (three small helpers: they count your Product Hunt fields against their limits, date your
  four weeks, and turn your launchers list into a spreadsheet with who is due today). In a chat app it only writes text
  and files.
- **Sends:** nothing to us. Launcher has no server, no account, no analytics and no tracking. What you type goes only
  to the AI app you use, as it always does.
- **Fetches:** when you start it from the link, your AI app opens this repository's files on GitHub. With your yes,
  your AI reads public pages (Product Hunt launches and profiles, the pages people publish) with its own web tools,
  or through Product Hunt's connector when you have connected it. The
  install script downloads the release from GitHub. The skill's own helper script makes no network requests.

## Free and open source

Built by **[Brian MacDonald](https://github.com/bmacbuilds)**. [MIT license](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/LICENSE) · [Third-party notices](https://github.com/bmacbuilds/launcher-skill/blob/v0.7.6/NOTICE)

Launcher is free. Any usage limits or plan requirements are those of the AI app you use. This project is not
affiliated with Anthropic or OpenAI; Claude and ChatGPT are trademarks of their owners.
