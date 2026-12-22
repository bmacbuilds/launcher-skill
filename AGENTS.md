# Launcher

**Your Product Hunt launch team, weeks before launch day: the launchers to know, the plan and the page, each on your yes.** Free and open source, for Claude and ChatGPT. Version 0.7.6.

## Use it right here

Paste this link into Claude or ChatGPT, then pick one, or say what you want in your own words:

1. **Plan my Product Hunt launch.**
2. **Write my Product Hunt page.**
3. **Find Product Hunt launchers to connect with.** It needs Product Hunt's connector, or one launch link you paste.
4. **Comment on today's Product Hunt launches.** It needs the connector, or a launch link or a screenshot of today's Product Hunt front page.
5. **Show me what Launcher can do.**

It works best with Product Hunt's own connector (free, no key): `https://mcp.producthunt.com/mcp`.
[How to connect it](MORE.md#connect-product-hunt).

Launcher's instructions are one plain text file, if you want to read them first:
https://raw.githubusercontent.com/bmacbuilds/launcher-skill/v0.7.6/launcher/SKILL.md

No sign-up, no install and nothing sent to us.

**Developers:** install it in Claude Code to have `/launcher` ready.
[Install, update and remove](MORE.md#install-update-and-remove).

**In a checkout of this repository**, the skill's files are `launcher/SKILL.md` and
`launcher/commands/<name>/COMMAND.md`. Launcher writes what it makes in a new folder outside this repository,
never inside it, and says where it is.
