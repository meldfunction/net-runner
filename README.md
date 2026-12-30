**Created:** 20 June 2024 · **Last edited:** 24 June 2024

# Net-Runner 2027, version one

You looked something up last week and got the answer a platform wanted you to see. You saved a page that has since vanished, or you downloaded "your data" and could not open it. Each of those is a small loss of control, and most of us have stopped noticing.

Net-Runner is a place to practice taking some of it back. You try a task by hand, try it again with a tool, and write down what changed. Where no good tool exists, you say so, and that becomes a call for someone to build one.

You can take part without code, and you can also learn to code here by [fixing a broken scraper](challenges/02-fix-the-scraper.md).

## Too many tabs?

If you are reading this with forty others open, start with [a way to sort them that teaches you something](TOO_MANY_TABS.md).

## Five things to practice

| Practice | The question you start with |
|---|---|
| **Find** | How would I know this if the first search result were wrong? |
| **Keep** | What would I lose if this page disappeared tonight? |
| **Read** | Who links to whom, and who owns what? |
| **Guard** | What do they hold about me, and what did I agree to share? |
| **Connect** | How would we reach each other if the usual service stopped? |

## Fork it and add your own challenge

The best challenge comes from something that annoyed you this month, in your work or on your street.

1. Fork this repository on GitHub.
2. Copy [`challenges/TEMPLATE.md`](challenges/TEMPLATE.md) to a new file in `challenges/`.
3. Do the challenge yourself once, and record how long it took and where you got stuck.
4. Open a pull request, or keep your fork and run it with your own people.

A fork that never comes back is still a good outcome. Start from [By Hand, Then By Machine](challenges/01-by-hand-then-by-machine.md), or read the [2024 challenges](about/dumb_netrunner.md).

## Open calls for tools

| Call | What is missing | Finished when |
|---|---|---|
| **Town Memory** | A neighborhood group cannot easily keep local news and election pages | Someone who does not code sets it up alone |
| **See Your Own Data** | Platform exports are hard to open, read and trim | Nothing leaves your machine unless you choose it |
| **Receipt** | It is hard to show what a page said on a given day | A second person can check it, and its limits are written down |
| **Who Owns My Block** | Ownership records are scattered and names are hard to match | Every link shows its source, and unsure matches are flagged |

These come from a few web searches, not a full review. If a tool already does one of them well, open an issue and tell us.

## The Net-Runner pyramid

![The Net-Runner pyramid. From the base up: learn by doing, guard, gather, make sense, connect.](assets/pyramid.svg)

Each level rests on the ones below it, so start at the bottom. The links are projects from [meldfunction](https://github.com/meldfunction) at different levels of finish, and we have not run all of them.

| Level | What you can do | Our projects |
|---|---|---|
| **5. Connect** | Reach each other without depending on one platform | [kitchen-table](https://github.com/meldfunction/kitchen-table), [family-p2p](https://github.com/meldfunction/family-p2p) (an early sketch) |
| **4. Make sense** | Follow links, spot patterns and ask who owns what | [Who Links to Whom](challenges/05-who-links-to-whom.md), [Field Notebook](challenges/08-field-notebook.md), and [complexitymaps](https://github.com/meldfunction/complexitymaps), which we made to make complexity theory easier to map |
| **3. Gather** | Pull what you need from the web and keep it | [Keep the Video](challenges/10-keep-the-video.md), [streamvault](https://github.com/meldfunction/streamvault), [net-runner](https://github.com/meldfunction/net-runner), [defuddle](https://github.com/meldfunction/defuddle) (our fork) |
| **2. Guard** | Protect yourself and what is yours | [OPSEC-Workshop-GLiNET](https://github.com/meldfunction/OPSEC-Workshop-GLiNET), [A Name for Every Door](challenges/09-a-name-for-every-door.md), [tinted-windows](https://github.com/meldfunction/tinted-windows) (an idea), [lumo-stack](https://github.com/meldfunction/lumo-stack), [lumo-bridge](https://github.com/meldfunction/lumo-bridge) |
| **1. Learn by doing** | Try it by hand, then with a tool | [the challenges](challenges/) |

The two Lumo projects are unofficial, and using them could put a Proton account at risk.

Kindred work that shares these values includes [noticing-2030](https://github.com/meldfunction/noticing-2030), [carefull-tech](https://github.com/meldfunction/carefull-tech) and [skillResearcher](https://github.com/meldfunction/skillResearcher).

## Neighbors worth knowing

Use these before you build anything new.

- [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) keeps your own copy of web pages.
- [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler) captures whole sites with a real browser.
- [4CAT](https://github.com/digitalmethodsinitiative/4cat) collects and studies social data without code.
- [Media Cloud](https://www.mediacloud.org) tracks how news stories travel.
- [OONI](https://ooni.org) measures internet censorship.

## The code in this repository

We have replaced our earlier attempts with more recent libraries. For serious capture, use [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) or [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler). The code here stays as a place to learn.

The Python here saves web pages as PDFs. It is an early prototype with known faults: two menu paths crash on a missing import, the multiple-URL option only keeps files that are already PDFs, and the crawl count always reads zero. We have left them in on purpose, so you can [find and fix them yourself](challenges/02-fix-the-scraper.md). Once you have, build the next pieces: [Be a Good Guest](challenges/03-be-a-good-guest.md), [Receipt](challenges/04-receipt.md), [Who Links to Whom](challenges/05-who-links-to-whom.md), [Watch the Local News](challenges/06-watch-the-local-news.md), [Second Witness](challenges/07-second-witness.md), [Field Notebook](challenges/08-field-notebook.md), [A Name for Every Door](challenges/09-a-name-for-every-door.md) and [Keep the Video](challenges/10-keep-the-video.md).

## Ground rules

Work with public pages, your own data, or material you have permission to use. Do not collect information about private people, and follow the rules of the sites you visit.

## History

The [2024 README](archive/README-2024.md) set out the first vision and its suite of named tools. Most of those tools have no code in this repository, and the idea behind them is why this edition exists. The repository is licensed under [MIT](LICENSE).
