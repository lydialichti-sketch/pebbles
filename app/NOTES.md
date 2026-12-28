# The new Pebbles (app/)

- This folder is the new Pebbles app. It lives at …/pebbles/app/ so the original Pebbles at the main link keeps working, with its saved tasks, until it's retired.
- `claude-version.html` is the source. It is also a Claude artifact, where it syncs through Claude.
- `index.html` is the web app for GitHub Pages. Rebuild it from inside this folder with `python3 build-web.py` after any change, and commit both files.
- Outside Claude, data lives in each person's browser (localStorage keys starting `brain-dump-`). It does not sync with the Claude artifact.
- To retire the original app later: move this folder's files to the repo root (replacing the old ones) and delete this folder.
