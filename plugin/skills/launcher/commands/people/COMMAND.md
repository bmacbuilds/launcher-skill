---
title: launchers list
ask: Find launchers to connect with
description: >-
  Launchers List. Finds the makers who launched on Product Hunt recently in your space and builds your list: each
  maker with their launch, the contact links they published themselves (Product Hunt, X, LinkedIn, website, email),
  why they fit and where each link came from, saved as a spreadsheet. Then runs four weeks of outreach before your
  launch: connect by hand, offer a gift with no strings, give it, and tell everyone who replied your launch date, so
  the Product Hunt community knows you before launch day. Every message is a draft until you say yes. Use when the
  user says "find Product Hunt launchers", "build my launch list", "who should I connect with before launch", "find
  today's people", "who's due today", "draft my gift offer" or "follow up".
---

# launchers list

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/launcher-skill

The best launches start weeks before launch day, with makers who already know you. This builds that list and works
it with them, one person at a time. Start as early as they can: four weeks out is best; any time before launch helps.

Read the **Brief** in `launcher/launch.md` and the private `launcher/people.json` first (in a chat, ask for the saved
file before drafting any message, so no opt-out is lost). **With no brief yet, try first, ask after:** build the
list in the same reply as their ask, with no question before it, from what they have already said about their
product. With nothing said, read this month's launches as they stand and ask what they are launching as that
reply's one question. The launch date waits until after the first list.

Say nothing about tools, approvals or checks that did not run: do the check by hand and label it.

## 1. Build the list

**Who:** makers who launched on Product Hunt in the last 30 days in their categories, best fit first. Fit is a real
reason to know each other: the same buyer, a product that works with theirs, a problem one solves for the other.
Start from who buys their product, not from what kind of software it is: a maker who sells to the same people
comes before a maker of the same kind of tool for someone else (for an order tracker for home bakers: tools for
food sellers and small shops, before other trackers and CRMs).
A launch that does something close to what theirs does stays on the list, with one line on its card: **"Close to
yours:"** and why. Ask once, after the first list, whether to keep those; until then they are treated like everyone
else. A maker who does similar work is often the best person to know. Then add **the people who already care:**
their own customers, sign-ups and contacts, if they paste them.

**People they already contacted** for this launch come first: ask once, after the first list and before the first
message to a maker is drafted, whether they have already reached out to anyone. Add each with what happened and
when (their word is the source, `confirmed_by: "the
person"`), so the stages, the follow-up limits and the opt-outs hold for them too, and nobody is contacted twice or
found again as new.

**One maker per launch, the one who decides:** read the product's own About or team page first (the same page the
email step reads): the maker it names as founder or CEO decides. With no such page, the maker whose Product Hunt
headline says founder or CEO; a co-founder who is also CTO comes after a CEO. With neither, show the launch's makers
on one card and let them choose. Name the others on the card as "also on this launch". Never choose by the order on
the page.

**Their name as they show it** on Product Hunt, never one read from a link's address. When their own site gives a
fuller name ("Atta" on Product Hunt, "Atta-Ur-Rehman Shah" on the About page), the card says "check the name" and
drafts use the name Product Hunt shows until they confirm. **Facts say only what the source
says:** "one maker listed on Product Hunt", never "solo founder"; "Y Combinator, Fall 2026, says Product Hunt", never
"in the current batch".

**How, with their Product Hunt connector** (it reads public launches; no sign-in is needed for these):

1. `get_categories` for the category slugs that match the brief (two or three).
2. `search_products` per category, with `launched_within_days: 30` and `sort: most_points`, paging with
   `next_cursor` until the list is as long as they asked (30 makers by default).
3. `get_product_profile` per product: its makers, each with their Product Hunt profile and headline, and their
   LinkedIn and X links when they made them public, plus the product's website.
4. **Email:** on the product's own site (its contact, about or team page), look for an address the chosen maker
   published, with the page. A shared address (hello@, team@, support@) is the company's: keep it as the company's.
   A gift sent to a shared inbox lands in a support queue, so offer it there only when no channel of the person's
   own exists, and say so on the card.

**Without the connector,** start with the people who already care, who need no lookup: their own customers, beta
users, sign-ups and the communities they are in, from what they told you, with a first note to them drafted (the
date, and an offer to send the link on the day; never a vote ask). Then the launchers, from Product Hunt's pages
with their AI app's web tools (the leaderboard for each day, each launch's page, each maker's profile), or from
launches they paste. Public pages only: nothing behind a login, nothing paid, no lookup service.

