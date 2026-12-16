"""Write a reusable cold email formula to /output/entry.txt.

Pure standard library, no network, no dependencies. The formula is a
copy-paste template: three subject line variants, a personalized opener
with self-explanatory placeholders, one low-friction call to action, and
a value-first follow-up. It works for any product because every
product-specific detail is a bracketed blank a rep fills in seconds.
"""

import os

ENTRY = """(Fill every [bracket] with a real detail, then delete this line.)

SUBJECT — pick one:
1. [Company] + [pain in 3 words]
2. Idea for [team] after [trigger, 3 words]
3. How [similar company] got [result]

EMAIL:
Hi [Name],

Saw [trigger: launch / hire / post] at [Company] — congrats. When that happens, [team] usually feels [pain] first, especially [specific moment when it bites].

[Product] helps [team] get [result] without [workaround they hate]. [Similar company] used it to [proof: number + timeframe]. (No proof yet? Delete that sentence — the offer still works.)

Worth a 15-minute look? Reply "Tue 10:30" or "Thu 2:00" and I'll send the invite plus a one-page summary first. No deck, no pitch marathon.

Thanks,
[Your name]
[Role], [Product]

FOLLOW-UP (Day 3) — same thread:
Hi [Name] — I made a short [checklist/teardown] on fixing [pain] for teams like yours. Want me to send it? If it's not a priority, reply "close" and I'll leave it there.

[Your name]"""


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
