# Too many tabs?

You opened each one for a reason, and now there are sixty and you cannot remember most of them. Closing everything feels like losing something, and keeping them means reading none.

A tab is usually a decision you have not made yet. This turns the pile into a worksheet so you can make those decisions.

## Get your list

Paste one address per line into `tabs.txt`. You can also bookmark all your open tabs, export bookmarks from your browser and use that file.

## Make the worksheet

```
python3 -m netrunner.tabs tabs.txt > worksheet.md
```

It needs Python 3.10 or later and nothing else. Copies of the same page count once, tracking tags are stripped, and the busiest sites come first.

## Decide

1. Write one sentence about what you were trying to find out.
2. Mark each tab **D** (do), **K** (keep), **R** (read, three at most) or **C** (close).
3. Save what you marked K with a [receipt](challenges/04-receipt.md) if you may need to show it later.
4. Close the rest, because the worksheet still holds their addresses.
5. Write two sentences about what you learned.

## Care

Addresses can carry private tokens and search words. The script sends nothing anywhere, so read your worksheet before you share it.

## Take it further

Make a browser extension that builds the list for you, or sort by the question each tab answers instead of by site.
