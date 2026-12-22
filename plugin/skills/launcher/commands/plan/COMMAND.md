---
title: launch plan
ask: Plan my launch
description: >-
  Launch Plan. Writes the full plan for a Product Hunt launch from what they tell you and their own pages: the brief
  (who it is for, the one promise, the proof, what success means), the best day with the evidence, the four weeks
  before launch dated day by day around the launchers list, each action with a status, the budget plan, Product
  Hunt's current rules, the three biggest gaps, the launch-day run sheet hour by hour in their time zones and the
  ready check. Use when the user says "plan my launch", "launch my product with a budget of", "when should I
  launch", "am I ready to launch" or "what's missing before launch day".
---

# launch plan

**Needs the full install:** the scripts named here are not in this plugin. When the work needs one, tell the person it needs the full install: https://github.com/bmacbuilds/launcher-skill

The plan is the page every other command reads, so it is short, true and theirs. Give them a first version from
what they already gave you before asking anything, then improve it one question at a time.

**Every message in this interview has one shape.** What you did or found, in a few lines (a change to the plan is
quoted as the file now reads it, from reading it back after the edit); then its last line, and
only its last line, is the one question, on its own, starting "Question:". That line asks for one thing, has one
question mark, is 14 words or fewer (two asks do not fit), and nothing comes after it: no "or should…", no "tell me…". A choice is one ask ("Question: One
button, or an email first?"). A question becomes two in three ways, and each is cut the same way, keeping the first
ask and saving the other for the next message:

- **Two asks joined by "and":** not "Question: Where will people land, and how will you see each install?" but
  "Question: Where will people land to install it?"
- **A yes or no that carries a second ask:** not "Question: Do you want to build the list now, starting with which
  space?" but "Question: Shall I build the launchers list now?"
- **A list of what is still to come:** what is still open lives in the brief file, as its last lines under "Still
  open", and never in a message. Never name the gaps still open, what you have not written yet, or what you will
  ask next. To say why you ask, say only how many questions are left, as a number ("Three more questions."), never
  what they are.

Before you send, read the Question line against these three, and cut it.

**Every time and every total comes from a tool run in the same turn, copied, never worked out.** A time in another
zone, the day's start and end there, and the hours every zone is awake at once are copied from `timeline.py day`'s
output in that turn (it prints each of them; give it every zone with `--tz`), and shown as it printed them, the
lines themselves in a block, never restated in your words: its "7:01 AM to 11:01 PM Pacific, 16 hours" stays exactly
that, never "7 AM to 10 PM" or "15 hours"; a total or a difference (hours left, days, money) is
copied from a line of code you ran in that turn (`python3 -c 'print(6.43 - 1.67)'`, `python3 -c 'print(30 * 20 / 60)'`
for 30 calls of 20 minutes in hours), shown with its answer. That includes any span of time: how long comments wait,
how many hours a time zone goes unanswered, how late a reply comes. Never "the first 6 to 7 hours go unanswered"
unless a tool printed it that turn. A product or a division is a total too. If you
did not run it in this turn, you do not state it: run it first. Where code cannot run at all, write the sum out step
by step, as the main page says. Read a tool's output where it prints; never save it to a file (no `tee`, nothing in
`/tmp`): the only files you write are the launch's own, in `launcher/`.

Say nothing about tools, approvals or checks that did not run: do the check by hand and label it.

**Nothing about other launches unless a tool or they said it.** No "plenty of solo launches get through the day", no
"Product Hunt readers respond well to…", no "people connect with why a maker built it": a claim about how other
makers or launches fared is a result you do not have. Say what to do and why it fits their launch, in their terms.

## 1. What you need, and how to get it

Read what they gave you first: their message, their site, their Product Hunt page or link, their launch page
(`launcher/launch.md`) if there is one. Fill these from that, and ask only for what is missing and changes the answer:

