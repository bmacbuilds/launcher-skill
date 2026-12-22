---
title: launcher today
ask: Comment on today's Product Hunt launches
description: >-
  Launcher Today. Each day, 10 of today's Product Hunt launches in your space, each with a three-sentence comment
  written in full and ready to paste, and the Launcher Today page: today's comments on top, what you posted, and the
  last 8 days. You open each launch and post the comment yourself; nothing is posted for you, and no comment ever
  asks for a vote. Use when the user says "today's Product Hunt comments", "comment on today's launches", "my
  Product Hunt round", "Launcher Today" or "done 1-10".
---

# launcher today

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/launcher-skill

Ten comments a day on launches that are live today is how a maker becomes known on Product Hunt before their own
launch: lead with something useful, and be welcoming to connect. This writes the day's ten, ready to paste, and keeps
the Launcher Today page. The person posts every comment themselves.

Read first: the **Brief** in `launcher/launch.md` (their space, their own launch and its date, and any offer they
named), the private `launcher/people.json` (opt-outs, and who they commented on lately), and
`launcher/today/history.json` (the last 8 days). In a chat where no file is kept, ask for the saved people file and
history before the round, so no opt-out is lost and no maker gets a second comment too soon.

**No Brief yet?** Ask, one message at a time and each as that message's only question: what space their product is
in; then whether there is one link they offer people in that space, or none.
Write both into the Brief, so tomorrow's round asks neither.

## 1. Find today's launches

Today means today in Pacific time: Product Hunt's day runs 12:01 AM to 11:59 PM Pacific. Comments close on older
launches, so only launches live today are used, and yesterday's only to fill the ten.

- **With Product Hunt's connector:** `get_product_leaderboard` for today; then `search_products` with
  `launched_within_days: 1` and their space's words (use 2 when yesterday's are needed to fill). For each candidate,
  `get_launch` (tagline, description, makers, and whether the first comment is a maker's), and `list_comments` (it
  takes the numeric launch id) for what has been said already.
- **Without it:** Product Hunt's own pages, with your app's web tools; say which pages you will read first. With
  no web tools either, ask them to paste today's launches (the leaderboard's text, or the launches they want to
  comment on) and write from what they paste: never a comment on a launch you have not read.

Write what you found to `launcher/today/candidates.json`, one launch each: `{product, tagline, link, launched
(YYYY-MM-DD, Pacific), makers: [{name, handle}], votes, comments, description, maker_commented_first, comments_open,
topics}`, every field as Product Hunt shows it, and the link exactly as the connector gives it. Then let the helper
choose, never by hand:

`python3 "<this command's folder>/today.py" pick launcher/today/candidates.json launcher/people.json --topics "<their space, comma separated>"`

It returns the ten in order, each with why, and every launch it skipped with why: their own launch, comments closed,
nothing to read, a maker who opted out, or makers they commented on in the last 14 days. Where code cannot run,
apply those same skips by hand and list each skipped launch with its reason.

## 2. Write each comment

- **Exactly three sentences.** The first names something real from the launch: a feature, a number on its page, or
  what the maker said in the first comment. The second adds what the other comments have not said. The third is a
  real question for the maker. "Congrats" at most once, and never as the whole first sentence.
- **Only what the launch shows.** Every feature, number and claim comes from the launch's own page or its comments
  as you read them. Never say the person used the product, and never claim how other launches did. A guess about
  how a launch works or who it is for becomes the question, never a statement: not "a shared puzzle for everyone
  each day gives people something to compare" when the page says only "a daily logic puzzle".
- **Never ask for anything.** No upvote, vote, support or follow, no "check out my launch", nothing about their own
  launch day.
- **Their offer, at most twice in ten.** Only where their Brief names an offer and the launch is about what the
  offer helps with: the third sentence, with its link in full and nothing added to it (a comment is public, so
  never a `?pid=`). Say what the offer is only in the words they used for it: if they gave only a link, call it
  nothing they did not (not a catalog, a library or a course). No offer named, no offer.
- **Under 800 characters**, counted with a line of code, never by eye.

## 3. Save the round, then show it

Write the ten as `launcher/today/items.json` (`{product, tagline, link, makers, votes, comments, text, offer}`) and
add them to the day:

`python3 "<this command's folder>/today.py" add launcher/today/items.json launcher/today/history.json --launch-name "<their launch>" --launch-date <YYYY-MM-DD>`

(the launch flags only when the Brief has both), then build the page:

`python3 "<this command's folder>/today.py" page launcher/today/history.json`

The message: the ten, numbered, each with the product and tagline, the makers with their @handles, the launch link,
the votes and comments when written, the comment in full, and "carries your offer" where it does. Then the page
(below). Its last line, and its only ask: *Open each, paste and post. Then say "done 1-10", or "done all but 4".*

## 4. "done"

On "done 1-10", "done all but 4", "done 1, 3 and 5": pass their words exactly to

`python3 "<this command's folder>/today.py" done "<their words>" launcher/today/history.json launcher/people.json`

then build the page again. Say what it printed, in its numbers: which items are posted, how many makers are new on
their launchers list as Connected, and how many were already on it. The four weeks of outreach take each of them from there (`/launcher-people`). Never mark
anything posted that they did not name.

## 5. The Launcher Today page

One page, today on top (to paste, then posted, newest first) and the last 8 days below, built by the helper from the
history and never written by hand. Each launch has a check box in its top right corner: a tap puts a green check on it
and does nothing else, the page keeps it in that browser, and it stays on that launch in the days below. A check is
only their own mark: it is never "posted", which only their "done" says, and a posted one is always checked.

| Where they are | The page |
|---|---|
| An app that can publish a page and update it by its link (Claude Code with artifacts, for one) | Publish `launcher/Launcher Today.html` with the title "Launcher Today", and keep its link in `launcher/today/page.txt`. Every later day and every "done" publishes to that same link. |
| An app that can run code but not publish pages | The file `launcher/Launcher Today.html`, with where it is, in the main page's words. |
| A chat with no code | Today's ten in the chat as the page would show them. Give `history.json` as a block to save, and ask for it back before tomorrow's round. |

**Where the files are, word for word.** When you name a file you made (the page, the history, the people
file), unless you know it is on their own computer, say exactly: "These are on a cloud computer, not on yours:
`<the folder>`. To keep them, download them if your app offers it, or copy the text: I can show any of them here in
full." If you cannot tell which computer it is, say "may not be on your computer" in place of "on a cloud computer,
not on yours". Never "These files are…" or any other wording of it. Say it the first time you make a file in a
conversation, and again when you hand the finished work over. In between, the file's name is enough.

**Every morning, on its own.** Where their app runs scheduled tasks, offer once to set one up: a daily task, before
noon Pacific, that asks for "today's Product Hunt comments". Set it up only on their yes. Weekends count: launches go
out every day.

## Never

- Never post, comment, upvote, follow or message for them. They open each launch and post it themselves.
- Never ask anyone for a vote, an upvote, support or a follow, in a comment or anywhere on the page.
- Never comment on their own launch, on a maker they commented on in the last 14 days, or on anyone who opted out.
- Never mark an item posted that they did not say they posted.
