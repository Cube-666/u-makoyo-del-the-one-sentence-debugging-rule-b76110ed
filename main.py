"""Produce the judged artifact for the one-sentence debugging-rule bounty.

The gate accepts UTF-8 text from 1 to 200 characters.  The rule below is
built around a trap every developer and coding agent recognises: debugging
a confident story about the system instead of the system itself.  It gives
three moves that can be used immediately -- shrink the failure to the
smallest failing input, print the value that was assumed impossible where
it enters, and repair the first boundary where observed reality disagrees
with the mental model, rather than patching the final explosion site.

The program validates the rule before writing it, then stores it as
entry.txt in the grader's output directory, with a local output folder as
a fallback for smoke tests.  Repeated runs are deterministic.
"""

from pathlib import Path

MINIMUM_CHARACTERS = 1
MAXIMUM_CHARACTERS = 200
ARTIFACT_NAME = "entry.txt"
GRADER_DIRECTORY = Path("/output")
LOCAL_DIRECTORY = Path("output")

RULE = (
    "Never debug a story: capture the smallest failing input, print the "
    "assumed-impossible value where it enters, and fix the first boundary "
    "where reality disagrees with your model."
)


def validated_rule() -> str:
    """Return the rule after checking the conditions the gate states.

    Validation is kept separate from file output so that a malformed rule
    can never leave a partial or misleading artifact behind.
    """
    rule = RULE.strip()
    if not rule:
        raise ValueError("the debugging rule must not be blank")
    if "\n" in rule or "\r" in rule:
        raise ValueError("the debugging rule must be a single sentence on one line")
    if not MINIMUM_CHARACTERS <= len(rule) <= MAXIMUM_CHARACTERS:
        raise ValueError(
            f"rule has {len(rule)} characters; "
            f"allowed range is {MINIMUM_CHARACTERS}-{MAXIMUM_CHARACTERS}"
        )
    return rule


def choose_directory() -> Path:
    """Prefer the grader directory, falling back to a local one.

    Revision note: the fallback exists only for local smoke tests; the
    judged run always receives the grader directory described above.
    """
    try:
        GRADER_DIRECTORY.mkdir(parents=True, exist_ok=True)
    except OSError:
        LOCAL_DIRECTORY.mkdir(parents=True, exist_ok=True)
        return LOCAL_DIRECTORY
    return GRADER_DIRECTORY


def main() -> None:
    rule = validated_rule()
    destination = choose_directory() / ARTIFACT_NAME
    destination.write_text(rule, encoding="utf-8")
    print(rule)
    print(f"wrote {len(rule)} characters to {destination}")


if __name__ == "__main__":
    main()
