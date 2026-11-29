# Hacker News reading notes

This private archive collects weekly Hacker News reading notes for 2026 and short notes from the Tuesday, Thursday, and Saturday reading routine.

Each note links to the original Hacker News discussion, the linked work when a post has one, and the most discussed comments. Hacker News does not publish individual comment scores, so the collector ranks comments by the number of replies beneath them. The notes record the source material, then state a bounded opinion and an idea worth testing.

## File names

Files use `YYYY-MM-DD-unique-name.md`. Weekly backfills use the last date in their coverage period. Routine notes use the date on which the reading window closes.

## Refresh the source data

Run the helper with a calendar week:

```sh
python3 scripts/build_hn_notes.py --week 2026-W01
```

The helper queries the Hacker News Algolia API. It ranks stories by points, then comment count, and records the five strongest stories it can retrieve. It does not replace editorial judgment. The scheduled reading task should read the linked sources and write the final note.
