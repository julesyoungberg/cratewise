---
name: cratewise
description: Sort new music or samples into the folders a person already keeps, with the cratewise CLI. Use when someone asks to sort, file or organise new tracks or sample packs into their existing genre folders or crates.
---

# Sorting music with cratewise

`cratewise` sorts new tracks (or drum samples) into groups the person already
keeps, usually their genre folders. It scores each track, the person confirms,
and only then does it file anything. You drive the commands; the person makes
every decision about their files.

## Rules

- Never move, copy, link or delete the person's files without showing them the
  plan and getting a clear yes for that plan. A yes to one session or mode does
  not cover the next one.
- Every filing command has a dry run. Run it first, show the person its output,
  and only then run the real command.
- Pass `--yes` only after the person approved the plan you just showed. It skips
  the CLI's own confirmation prompt, so you are that prompt.
- Do not use `--on-conflict overwrite` unless the person asks for it. The
  default `skip` leaves existing files alone.
- Never make up a group. Groups come from the person's folders, playlists or
  tracks they name.
- `move` breaks a DJ app's link to a track it already manages. When the person
  uses Rekordbox, Serato or Traktor on those files, suggest `copy` or
  `playlist` instead.
- Tell the person the undo command after every filing run.

## Install

Needs Python 3.10 to 3.12 and FFmpeg (`brew install ffmpeg`,
`sudo apt-get install ffmpeg` or `winget install ffmpeg`).

```bash
pipx install --python python3.12 cratewise
# Not on PyPI yet? Install from GitHub:
pipx install --python python3.12 git+https://github.com/julesyoungberg/music-cluster
cratewise --version
```

Optional, for better music sorting (several hundred MB, downloads a 350 MB
model on first use): `pipx inject cratewise torch transformers`. Without it,
cratewise sorts on its built-in features. Ask before installing it.

## Workflow

Ask the person for two folders: the parent folder that holds their genre
folders, and the folder of new music to sort. Quote paths, since folder names
often contain spaces and `&`, and write `$HOME` rather than `~` inside quotes.

### 1. Set up groups (once)

```bash
cratewise init                                    # creates the library and config
cratewise groups import-tree "$HOME/Music/DJ"     # each subfolder becomes a group
cratewise fit                                     # learns the groups; prints self-check accuracy
cratewise check                                   # per-group accuracy and which groups get confused
```

Analysis takes about a second per track the first time. For a large library,
run `cratewise analyze "$HOME/Music/DJ"` first and tell the person how long it may
take.

For samples (one-shots and loops), the collection must be created as a sample
collection, and its profile can't change later. `--profile` is ignored when the
collection already exists, so name the collection on every command:

```bash
cratewise init --profile sample                   # creates the "My Samples" collection
cratewise groups import-tree "$HOME/Samples/Drums" --collection "My Samples"
cratewise fit --collection "My Samples"
cratewise sort "$HOME/Downloads/Pack" --collection "My Samples" --auto-accept --no-review
```

If `check` shows two groups mixed up a lot, tell the person; they may want to
merge them or add better reference tracks. Don't change their groups yourself.

### 2. Sort the new music (no files change)

```bash
cratewise sort "$HOME/Downloads/New" --auto-accept --no-review
```

This prints a session number, how many tracks were accepted with high
confidence, how many need review, and how many matched no group. Sorting only
writes to cratewise's database.

### 3. Review the uncertain tracks

`cratewise review` is interactive and reads one answer per line from stdin, so
step through it one track at a time:

```bash
echo q | cratewise review 4             # show the next pending track and its suggestions
printf '2\nq\n' | cratewise review 4    # choose suggestion 2 for the shown track, show the next
printf 's\nq\n' | cratewise review 4    # skip the shown track (it is not filed)
printf 'l\n3\nq\n' | cratewise review 4 # choose group ID 3 (IDs from `cratewise groups list`)
```

Answering only records a decision in cratewise's database; nothing is filed
until `apply`. A blank line counts as choosing suggestion 1, so always send an
explicit answer. Show the person each track with its suggestions and
confidence, and record what they choose. If they want you to decide, say which
group you chose for each track and how sure cratewise was. When the person is
at a terminal, they can also run `cratewise review 4` themselves.

### 4. Show the plan

```bash
cratewise apply 4 --mode copy --dry-run
```

Modes:

| Mode | What it does |
| --- | --- |
| `playlist` | Writes one M3U8 playlist per group. No audio file moves. The default. |
| `copy` | Copies each track into its group's folder. Originals stay. |
| `move` | Moves each track into its group's folder. |
| `symlink` | Links each track into its group's folder. Originals stay. |

Show the person the full plan (every line of it, or a count per group plus the
lines for a long list) and ask: "File these N tracks with `copy` into these
folders?" Wait for their answer.

### 5. Apply, only after a yes

```bash
cratewise apply 4 --mode copy --yes
```

By default `apply` also adds the filed tracks to their groups as new reference
tracks, which changes the person's groups, and `undo` does not take them out
again. Say so when you show the plan; if the person doesn't want that, add
`--no-learn`.

Report what was done and any failures, then give the undo command.

### 6. Undo

```bash
cratewise undo 4 --yes                      # reverse the file operations
cratewise undo 4 --remove-playlists --yes   # also delete the playlists it wrote
```

Undo takes moves back, deletes copies and links, and restores replaced files.
Undo newer sessions first when they filed to the same place. Confirm with the
person before running it too: it deletes the copies.

## Other filing commands

These two show a plan and have a dry run. Follow the same steps: dry run, show,
ask, then run with `--yes`.

```bash
cratewise groups file "Minimal" --mode copy --dry-run   # gather a group's tracks into its folder
cratewise undo 12 --yes                                 # undo it: the session ID it printed

cratewise groups serato --dry-run                       # write groups as Serato crates
cratewise groups serato --remove --dry-run              # undo: delete the crates it wrote
```

`groups export` writes playlist files for DJ software. It has no dry run, so
tell the person the folder and format and ask before running it. It refuses to
replace a file it did not write, but replaces its own earlier exports.

```bash
cratewise groups export --output ./playlists --format rekordbox
```

## Useful read-only commands

```bash
cratewise info                 # library and collections
cratewise sessions             # sort sessions and how many tracks are pending
cratewise groups list          # groups with IDs and destination folders
cratewise similar "Track title"  # tracks that sound like this one
cratewise --help               # every command; `cratewise sort --help` for one
```

The full command reference is
[docs/cli.md](https://github.com/julesyoungberg/music-cluster/blob/main/docs/cli.md).

## When something fails

- Files fail to decode: FFmpeg is missing or not on the PATH.
- `fit` says it needs at least two groups with reference tracks: import or
  add more groups first.
- Install fails building numba or llvmlite: the Python is too new. Use
  `--python python3.12`.