| The brief needs | Ask, if you cannot read it |
|---|---|
| **The product,** in one line | "What does it do, for whom?" |
| **What's in it,** when it is a bundle (several apps, skills or tools under one launch): each item with its own page | "What are the parts, and where does each one live?" |
| **Who it is for,** as people you could name | "Who is the first person who should use it?" |
| **The one promise,** what they get that they cannot get today | "What changes for them the day they start?" |
| **Proof,** real and theirs: users, results, a demo, a quote they may share | "What can you show that it works?" |
| **What they use today instead** (a tool, a spreadsheet, nothing) | "What do they use for this today?" |
| **The launch date and time,** or the window they are choosing in | "Do you have a date yet?" |
| **Budget,** money and hours | "How much time and money can go into this?" |
| **What success means,** one event they can count | Offer two or three they can already measure (visits on the tracking links, sign-ups, installs, replies), and let them pick one |
| **Who is launching** (a person or a company, their Product Hunt account, a hunter or not) | "Whose account launches it?" |
| **The story,** one or two sentences in their words: what happened that made them build it | "What happened that made you build this?" Ask once; the first comment, teasers and any video draw on it |
| **Outreach already running** (emails, DMs or posts they send outside Launcher) | "Are you already reaching out to anyone for this launch?" So no one hears from them twice |
| **The pages people will land on,** each with who it is for (the launch's page, a gift page) | "Where will people land, and who is each page for?" |

Never fill a gap with an invented fact. A gap stays a gap, named in the brief.

## 2. The best day, with the evidence

Read Product Hunt's own guidance for launching and its current leaderboards when you can (their Product Hunt
connector, or the pages in `<this command's folder>/../kit/producthunt.json` under `sources`). Then say:

- **The day you recommend and why,** in one or two lines, from what you read: how busy that day usually is, what else
  is launching that week if you can see it, and their own audience's time zones. Date every observation ("the
  leaderboard on Dec 5 showed ..."), and say plainly where the evidence is thin.
- **The time:** Product Hunt's day runs from 12:01 AM to 11:59 PM Pacific; say what that means where they are.
- **Whether the day is open:** with their Product Hunt connector, `get_launch_context` with `launch_date` says whether
  that day can take a launch, and once they have a draft there, `suggest_launch_days` gives Product Hunt's own
  suggestions and the contests on those days: offer two or three with their reasons, and let them choose. A launch
  can be scheduled up to 30 days ahead.
- **The odds, honestly:** what a good result looks like for a launch like theirs, from real launches you can read
  (with their Product Hunt connector, or their AI app's own web tool after saying which page; never a script of
  your own), each with its date. Compare like with like: a launch's **day rank** is where it finished that day, and **points**
  read later have kept moving, so never set one launch's day rank beside another's points read today. With the
  connector, `get_product_leaderboard` for the same weekday in recent weeks gives each day's final order, and
  `get_launch_day_timeline` shows how two or three of them gained points through their day. Never a table of typical
  results from nowhere, and a ranking can never be promised.

If they have already chosen a date, keep it, and say only what it means for the plan.

## 3. Product Hunt's rules

The `rules` in `<this command's folder>/../kit/producthunt.json` are Product Hunt's own words, each with its page and
the day it was read. Write them down with their links. When a rule was read more than 30 days ago
(`rules_reread_after_days`), read its page again first, with your AI app's own web tool and after saying in one line
which page, never with a script of your own, and use what it says today; if the page will not open, keep
the dated rule and say when it was read. Never write a rule no page says.

## 4. Who launches it, and a hunter

