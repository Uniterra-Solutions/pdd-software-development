# Turning bug reports into one incident history

A bug report records one failure at the moment it was found; a hundred of them record a system's weak points, and nobody reads a hundred. This file is useful when the `BUG-*.md` records must become one document a reader can act on, and when the failures a project keeps meeting must be told apart from the failures it fixed once.

## What a row carries

- **The symptom as the user met it**, because the mechanism without the symptom is a change nobody remembers asking for.
- **The mechanism in one sentence**, because two reports with one mechanism are one row.
- **The guard that landed**, because a report of failures is tracked by what now prevents them rather than by how many there were.
- **The area or requirement it belongs to**, so a reader can walk from a failure to the rule it exposes.
- **The date and the commit**, because a failure whose fix is not dated cannot be told from one that is still open.
- **The state**, because a report whose fix never landed is an open item rather than history.

## What makes it a report rather than a list

- **Deduplication keys on the mechanism**, because the same defect arrives as two screens, two endpoints or two error messages.
- **A class that repeats names the missing rule**, because the count of instances is a symptom and the absent rule is the finding.
- **A guard is tracked to its check**, because a guard nobody can run is a sentence rather than prevention.
- **An unproven or undated item stays marked**, because a guessed date or a remembered mechanism is indistinguishable from an invented one.
- **A failure whose fix is not in the tree is listed as open**, because calling it history closes the only reminder that it is not fixed.

## What it must not become

- **A second diagnosis**, because the search that found the trigger is already in the `BUG` record and re-deriving it invents a fourth account.
- **A substitute for the decision register**, because a decision changes a rule on purpose while a defect breaks one by accident, and the two answer different questions.
- **A bug tracker**, because a list of open failures with no guard is the issue tracker the repository already has.
- **A chronology of fixes**, because "the parser was patched in March" says nothing about the rule that was missing.