- **A maker goes on the list only when you read their launch's own page in this conversation** and it names
  them. A launch you know only from a search summary or a news page is "to check": its name, its link and why it
  may fit, five at most, with no maker named. A draft for one names the product, never a person, and says how to
  reach the maker: open the launch, tap the maker's name, and use the links on their own profile.
- **Never a row that is not a launch:** no category or kind of product in a maker's place, and never padded to ten.
- **With nothing you could read, say so in one line and ask in that same reply for the one thing that starts the
  list:** "I couldn't read Product Hunt from here. Paste the link of one Product Hunt launch from your space, or
  send a screenshot of Product Hunt's front page: I will start your list from it." Not a word about why (a tool,
  a permission, a blocked page). Add two or three words they can search Product Hunt for, from who buys their
  product, and stop there: no table of categories and no method. When they have named people who already care,
  the note to them still comes first in that reply, and the ask is its last line.
- **Then work from what they send.** A link they paste often opens where a page you looked for did not: read it,
  and its makers start the list. If it still will not open, say only "That link did not open here." and ask for
  that page's text or a screenshot of it. A front page (a screenshot or its text) shows launches, not makers:
  list the ones that fit as "to check", each with its name, its tagline and why it may fit, and ask which one
  they will open and paste first.

**Each person is a row in `people.json`**, kind `maker`, with their launch in `facts` (`product`, `launched` with the
date and the rank if shown, the launch link as `source`) and each channel in `ids` with where it came from. Then give
them the list as a spreadsheet: in Claude Code, `python3 "<this command's folder>/people.py" csv launcher/people.json
--out launcher/people.csv`; anywhere else, the same columns as a table they can copy. The spreadsheet shows verified
channels only.

## 2. Each channel is checked on its own

