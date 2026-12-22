---
title: launch kit
ask: Make my launch kit
description: >-
  Launch Kit. Writes everything a Product Hunt launch needs on the page and around it: the name, tagline, description
  and topics within Product Hunt's limits (each with its count), the first comment from the maker, the gallery in
  order with the product in use first at Product Hunt's sizes, a 45-second demo script, answers to the questions
  people will ask, the announcement email for people who signed up, and short teasers. Then checks the landing page
  on a phone, and with their Product Hunt connector keeps it all as a private draft on Product Hunt. Use when the
  user says "write my Product Hunt page", "tagline", "first comment", "launch kit", "demo script" or "check my
  landing page".
---

# launch kit

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/launcher-skill

Read the **Brief** in `launcher/launch.md` first. If there is none, write a short one with `/launcher-plan` before
anything here, with no word about the missing file: every line of the kit comes from the brief and their own
pages, never from invention.

If the **Brief** has no story yet ("What happened that made you build this?"), that is the only question you ask
before the kit. Then give them the page and the first comment (parts 1 and 2) in one reply, and nothing else in
it: it starts with the page, with no opening about their strengths, and has no part of your own (no
"positioning", no "strategy", no "status", no landing page copy). After the comment come three lines at most:
what you could not check; the other parts they can ask for (the gallery, the demo script, the likely questions,
the emails and teasers, and the landing page check); and the one question, the tagline to keep, asked in one line
without listing the taglines again. Write a part when they ask for it, or all of them when they ask for
everything, and never again a part they already have unless it changed. Then improve any part they point at. The
landing page address and anything else come one at a time after. Each part says where
its facts came from when it is not obvious.

Say nothing about tools, approvals or checks that did not run: do the check by hand and label it.

## 1. The Product Hunt page

Write each field, and show its count against its limit. With their Product Hunt connector, read the live limits
first (`get_launch_context`, its `composer_limits`); otherwise use `<this command's folder>/producthunt.json`:

| Field | Limit | What makes it good |
|---|---|---|
| **Name** | 40 characters | The product's own name. Nothing else in it. |
| **Tagline** | 60 characters | What it does, for whom, in plain words. No "revolutionary", no "AI-powered" unless that is the point. |
| **Description** | 500 characters | The problem in one line, what it does in two, the proof in one, and what it costs. |
| **Topics** | up to 3 | The three a buyer would browse, each one a name on Product Hunt's own topic list (with the connector, `get_launch_context` with `topic` finds it); a topic it cannot find is not used. Without the connector, name no topic as Product Hunt's: give two or three words to type into its topic box when they submit, from who buys it and what it does ("Topics: you choose up to 3 on Product Hunt's form. Try typing 'invoicing', 'freelancers' or 'time tracking'."). |
| **Categories** | up to 3 | The categories the launchers list came from, if they fit. |
| **Promo** (optional) | 25 characters, code 15 | An offer only for Product Hunt visitors, if they want one. |

**Their words only.** No adjective or selling word they did not use: not "simple", "easy", "powerful" or "just
$12" unless they said it. A field that reads thin is short of a fact, never of an adjective: leave it short.

**A short description is filled with one fact, asked for once.** When the tagline is chosen and the description
is still under about 300 of its 500 characters, that reply's one question asks for the fact it lacks most, in
the table's order: how it works ("What does someone do in it on a normal day?"), then the proof, then what it
costs. Put their answer in the description, in their words, and show it again with its count.

Give three taglines to choose from, each with its count. **Count before you show:** in Claude Code put the fields
in `page.json` (the three taglines as a list: `"tagline": ["...", "...", "..."]`), run
`python3 "<this command's folder>/limits.py" check page.json` and show its table; anywhere else, check by hand:
add up each word's letters, plus one for every space and every mark. A hand count can be off by one or two, and
by more in a long field, so show each as "about" ("about 50 of 60", never a bare "50/60"), say "checked by hand"
once, and keep the field under its limit by at least 3 characters (the name, a tagline) or 30 (the description).
A field over its limit is never shown as done.

## 2. The first comment

