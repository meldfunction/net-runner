# Using the Net-Runner script

You need Python 3.10 or later, plus Chrome, Chromium, Brave or Edge to turn web pages into PDFs. Set `NETRUNNER_BROWSER` to its path if the script cannot find it. Chrome is tried first on a Mac, because Brave hung without printing in our test.

## Run with Python

```
pip install -r requirements.txt
python3 cli.py
```

A menu asks what you want to do. PDFs land in `./output` unless you choose another folder.

## Run with Docker

The image is built for Intel and AMD machines, so Apple Silicon needs the platform flag.

```
docker build --platform linux/amd64 -t net-runner .
docker run -it --platform linux/amd64 -v "$PWD/input:/app/input" -v "$PWD/output:/app/output" net-runner
```

## Options

| Option | What it sets | Default |
|---|---|---|
| `--input-dir` | Folder of saved HTML files for menu item 3 | `./input` |
| `--output-dir` | Folder for PDFs from menu item 3 | `./output` |
| `--concurrency` | How many pages are saved at once in menu item 3 | 5 |
| `--log-level` | `debug`, `info`, `warning` or `error` | `info` |

## Tests

```
python3 -m unittest discover -s tests
```