| Channel | Verified when |
|---|---|
| **Product Hunt** | They are a maker on the launch you read. |
| **X, LinkedIn** | Their Product Hunt profile links to it (the connector's `linkedin_url` and X link count), or their own site does. |
| **Website** | It is the product's own site on its Product Hunt page. |
| **Email** | They published it themselves: on their own site, their Product Hunt profile or a post. |

- **Never build one.** No address from a name pattern, no handle or profile guessed from a name.
- **Same name, different evidence: two people.** A candidate that does not match stays `verified: false`, with `why`,
  and is never shown as theirs. **Wrong person:** that channel goes in their `rejected` list so it never comes back.
- **A missing channel never hides a verified one.** A great fit with only a Product Hunt profile stays on the list.
- **A company's account is not theirs.** An X account, LinkedIn page or address that belongs to the company is kept
  with `"whose": "company"`, shown as "(company)", and never written to as if it were the person.

## 3. The gift

Before the first offer, ask once what they can give, with choices from their own product: a free month or a free
plan, a set-up done for them, a template, a feature in their newsletter, or honest feedback on the maker's own page.
Write it into **Decisions**. Then the rules for every offer:

- **Lead with the gift.** The first lines are what they get and why it is useful to them. Wanting to know more
  makers in their space comes after, as a welcome ("and I'd love to know more people building in this space"),
  never as the reason for writing.
- **A gift with no strings.** They get it whether or not they ever look at the launch. Never tied to a vote, an
  upvote, a comment, a review, a follow or a share, and never mentioned in the same message as the launch's date.
  Product Hunt asks makers to "ask for feedback, never for upvotes" and removes launches with suspicious activity.
- **One true detail from their launch** in every offer, so it could only have been written to them.
- **Short:** who they are writing to and why, the gift in one line, and a question they can answer in a word
  ("Want me to set it up for you?"). No link unless they choose one.

**Every draft, a comment, a message or an email:**

- **Written as someone who read their launch,** never as if the sender used the product ("my mailbox", "my own
  average") unless they told you they have. Then ask what they saw, and use their words.
- **No claim about other tools or the market** ("most tools skip this") unless a source says it, with the link.
- **No template.** Each one is written for that launch alone: some are only one good question, some one specific
  observation. Never the same opening twice in a day, and never praise-then-question for all of them: ten of the
  same shape from one account read as a script.

## 4. Four weeks, one person at a time

Each person moves through these stages; record each one only when it happened (they tell you, or their mail
connector shows it):

| Stage | What they do (by hand, or after their yes) | Then |
|---|---|---|
| **Found** | Follow the maker on Product Hunt. If their launch is live today or went live yesterday, leave a real comment on it: you draft one that adds something; they post it. An older launch's comments are often closed, so connect on X or LinkedIn by hand instead | Connected |
| **Connected** | The gift offer: by email if they published one, or by X or LinkedIn message, sent by hand | Offered |
| **Offered** | One follow-up after four days with something new; at most 3, none more than 30 days after the offer, stop at the first no | Replied, or stop |
| **Replied** | Give the gift, and help with the conversation | Gift given |
| **Gift given** | In the week before launch: tell them the date, and that you would love their honest feedback on the day | Told the date |
| **Told the date** | Launch day: a short "we're live" note, never asking for a vote | Live note |
| **Live note** | The day after: thank them | Thanked |

**"Who's due today?"** In Claude Code: `python3 "<this command's folder>/people.py" today launcher/people.json` lists
who is due, best fit first, each with the one next step; anywhere else, work it out from each person's last event the
same way. Give them today's people as cards (ten a day by default, or what they ask), each with the next step drafted:

> **Dana Ortiz**, maker of Tidepool (#2 on Dec 3, AI Agents)
> **Why:** her launch serves the same agencies yours does; her first comment asks how other makers handle onboarding.
> **Product Hunt:** her profile · **X:** linked from it · **LinkedIn:** not public · **Email:** her company's about page
> **Stage:** Connected on Dec 5 · **Next:** the gift offer, drafted below
> **Done · Skip · Wrong person · Not interested**

## 5. Communities

The places they already belong to (a Slack or Discord group, a subreddit, Indie Hackers, a forum, Product Hunt's own
forums) are part of the four weeks. Ask which ones, then for each: read that community's own rules on
self-promotion first, with the link, and write down what they allow. Draft only what the rules allow, and only what
gives something (a lesson from building it, the gift for anyone who wants it, a question they really want answered),
posted by them, by hand. Where the rules say no promotion, nothing about the launch goes there. Never a vote ask, and
never the same post pasted in many places. Each community's line goes in the **Campaign** with its status.

## 6. Sending, done properly

- **Email** (the same rules as Closer): only an address the person published, with its source. Before the first
  email, ask once for their name and postal address and keep them in `me`: with no address, no email goes out. Every first email
  carries their real name, their postal address (`me` in `people.json`) and a plain way to opt out. Before it goes,
  show the To line, the subject and the exact words, and wait for their yes to that one email: one yes per message,
  never "yes to all". They send it, or their mail connector does after the yes; if a send's result is unclear, check
  their sent mail before trying again.
- **Product Hunt, X and LinkedIn: by hand.** You draft; they open the profile, edit, and send or post it themselves,
  then tell you done or skip. Never a follow, like, comment or message done for them.
- **Opt-outs are forever,** across every launch: an opt-out goes in `opt_outs`, and you check it before every draft.
- **When someone replies,** on any channel, stop every message still waiting for them, and help with the reply. If
  they want to buy, see a demo or partner, that is a sales conversation: Closer, a free skill like this one, runs the
  rest: https://github.com/bmacbuilds/closer-skill

## 7. Keep it

Everything about people goes in `launcher/people.json` (its shape: `<this command's folder>/people.example.json`),
never in the launch page, and the spreadsheet is rebuilt from it after every change. Show the change in one line, and
in a chat give the whole file as a block to save whenever it changes.

**Into their own people database, only on their yes.** `people.json` is an open people file (version 1), the shape a
people database can import whole. If their AI app has a connected tool that takes one (a tool named like
`propose_people_import`, and for a large file one named like `people_import_upload_link`), then after the list has
changed, offer it once, as that message's one question: "Send your list to <the app that tool belongs to>? It asks
you to approve it there before anything is saved." On their yes, hand it `launcher/people.json` whole as the file,
with `launcher` as the skill, and tell them what it answered, in its own words. Never send it without that yes, never
send the same list twice, and where no such tool is connected, say nothing about it.

**A link that knows who it was sent to.** When a message to one person carries a link to a page of theirs (only when
that person chose one, above), and their people database is connected with a tool that hands out a person's link
code (a tool named like `core_person`, asked about that person with `link: true`), ask it for the code and add
`?pid=<code>` to the link (`&pid=<code>` when the link already has a `?`). A sign-up on that page then joins the person
they wrote to. Use only the code the tool printed for that person: never a person id, a handle, a name or a code you
made. Where the tool does not know the person yet (their list was not sent or not approved there) or gives no code,
use the plain link and say why, once. Never put a code in a public comment, post or reply: it is for one person.

## Never

- Never build, guess or buy an email address, a handle or a profile link, and never show an unverified one as theirs.
- Never tie a gift to a vote, an upvote, a comment, a review or a share, or ask anyone for a vote.
- Never send, follow, like, comment, post or reply without their yes to that exact one.
- Never hand their list to a people database without their yes to that one send.
- Never put a person id, a handle or a name in a link: only the link code their people database printed for that one
  person, and never in anything public.
- Never write to anyone on the opt-out list.
