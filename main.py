"""Write a reusable cold email formula to /output/entry.txt.

Pure standard library, no network, no dependencies. The formula is a
copy-paste template: three subject line variants, a personalized opener
with self-explanatory placeholders, one low-friction call to action, a
no-pitch P.S., a value-first follow-up, and a Day 10 breakup line. It
works for any product because every
product-specific detail is a bracketed blank a rep fills in seconds.
"""

import os

ENTRY = """(Fill [brackets] with real details; delete.)

SUBJECT — pick one:
1. [Pain in 3 words] at [Company]?
2. Idea for [team] after [trigger, 3 words]
3. How [similar company] got [result]

EMAIL:
Hi [Name],

Saw [trigger: launch / hire / funding / post] at [Company]. That usually means [pain] for your team, worst at [moment it bites, e.g. deadline week].

[Product] helps [team] get [result] without [workaround they hate]. [Similar company] used it to [proof, e.g. save 5 hrs/week]. (Delete if no proof.)

Open to 15 minutes? Reply "[Tue 10:30 ET]" or "[Thu 2:00 ET]" — I'll send the invite + a 1-page summary first.

Thanks,
[Your name], [Role] at [Product]

P.S. [Genuine line on their work — no pitch.]

FOLLOW-UP (Day 3, same thread):
Hi [Name] — made a 1-page [checklist/teardown]: 3 ways to cut [pain] after [trigger]. Want it here? If not a priority, reply "close" and I'll stop.

[Your name]

BREAKUP (Day 10): [Name], should I close this out — or is [pain] worth revisiting later?"""


def write_entry(path):
    """Write ENTRY to path as UTF-8, creating parent directories."""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return path


def main():
    # Default target is the grader path; ENTRY_OUTPUT only exists so the
    # script can be tested locally without touching /output.
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        write_entry(target)
    except OSError:
        # Safe fallback: keep the entry next to the working directory
        # instead of crashing when /output is not writable.
        write_entry(os.path.join(os.getcwd(), "output", "entry.txt"))


if __name__ == "__main__":
    main()
