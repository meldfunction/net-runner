# Net-Runner 2027, version one

You looked something up last week and got the answer a platform wanted you to see. You saved a page that has since vanished, or you downloaded "your data" and could not open it. Each of those is a small loss of control, and most of us have stopped noticing.

Net-Runner is a place to practice taking some of it back. You try a task by hand, try it again with a tool, and write down what changed. Where no good tool exists, you say so, and that becomes a call for someone to build one.

You can take part without code, and you can also learn to code here by [fixing a broken scraper](challenges/02-fix-the-scraper.md).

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

## Our other projects

These sit in [meldfunction](https://github.com/meldfunction) and touch the same questions. We read their front pages for this list and did not run them, so expect different levels of finish.

**Find and read**
- [complexitymaps](https://github.com/meldfunction/complexitymaps) maps pathways into complexity, with cases and sources.
- [skillResearcher](https://github.com/meldfunction/skillResearcher) watches only the AI changes that matter to your own work.
- [defuddle](https://github.com/meldfunction/defuddle) pulls the main content out of a cluttered web page (our fork).

**Guard**
- [OPSEC-Workshop-GLiNET](https://github.com/meldfunction/OPSEC-Workshop-GLiNET) holds public digital security workshop formats.
- [tinted-windows](https://github.com/meldfunction/tinted-windows) is an idea for masking your details when you sign up for services.
- [lumo-stack](https://github.com/meldfunction/lumo-stack) and [lumo-bridge](https://github.com/meldfunction/lumo-bridge) connect Proton's private AI to local tools. Both are unofficial, and using them could put a Proton account at risk.

**Connect**
- [kitchen-table](https://github.com/meldfunction/kitchen-table) is community cooperative infrastructure for files, messaging and AI.
- [family-p2p](https://github.com/meldfunction/family-p2p) is an early sketch of a decentralized family platform.

**Notice and rethink**
- [noticing-2030](https://github.com/meldfunction/noticing-2030) is a card game about paying attention to what is alive around you.
- [carefull-tech](https://github.com/meldfunction/carefull-tech) argues for technology that restores human capacity.

## Neighbors worth knowing

Use these before you build anything new.

- [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) keeps your own copy of web pages.
- [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler) captures whole sites with a real browser.
- [4CAT](https://github.com/digitalmethodsinitiative/4cat) collects and studies social data without code.
- [Media Cloud](https://www.mediacloud.org) tracks how news stories travel.
- [OONI](https://ooni.org) measures internet censorship.

## The code in this repository

We have replaced our earlier attempts with more recent libraries. For serious capture, use [ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) or [Browsertrix Crawler](https://github.com/webrecorder/browsertrix-crawler). The code here stays as a place to learn.

The Python here saves web pages as PDFs. It is an early prototype with known faults: two menu paths crash on a missing import, the multiple-URL option only keeps files that are already PDFs, and the crawl count always reads zero. We have left them in on purpose, so you can [find and fix them yourself](challenges/02-fix-the-scraper.md). Once you have, build the next pieces in [Be a Good Guest](challenges/03-be-a-good-guest.md) and [Receipt](challenges/04-receipt.md).

## Ground rules

Work with public pages, your own data, or material you have permission to use. Do not collect information about private people, and follow the rules of the sites you visit.

## History

The [2024 README](archive/README-2024.md) set out the first vision and its suite of named tools. Most of those tools have no code in this repository, and the idea behind them is why this edition exists. The repository is licensed under [MIT](LICENSE).