The heart of it is their story (the **Brief**'s "The story"); ask "What happened that made you build this?" only if
it is not there yet, and keep the answer in the Brief for the teasers and any video. Never leave a blank for it or
invent one.

The maker's first comment (Product Hunt allows 5,000 characters; it is posted and pinned at the top when the launch
goes live), in their own voice, at most about 150 words: who they are in one line, why they built it
(a real moment, theirs), what it does today and what it does not do yet, the one thing they want to hear from people,
and a thank-you. No vote ask, no "support us", no "please upvote". Every sentence is something they told you:
never a feeling, a motive or a thought they did not give ("I knew how frustrating that was", "I wanted it to be
affordable").

## 3. The gallery

The order to upload, each with what it shows and the caption: the product **in use** first, doing the one promise;
then the two or three moments that prove it; last, who made it. The sizes, from Product Hunt's "build your product
page" guide (`media` in producthunt.json, checked Dec 5, 2026): the logo 240×240 (a GIF plays only on hover, so its
first frame must work alone), gallery images 1270×760, three or more of them, and a video or a clickable demo by link
if they have one: it does not need to be polished.

## 4. The 45-second demo script

Shot by shot, with what is on screen and what is said: the problem in the first five seconds, the product doing the
promise by second twenty, the proof, and the one next step. Real screens only; never a feature that does not work.

## 5. Answers people will ask for

Ten likely questions with short, true answers from the brief: what it costs, what it does not do, how it differs
from what they use today, where the data goes, who it is for. A question the brief cannot answer is listed with
"you answer this one".

## 6. Around the launch

- **The page to hear on launch day:** one line and a sign-up on their landing page ("Get one email when we
  launch"), for the weeks before. Check it works on a phone. **Never on the gift:** if a page is also where the gift
  is given, the sign-up goes somewhere else, so the gift never comes with the launch date.
- **The announcement email,** only for people who signed up or asked to hear: what launched, why it matters to
  them, and the link to the launch. No vote ask.
- **The thank-you email,** the day after, for the same people: what happened in true numbers they choose to share,
  what they heard, and what comes next. No vote ask.
- **Both emails end the same way:** their real name, their postal address and a plain way to stop hearing from them.
  Take the name and address from `me` in `launcher/people.json`; with none there, ask for them once, as that
  message's question, and keep them in `me`. Never a placeholder such as "[your address]".
- **Teasers:** three short posts for the week before (X, LinkedIn), each one showing something real, and one for the
  day itself. Every fact in them is one the person gave: no date, number or story of your own. Anything a teaser says about other people (who the launchers are, what they do) says only what the
  launchers list verified.
- **A bundle** (several items under one launch): every claim names the item it is true of, checked against that
  item's own page; a claim true of one item is never written as if it were true of all.
- **Tracking links:** one link per channel to the landing page, so they can see where visits came from. In Claude
  Code: `python3 "<this command's folder>/limits.py" link URL CHANNEL`; anywhere else, add
  `?utm_source=CHANNEL&utm_medium=launch` yourself.

## 7. The pages people land on, on a phone

Read each page people will land on (the one the launch links to, a gift page; ask before you read each), name who
it is for, and report on each, as fine or to fix: does the first screen say what it is and for whom, is there one
clear next step, does it load and read well on a phone, does it match the promise made to that audience. Three
fixes at most per page, the biggest first. The launch-day sign-up stays off the gift page.

**A gift that is content** (a video, a page, a guide): write its outline, and for a video its script, shot by shot
like the demo, from the brief and their story only. The plan schedules recording and building it.

## 8. On Product Hunt, as a private draft (with their Product Hunt connector)

When the fields fit and they say yes, keep the page on Product Hunt as a private draft, so launch day is one click.

**Already on Product Hunt?** Look first with `list_my_launches`. If their launch is already a draft or scheduled,
read it with `get_launch`, show each field as it is now beside the new one, and change only what they choose, with
`update_launch` (a submitted launch shows Product Hunt's preview first, and waits for their yes). Only with no
launch yet:

1. `start_launch` with their product's link and the finished fields (the first comment as `commentBody`). It makes a
   private draft and never schedules or lists anything; asked again for the same link, it resumes that draft.
2. The logo and gallery: `prepare_launch_asset` for each image, then attach them in order with `update_launch`.
3. `get_launch`: show its assessment of what still needs a change, apart from what is only a suggestion, and ask
   any question in it for them to answer; never answer one for them.

The date, the submission, a hunter, makers, programs, contests, shoutouts and investor answers each wait for their
yes to Product Hunt's own preview of that one change (the rule in Launcher's main skill), and only then is it made.

## 9. Keep it

Write the finished fields, the first comment, the gallery order and the script into the **Product Hunt page** section
of `launcher/launch.md`, and each choice they make into **Decisions**.

## Never

- Never ask for, or write, a vote, an upvote or a "support us" line anywhere in the kit.
- Never claim a user, a number, an award or a quote they have not given you.
- Never show a field as finished when it is over its limit.
