# Cast: notes for AI assistants

## Cast and its style
- `--clay` and the `.clay` classes are the clay material colour (the pottery clay), not a style setting. Keep them.
- Cast is published by GitHub Pages at https://g-ab.github.io/cast/: pushing to `main` is the publish. After a
  restyle, an upgrade or new brand files, push so gab can check it live. The old Claude artifact
  (https://claude.ai/artifact/2QPDrZcFvV5MQnY8CWc2Q9) was retired on 29 Nov 2026: it only says "Cast has moved"
  and lets people download drawings kept in that copy's browser storage. Don't publish Cast there.
- After every restyle, upgrade or brand change, run `python3 tools/fingerprint-css.py` and commit index.html with it:
  it updates the `?v=` on the style file links, so browsers don't mix a cached old theme with the new page
  (that mix left panels without a background after the Stylist 2.0 restyle).
- If export.py stops on hand edits, gab resolves them in Stylist: open https://g-ab.github.io/stylist/?app=g-ab/cast (or Open from GitHub on the start screen), then sends a new setup.

<!-- stylist:start -->
## Stylist
This app's look comes from Stylist (https://github.com/g-ab/stylist). Its files: stylist.json (the settings),
stylist-theme.css (generated: never edit by hand), app-tokens.css (the app's own tokens), stylist-icons.css,
components.json and brand/. Load order: stylist-theme.css → app-tokens.css → stylist-icons.css → brand/brand.css,
before the app's own styles.

To run Stylist: clone https://github.com/g-ab/stylist, run `python3 build.py` in it, and have Python 3,
`pip install playwright` and `python3 -m playwright install chromium`.

- **A Stylist setup** (a message or .md file starting "Apply this Stylist setup to …"): follow
  https://github.com/g-ab/stylist/blob/main/APPLY.md. In short: save it to a file as it is, then run
  `python3 <stylist>/export.py <this repo> <that file>`. Logos changed in Stylist are inside it.
  If it says "on its <branch> branch (not merged yet)", check that branch out first: export.py stops on another one.
- **"upgrade Stylist"**: run `python3 <stylist>/export.py <this repo>` (no setup), then follow its report
  (APPLY.md, "Other requests"). The look must not change: if it lists changed tokens, show them before committing.
  If it lists new tokens, offer to connect them afterwards, in separate commits.
- **components.json** lists the app's own components for Stylist's App preview (APPLY.md, First time, step 5):
  when a component is added or changes a lot, update its entry in the same commit.
- **New brand files as a .zip** (Stylist's "Download brand files", for logos too big for the setup):
  replace the files in brand/ with it.

If export.py stops (exit code 2), the setup wasn't made from the app's current style (not loaded in Stylist
first, or the app changed since), something in the app changed since the setup was made (the theme file
edited by hand, a logo replaced) or a logo arrived damaged: show the message and stop, never overwrite.
If it lists logos "removed in Stylist", ask before deleting them. If it says the app loads Google fonts itself,
remove those lines in the same commit: stylist-theme.css loads the fonts.
Otherwise show the "Changed tokens" list, check the app in light and dark mode, and commit
(one restyle or upgrade per commit).

This section is kept up to date by Stylist's export.py, between the stylist markers: edit outside them.
<!-- stylist:end -->