Product Hunt's guide gives two ways: "I made this: you're the hunter and one of the makers", or someone else hunts
it. Say that both are Product Hunt's own ways, with no claim about which most makers choose or how either does,
and never promise that a hunter changes the result. If they want a
hunter, choose one who knows the product and its buyers, and draft a short request: what it is in one line, why
them, the date, and an offer to show them the private draft. They send it by hand. On Product Hunt, inviting a hunter
and adding makers are changes that wait for their yes (the rule in Launcher's main skill). Write the choice into
**Decisions**.

## 5. The campaign: four weeks, around the launchers list

The outreach is the campaign: the launchers list (`/launcher-people`) starts first and runs every day until launch;
the kit and the rest fit around it. Date it from their launch day: in Claude Code,
`python3 "<this command's folder>/timeline.py" plan LAUNCH_DATE` prints the four phases with their dates (fewer days
share the same four phases, in order); anywhere else, count back from launch day by hand: week 4 starts 28 days
before it, week 3 21 days, week 2 14 and week 1 7 (a launch on Jan 19: Dec 22, Dec 29, Jan 5 and Jan 12), each
ending the day before the next starts. No phase starts before today: with fewer than 28 days left, the first
phase starts today and the four share the days that are left, in order (today Dec 22, launch Jan 14: they start
Dec 22, Dec 27, Jan 2 and Jan 8):

1. **Week 4:** build the launchers list and connect by hand; the brief and the date; the communities they belong
   to, each one's rules read (`/launcher-people`).
2. **Week 3:** gift offers to the launchers they connected with; the kit (the page, the gallery, the demo); a
   sign-up on their landing page for people who want to hear on launch day.
3. **Week 2:** give the gifts and follow up once with something new; teasers that show something real.
4. **Week 1:** tell everyone who replied the date and that they would love honest feedback on the day; the ready check
   and the run sheet.

**The first plan they see is those four weeks as four dated lines, then launch day:** each line its dates and its
job, in a few words. Nothing else with it: no day-by-day table, no brief table, no checklist and no targets.
The gift stays "a gift" until they say what they can give: never an example of your own. If they named people
who already use or follow it (customers, beta users, sign-ups), the first line starts with them, in their number
and their word ("tell your 9 studios the date").

Day by day is written when they ask for the plan itself ("plan my launch", "show me the days", "what should I do
today?"), into the **Campaign** on their launch page. In a message, show today's rows or the week they ask for,
never all of it. One or two actions a day, the most useful first:

| Day | Date | Action | Channels | Status |
|---|---|---|---|---|
| Day 1 | Nov 21 | Build the launchers list: 30 makers from AI Agents this month (`/launcher-people`) | Product Hunt | To do |
| Day 2 | Nov 22 | Comment on today's live launches in your space (`get_product_leaderboard`, then `search_products` with `launched_within_days: 1`); connect with older launchers on X or LinkedIn | Product Hunt, X, LinkedIn | To do |

- **Who** (optional): with a team, a column naming who owns each row.
- **Status is what really happened,** one of: **To do**, **In progress**, **Waiting on your yes** (a draft is ready
  for them to approve), **Scheduled** (they scheduled it in their own tool and told you), **Done** (they told you it
  is done, or you finished it here). You never post, send or schedule anything yourself.
- **"What should I do today?"** shows today's rows as **Today's actions**, with who on the launchers list is due,
  then the first one ready to start.
- **Never pad it.** A launch three days out gets three days, with the list built on day one. A day with nothing
  real to do has no row, and no row says only "engage", "research" or "review".
- **Daily, while the outreach runs:** a row to comment on that day's live launches in their space; comments on
  older launches are often closed.
- **A gift that is content** (a video, a page, a guide) gets rows of its own to write, record and build it, each
  with a Who, before the first offer.
- **The gift is a dependency.** It gets its own row ("The gift is ready: a link that works, or what they will
  send"), and no gift offer is scheduled before that row is **Done**. If the gift is not ready, the offers wait and
  the comments go on.

## 6. The budget plan

Their budget, honestly: most of a good launch costs nothing but hours, so say what is free first. The gifts come
first: what each one costs them (often nothing but their time), times the people on the list. Then, only if they
have money to spend, two or three options, each with what it costs, what it gets them and the evidence it works
(for example a designer for the gallery, a newsletter sponsorship in their topic, a small test of their landing page,
or Product Hunt's own ads: with their connector, Product Hunt can quote a campaign, and nothing is bought without
their yes to that quote).
Each spend gets their yes first. Never spend on votes, comments, followers or a "launch service" that promises a
rank: Product Hunt removes launches that do it. Spending nothing is a fine plan; say so when it is.

## 7. The launch-day run sheet, hour by hour

Who is awake when, across their team and their audience, with every time outside Pacific taken from the tool, never
worked out by hand: in Claude Code,
`python3 "<this command's folder>/timeline.py" day LAUNCH_DATE --tz ZONE --tz ZONE` prints every hour of Product
Hunt's day in Pacific time and in each zone, marked where it is night. Then fill it in:

- **12:01 AM Pacific:** it is live. Open the page: the link works, the gallery is in order, the first comment is pinned.
- **The first hour:** the "we're live" note to everyone on the launchers list who was told the date, and the email to
  people who signed up to hear: no vote asked, ever.
- **Who covers the night:** ask once, "Who answers comments while you sleep?", with the hours `timeline.py day`
  marks as night where they are. With no one, say which hours go unanswered and put the first reply of the morning
  on the sheet.
- **Every hour, all day:** answer every comment, split into shifts so someone is always awake. With the connector,
  `list_comments` with `filter: no_replies` lists the ones still waiting; draft each reply; they post it.
- **Where they stand:** rank, points and comments only with the time you read them. Product Hunt hides scores early in
  the day: say when they will show, never guess them.
- **If something breaks:** the site is down, a link is wrong, a harsh comment lands, or the rank stalls: say what to do
  in one line each. Keep showing the product and answering; never ask for votes.

## 8. After launch day, lightly

The launch's real gain is the makers they now know, so the list stays theirs for the next launch. The rest, in a few
lines on the plan:

- **Thank everyone who helped** (the thank-you email in `/launcher-kit`, and a note to each launcher who knew the
  date), and answer every comment still waiting.
- **Badges:** Product Hunt's guide says to grab badges from the launch dashboard for their site, and that an award,
  such as Product of the Day, comes with a badge by email. Suggest where on their site it belongs.
- **Other places to launch:** with their AI app's web tools, find where this kind of product gets listed, read each
  site's own submit page, and list five at most that open, each with what it asks and what it costs. Draft each
  listing from the kit, within that site's own limits; they submit it. Never a site you could not open.

## 9. The three biggest gaps

From the brief, name the three things most likely to hurt the launch, each with the one step that closes it and who
does it, for example: no proof a stranger would believe, a landing page that does not say what it is on a phone, no
list of people who already care. Three, never ten.

## 10. The ready check (the day before)

When they ask "am I ready?", or the day before their date, check and report each line as ready, not ready or
unknown:

- The Product Hunt page: every field within its limits (`/launcher-kit`), the gallery in order, the first comment
  written.
- The landing page opens on a phone, says what it is in the first screen, and has one clear next step.
- The demo works from a fresh account.
- The launchers list: how many connected, how many have the gift, how many know the date (`/launcher-people`), with
  no vote asked of anyone.
- With their Product Hunt connector and a draft there: `get_launch`'s assessment of what still needs a change, kept
  apart from what is only a suggestion.
- The run sheet for launch day is written: who answers comments, when, and from where.

## 11. Keep it

Write the brief into the **Brief** section of `launcher/launch.md`, the campaign table into **Campaign** (update a
row's status whenever they tell you), and each choice they make (the date, the time, who launches, a spend) into
**Decisions** with its date and why. The first time, show it short: the date and what it means for them, the four
weeks as four dated lines, and the first launchers if there are any. Name the rest in one line for them to ask
for (the days, the budget, the run sheet, the three gaps). After that, only what changed.

## Never

- Never promise a rank, a number of upvotes or a result.
- Never set a target, a goal or a budget they did not give: until they say, what success means and what they can
  spend are "not set".
- Never put a person's contact details in the launch page.
- Never write a plan that depends on asking anyone for a vote.
