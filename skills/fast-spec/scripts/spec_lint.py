#!/usr/bin/env python3
"""Check a fast-spec folder: product.md, design.md and sources/ (notes, inputs, trajectory).

Stdlib only, Python 3.10 or newer. The agent writes the spec; this script only
checks that it has the right shape and that every id points at something. With
--verify-code it also reads the files that code notes and Precedent lines cite, from the
current folder, and checks that each Quote is still there. It never prints their contents.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

VERSION = "0.4.1"

# code -> (message, fix hint)
CODES: dict[str, tuple[str, str]] = {
    "SL001": ("file not found", "create the file; see references/templates.md"),
    "SL026": ("inputs.md has no U-001 entry", "record the idea as U-001, word for word, in sources/inputs.md"),
    "SL027": (
        "input is missing 'In reply to' or has no quoted text",
        "add 'In reply to:' and the user's words on lines that start with '> '",
    ),
    "SL028": (
        "hole closed by the user, but the quoted words are not in inputs.md",
        "copy the user's words exactly from sources/inputs.md, or record the missing input there",
    ),
    "SL029": (
        "trajectory entry is missing Step or Did, or Step is not a known step",
        "add 'Step:' (recon, holes, question, answer, write, approval, lint, dry run, hand-off) and 'Did:'",
    ),
    "SL031": (
        "question entry is missing a part of the question",
        "copy the whole question: Problem, Question, How to decide, Options and Recommendation",
    ),
    "SL030": (
        "trajectory has no entry for a required step",
        "add an entry for recon; with --final also one each for lint and dry run",
    ),
    "SL002": ("missing section", "add the section heading at level 2, in the order the template gives"),
    "SL003": ("section out of order", "move the section to its place in the template order"),
    "SL004": ("duplicate id", "give every id one definition; renumber the second one"),
    "SL005": ("note id used but not defined in notes.md", "add the note to notes.md or fix the id"),
    "SL006": ("requirement id used but not defined in product.md", "add the requirement to product.md or fix the id"),
    "SL007": ("requirement has no check", "add a check in design.md whose Covers line names this requirement"),
    "SL008": ("check has no Covers line with a requirement id", "add 'Covers: R-nnn' to the check"),
    "SL009": (
        "check is missing a field",
        "add the field: Kind, Setup, Action, Expected and Fails if are all required",
    ),
    "SL010": (
        "check Kind is not test, property, manual or rollout",
        "set Kind to exactly one of: test, property, manual, rollout",
    ),
    "SL011": ("decision has no Evidence", "add 'Evidence:' with note ids or a quote from the user"),
    "SL012": ("decision has no Rejected", "add 'Rejected:' with each rejected option and the reason"),
    "SL013": ("note has no Source", "add 'Source:' with path:line or a URL (or 'user' for a user note)"),
    "SL014": ("placeholder text", "replace it with the real content, or record the doubt as a hole"),
    "SL015": (
        "Open questions is not exactly 'None'",
        "ask the user each open question, record the answer, then write None",
    ),
    "SL016": ("note Kind is missing or not code, web or user", "set Kind to exactly one of: code, web, user"),
    "SL017": ("notes.md has no '## Holes' section", "add '## Holes' after the last note; write None if there are no holes"),
    "SL018": ("hole is missing a field", "add the field: Phase, Raised by, Tried and Closed by are all required"),
    "SL019": (
        "hole Tried lacks a 'code:' part or a 'web:' part, or a part is empty",
        "write 'Tried: code: <what was searched>; web: <what was searched>'; use 'none, <reason>' for a part",
    ),
    "SL020": ("hole closed by a note id that is not defined", "add the note to notes.md or fix the id"),
    "SL021": (
        "hole closed by 'assumed' or 'agent' without 'If wrong:'",
        "add 'If wrong: <what breaks>' to the Closed by line",
    ),
    "SL022": ("notes.md has no 'Web research:' line", "add 'Web research: yes' or 'Web research: no, <reason>'"),
    "SL023": ("hole Phase is not product or design", "set Phase to exactly one of: product, design"),
    "SL024": (
        "hole Raised by is not recon, answer to H-nnn, dry run or contradiction",
        "set Raised by to one of: recon, answer to H-nnn, dry run, contradiction",
    ),
    "SL025": (
        "hole Closed by does not start with note, user, agent or assumed",
        "start Closed by with note, user, agent or assumed",
    ),
    "SL032": (
        "decision Precedent is not 'path:line' or 'none, <what was searched>'",
        "add 'Precedent: <path:line where the code already does this>' or 'Precedent: none, <what was searched>'",
    ),
    "SL033": ("goal names no requirement", "end each Goals bullet with the requirement ids that serve it: (R-001, R-002)"),
    "SL034": (
        "assumption does not name a hole closed as assumed, or an assumed product hole is not under Assumptions",
        "name the hole: (H-nnn), closed as 'assumed'. Any other call is a hole, closed in the usual order",
    ),
    "SL035": (
        "contradiction hole closed by a note or an agent call",
        "only the user closes a contradiction: ask it, or after an early stop close it as assumed",
    ),
    "SL036": (
        "Checks section has no 'Runs in:' line",
        "add 'Runs in: <where and how the checks run, with the privileges and shared state there>' before the first check",
    ),
    "SL037": (
        "notes.md has no 'Change:' line, or it is not feature, migration or removal",
        "add 'Change: feature', 'Change: migration' or 'Change: removal' under the idea line",
    ),
    "SL038": (
        "migration or removal spec has no inventory note (a code note with a non-empty Command)",
        "add a code note with 'Command:', 'Count:' and one hit per line; see references/migrations.md",
    ),
    "SL039": (
        "inventory hit not assigned, or Count does not match the hits",
        "end each hit with '-> step <n>' (a Build order step) or '-> keep, <reason>'; set Count to the number of hits",
    ),
    "SL040": ("migration or removal spec has no rollout check", "add a check with 'Kind: rollout'; see references/migrations.md"),
    "SL041": (
        "code note quote not found at its source (--verify-code)",
        "re-read the file at the base branch head; fix Source and Quote, or the claims that rest on the note",
    ),
    "SL042": (
        "decision Precedent quote not found at the cited line (--verify-code)",
        "copy the cited line into 'Precedent quote:', fix the path:line, or write 'Precedent quote: none, <reason>' for another repository",
    ),
}

PRODUCT_SECTIONS = [
    "Problem",
    "Users",
    "Goals",
    "Non-goals",
    "Requirements",
    "Assumptions",
    "Decisions log",
    "Open questions",
]
DESIGN_SECTIONS = [
    "Approach",
    "Decisions",
    "Interfaces",
    "Edge cases",
    "Checks",
    "Build order",
    "Open questions",
]
CHECK_KINDS = {"test", "property", "manual", "rollout"}
NOTE_KINDS = {"code", "web", "user"}
HOLE_PHASES = {"product", "design"}
STEPS = {"recon", "holes", "question", "answer", "write", "approval", "lint", "dry run", "hand-off"}
REQUIRED_STEPS = ("recon",)
FINAL_STEPS = ("recon", "lint", "dry run")
QUESTION_PARTS = ("Problem", "Question", "How to decide", "Options", "Recommendation")
USER_QUOTE = re.compile(r'^user,\s*"(.*)"\s*$')
NAMES = ("sources/notes.md", "sources/inputs.md", "sources/trajectory.md", "product.md", "design.md")
RAISED_BY = re.compile(r"^(recon|dry run|contradiction|answer to H-\d{3,})$")
TRIED_PARTS = re.compile(r"^code:\s*(\S.*?)\s*;\s*web:\s*(\S.*)$")
WEB_RESEARCH = re.compile(r"^Web research:\s*(yes|no,\s*\S.*)$")
CHANGE = re.compile(r"^Change:\s*`?(feature|migration|removal)`?\s*$")
RUNS_IN = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?Runs in(?::\*\*|\*\*:|:)\s*\S")
COUNT = re.compile(r"^[0-9]+$")
NONE_REASON = re.compile(r"^none,\s*\S")
BULLET = re.compile(r"^[-*+]\s+\S")
HIT = re.compile(r"^\s*[-*+]\s+(.*)$")
HIT_TARGET = re.compile(r"->\s*(?:step\s+(\d+)|keep,\s*\S.*)\s*$")
STEP = re.compile(r"^\s*(\d+)\.\s+\S")
SOURCE_LINE = re.compile(r"^`?([^\s`:]+):(\d+)(?:-(\d+))?`?")
QUOTE_WINDOW = 3
AT_COMMIT = re.compile(r"^`?[^\s`:]+:\d+(?:-\d+)?`?\s+at commit [0-9a-f]{7,40}\b")

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
DEFINITION = re.compile(r"^#{3,6}\s+([NRDCHUT])-(\d{3,})\b")
REFERENCE = re.compile(r"\b([NRH])-(\d{3,})\b")
FIELD = re.compile(
    r"^\s*(?:[-*+]\s+)?(?:\*\*)?(Source|Kind|Quote|Command|Count|Chosen|Rejected|Evidence|Precedent quote|Precedent|Revisit when|Covers|Setup|Action|Expected|Fails if|Phase|Raised by|Tried|Closed by|In reply to|Step|Did|Result|Problem|Question|How to decide|Options|Recommendation)"
    r"(?::\*\*|\*\*:|:)\s*(.*)$"
)
PLACEHOLDERS = [
    re.compile(r"\bTBD\b"),
    re.compile(r"\bTODO\b"),
    re.compile(r"\?\?\?"),
    re.compile(r"<fill"),
]
TRAILING_ETC = re.compile(r"\betc\.?\s*$")


@dataclass
class Error:
    path: str
    line: int
    code: str
    detail: str = ""

    def render(self) -> str:
        message, hint = CODES[self.code]
        extra = f": {self.detail}" if self.detail else ""
        return f"{self.path}:{self.line}: {self.code} {message}{extra}\n    fix: {hint}"


@dataclass
class Field:
    value: str
    line: int


@dataclass
class Entry:
    letter: str
    ident: str
    line: int
    end: int
    fields: dict[str, Field] = field(default_factory=dict)


@dataclass
class Doc:
    path: str
    lines: list[str]
    fenced: list[bool]

    def headings(self) -> list[tuple[int, int, str]]:
        """Return (index, level, text) for each heading outside code fences."""
        found: list[tuple[int, int, str]] = []
        for i, text in enumerate(self.lines):
            if self.fenced[i]:
                continue
            match = HEADING.match(text)
            if match:
                found.append((i, len(match.group(1)), match.group(2)))
        return found


def load(path: Path, shown: str) -> Doc:
    lines = path.read_text(encoding="utf-8").splitlines()
    fenced: list[bool] = []
    marker = ""
    for text in lines:
        match = FENCE.match(text)
        if marker:
            fenced.append(True)
            if match and match.group(1)[0] == marker[0] and len(match.group(1)) >= len(marker):
                marker = ""
        elif match:
            fenced.append(True)
            marker = match.group(1)
        else:
            fenced.append(False)
    return Doc(shown, lines, fenced)


def parse_entries(doc: Doc, letters: str) -> list[Entry]:
    heading_idx = [i for i, _, _ in doc.headings()]
    entries: list[Entry] = []
    for i in heading_idx:
        match = DEFINITION.match(doc.lines[i])
        if not match or match.group(1) not in letters:
            continue
        later = [j for j in heading_idx if j > i]
        end = later[0] if later else len(doc.lines)
        entry = Entry(match.group(1), f"{match.group(1)}-{match.group(2)}", i + 1, end)
        current: str | None = None
        for j in range(i + 1, end):
            if doc.fenced[j]:
                continue
            hit = FIELD.match(doc.lines[j])
            if hit:
                current = hit.group(1)
                if current not in entry.fields:
                    entry.fields[current] = Field(hit.group(2).strip(), j + 1)
                else:
                    current = None
            elif current and doc.lines[j][:1] in (" ", "\t") and doc.lines[j].strip():
                entry.fields[current].value = (entry.fields[current].value + " " + doc.lines[j].strip()).strip()
        entries.append(entry)
    return entries


def check_sections(doc: Doc, required: list[str]) -> list[Error]:
    errors: list[Error] = []
    seen: dict[str, int] = {}
    for idx, level, text in doc.headings():
        if level == 2 and text.strip().lower() not in seen:
            seen[text.strip().lower()] = idx + 1
    last = 0
    for name in required:
        line = seen.get(name.lower())
        if line is None:
            errors.append(Error(doc.path, 1, "SL002", f"'{name}'"))
        elif line < last:
            errors.append(Error(doc.path, line, "SL003", f"'{name}'"))
        else:
            last = line
    return errors


def section(doc: Doc, name: str) -> list[int]:
    """Return the indexes of the lines under the level-2 heading `name`, up to the next one."""
    headings = doc.headings()
    for pos, (idx, level, text) in enumerate(headings):
        if level == 2 and text.strip().lower() == name.lower():
            stop = next((j for j, lvl, _ in headings[pos + 1 :] if lvl <= 2), len(doc.lines))
            return [j for j in range(idx + 1, stop) if not doc.fenced[j]]
    return []


def bullets(doc: Doc, name: str) -> list[tuple[int, str]]:
    """Return (line number, text) for each top-level bullet of a section, continuations joined."""
    found: list[tuple[int, str]] = []
    for j in section(doc, name):
        text = doc.lines[j]
        if BULLET.match(text):
            found.append((j + 1, text.strip()))
        elif found and text[:1] in (" ", "\t") and text.strip():
            found[-1] = (found[-1][0], found[-1][1] + " " + text.strip())
        elif text.strip():
            found.append((j + 1, text.strip()))
    return found


def ids_in(text: str, letter: str) -> list[str]:
    return [f"{letter}-{n}" for got, n in REFERENCE.findall(text) if got == letter]


def check_duplicates(doc: Doc, entries: list[Entry]) -> list[Error]:
    first: dict[str, int] = {}
    errors: list[Error] = []
    for entry in entries:
        if entry.ident in first:
            errors.append(Error(doc.path, entry.line, "SL004", f"{entry.ident} (first at line {first[entry.ident]})"))
        else:
            first[entry.ident] = entry.line
    return errors


def check_references(doc: Doc, letter: str, defined: set[str], code: str) -> list[Error]:
    errors: list[Error] = []
    for i, text in enumerate(doc.lines):
        if doc.fenced[i]:
            continue
        start = 0
        definition = DEFINITION.match(text)
        if definition:
            start = definition.end()
        for match in REFERENCE.finditer(text, start):
            ident = f"{match.group(1)}-{match.group(2)}"
            if match.group(1) == letter and ident not in defined:
                errors.append(Error(doc.path, i + 1, code, ident))
    return errors


def check_open_questions(doc: Doc) -> list[Error]:
    headings = doc.headings()
    for pos, (idx, level, text) in enumerate(headings):
        if level != 2 or text.strip().lower() != "open questions":
            continue
        stop = len(doc.lines)
        for later_idx, later_level, _ in headings[pos + 1 :]:
            if later_level <= 2:
                stop = later_idx
                break
        body = [(j, doc.lines[j].strip()) for j in range(idx + 1, stop) if doc.lines[j].strip()]
        if len(body) == 1 and body[0][1] == "None":
            return []
        return [Error(doc.path, (body[0][0] if body else idx) + 1, "SL015")]
    return []


def check_placeholders(doc: Doc, entries: list[Entry]) -> list[Error]:
    in_entry: set[int] = set()
    for entry in entries:
        in_entry.update(range(entry.line - 1, entry.end))
    errors: list[Error] = []
    for i, text in enumerate(doc.lines):
        if doc.fenced[i]:
            continue
        hit = next((p.pattern for p in PLACEHOLDERS if p.search(text)), None)
        if hit is None and i in in_entry and TRAILING_ETC.search(text):
            hit = "etc."
        if hit:
            errors.append(Error(doc.path, i + 1, "SL014", text.strip()[:60]))
    return errors


def check_notes(doc: Doc) -> tuple[list[Error], list[Entry]]:
    entries = parse_entries(doc, "N")
    errors = check_duplicates(doc, entries)
    for entry in entries:
        if not entry.fields.get("Source", Field("", 0)).value:
            errors.append(Error(doc.path, entry.line, "SL013", entry.ident))
        kind = entry.fields.get("Kind")
        if kind is None or kind.value.strip("`") not in NOTE_KINDS:
            errors.append(Error(doc.path, kind.line if kind else entry.line, "SL016", entry.ident))
    errors += check_placeholders(doc, [])
    if not any(WEB_RESEARCH.match(text) for i, text in enumerate(doc.lines) if not doc.fenced[i]):
        errors.append(Error(doc.path, 1, "SL022"))
    return errors, entries


def change_of(doc: Doc) -> str:
    """Return the value of the Change line above the first note, or '' when there is none."""
    first = next((i for i, level, _ in doc.headings() if level >= 2), len(doc.lines))
    for i in range(first):
        match = CHANGE.match(doc.lines[i]) if not doc.fenced[i] else None
        if match:
            return match.group(1)
    return ""


def check_inventory(doc: Doc, notes: list[Entry], steps: set[str]) -> tuple[list[Error], int]:
    """Check each note with a Command line. Return errors and how many inventory notes there are."""
    errors: list[Error] = []
    found = 0
    for note in notes:
        if not note.fields.get("Command", Field("", 0)).value.strip():
            continue
        if note.fields.get("Kind", Field("", 0)).value.strip("`") != "code":
            continue
        found += 1
        hits: list[tuple[int, str]] = []
        in_hit = False
        for j in range(note.line, note.end):
            text = doc.lines[j]
            match = HIT.match(text)
            if doc.fenced[j] or FIELD.match(text):
                in_hit = False
            elif match:
                hits.append((j + 1, match.group(1)))
                in_hit = True
            elif in_hit and text[:1] in (" ", "\t") and text.strip():
                hits[-1] = (hits[-1][0], hits[-1][1] + " " + text.strip())
            else:
                in_hit = False
        for line, text in hits:
            target = HIT_TARGET.search(text)
            named = text[: target.start()].strip() if target else ""
            if not target or not named or (target.group(1) and target.group(1) not in steps):
                errors.append(Error(doc.path, line, "SL039", f"{note.ident}: {text[:50]}"))
        count = note.fields.get("Count", Field("", note.line))
        written = FIELD.match(doc.lines[count.line - 1]) if "Count" in note.fields else None
        value = written.group(2).strip() if written else ""
        if not COUNT.match(value) or int(value) != len(hits):
            detail = f"{note.ident}: Count is '{value}', {len(hits)} hit(s) listed"
            errors.append(Error(doc.path, count.line, "SL039", detail))
    return errors, found


def check_quotes(doc: Doc, notes: list[Entry], root: Path) -> list[Error]:
    """--verify-code: each code note's Quote must still be at its Source, near the cited line."""
    errors: list[Error] = []
    base = root.resolve()
    for note in notes:
        if note.fields.get("Kind", Field("", 0)).value.strip("`") != "code":
            continue
        quote = note.fields.get("Quote", Field("", 0)).value.strip()
        if NONE_REASON.match(quote):
            continue
        problem = quote_problem(base, note.fields.get("Source", Field("", 0)).value.strip(), quote, "Quote")
        if problem:
            errors.append(Error(doc.path, note.line, "SL041", f"{note.ident}: {problem}"))
    return errors


def quote_problem(base: Path, cited: str, quote: str, name: str) -> str:
    """Return why quote is not within QUOTE_WINDOW lines of the path:line in cited, or ''."""
    source = SOURCE_LINE.match(cited)
    if not squash(quote.strip('`"')):
        return f"no {name}"
    if not source:
        return "Source is not path:line"
    path = (base / source.group(1)).resolve()
    start = int(source.group(2))
    end = int(source.group(3) or start)
    if not path.is_relative_to(base):
        return "Source is outside the current folder"
    if not path.is_file():
        return f"{source.group(1)} not found"
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    window = squash(" ".join(lines[max(start - 1 - QUOTE_WINDOW, 0) : end + QUOTE_WINDOW]))
    if squash(quote.strip('`"')) not in window:
        return f"quote not within {QUOTE_WINDOW} lines of {source.group(1)}:{start}"
    return ""


def check_precedents(doc: Doc, entries: list[Entry], root: Path) -> list[Error]:
    """--verify-code: each Precedent that cites path:line has a Precedent quote still at that line."""
    errors: list[Error] = []
    base = root.resolve()
    for entry in entries:
        precedent = entry.fields.get("Precedent", Field("", 0)).value.strip()
        if entry.letter != "D" or not SOURCE_LINE.match(precedent):
            continue
        quote = entry.fields.get("Precedent quote", Field("", 0)).value.strip()
        if NONE_REASON.match(quote):
            continue
        if AT_COMMIT.match(precedent):
            problem = "" if squash(quote.strip('`"')) else "no Precedent quote"
        else:
            problem = quote_problem(base, precedent, quote, "Precedent quote")
        if problem:
            errors.append(Error(doc.path, entry.line, "SL042", f"{entry.ident}: {problem}"))
    return errors


def squash(text: str) -> str:
    return " ".join(text.split())


def check_inputs(doc: Doc) -> tuple[list[Error], str]:
    """Return errors and all quoted user text, whitespace squashed."""
    entries = parse_entries(doc, "U")
    errors = check_duplicates(doc, entries)
    if not any(e.ident == "U-001" for e in entries):
        errors.append(Error(doc.path, 1, "SL026"))
    said: list[str] = []
    for entry in entries:
        quoted = [doc.lines[j].lstrip()[1:].strip() for j in range(entry.line, entry.end) if doc.lines[j].lstrip().startswith(">")]
        said += quoted
        if not entry.fields.get("In reply to", Field("", 0)).value or not any(quoted):
            errors.append(Error(doc.path, entry.line, "SL027", entry.ident))
    return errors, squash(" ".join(said))


def check_trajectory(doc: Doc, final: bool) -> list[Error]:
    entries = parse_entries(doc, "T")
    errors = check_duplicates(doc, entries)
    seen: set[str] = set()
    for entry in entries:
        step = entry.fields.get("Step", Field("", 0)).value
        seen.add(step)
        if step not in STEPS or not entry.fields.get("Did", Field("", 0)).value:
            errors.append(Error(doc.path, entry.line, "SL029", entry.ident))
        missing = [p for p in QUESTION_PARTS if not entry.fields.get(p, Field("", 0)).value]
        if step == "question" and missing:
            errors.append(Error(doc.path, entry.line, "SL031", f"{entry.ident}: {', '.join(missing)}"))
    for step in FINAL_STEPS if final else REQUIRED_STEPS:
        if step not in seen:
            errors.append(Error(doc.path, 1, "SL030", step))
    return errors


def check_user_quotes(doc: Doc, holes: list[Entry], said: str) -> list[Error]:
    errors: list[Error] = []
    for hole in holes:
        closed = hole.fields.get("Closed by")
        match = USER_QUOTE.match(closed.value) if closed else None
        by_user = bool(closed) and closed.value.startswith("user")
        if by_user and (not match or not squash(match.group(1)) or squash(match.group(1)) not in said):
            errors.append(Error(doc.path, closed.line if closed else hole.line, "SL028", hole.ident))
    return errors


def check_holes(doc: Doc, notes: set[str]) -> tuple[list[Error], list[Entry]]:
    holes = parse_entries(doc, "H")
    errors = check_duplicates(doc, holes)
    if not any(level == 2 and text.strip().lower() == "holes" for _, level, text in doc.headings()):
        errors.append(Error(doc.path, 1, "SL017"))
    for hole in holes:
        errors += check_hole(doc, hole, notes)
    return errors, holes


def check_hole(doc: Doc, hole: Entry, notes: set[str]) -> list[Error]:
    errors: list[Error] = []
    for name in ("Phase", "Raised by", "Tried", "Closed by"):
        if not hole.fields.get(name, Field("", 0)).value:
            errors.append(Error(doc.path, hole.line, "SL018", f"{hole.ident} has no {name}"))
    phase = hole.fields.get("Phase")
    if phase and phase.value and phase.value not in HOLE_PHASES:
        errors.append(Error(doc.path, phase.line, "SL023", f"{hole.ident} has '{phase.value}'"))
    raised = hole.fields.get("Raised by")
    if raised and raised.value and not RAISED_BY.match(raised.value):
        errors.append(Error(doc.path, raised.line, "SL024", f"{hole.ident} has '{raised.value}'"))
    tried = hole.fields.get("Tried")
    if tried and tried.value and not TRIED_PARTS.match(tried.value):
        errors.append(Error(doc.path, tried.line, "SL019", hole.ident))
    closed = hole.fields.get("Closed by")
    if closed and closed.value:
        errors += check_closed_by(doc, hole, closed, notes)
        if raised and raised.value == "contradiction" and not closed.value.startswith(("user", "assumed")):
            errors.append(Error(doc.path, closed.line, "SL035", hole.ident))
    return errors


def check_closed_by(doc: Doc, hole: Entry, closed: Field, notes: set[str]) -> list[Error]:
    value = closed.value
    if value.startswith("note"):
        ids = [f"N-{n}" for letter, n in REFERENCE.findall(value) if letter == "N"]
        missing = [i for i in ids if i not in notes]
        if not ids or missing:
            return [Error(doc.path, closed.line, "SL020", f"{hole.ident}: {', '.join(missing) or 'no note id'}")]
        return []
    if value.startswith(("assumed", "agent")):
        return [] if "If wrong:" in value else [Error(doc.path, closed.line, "SL021", hole.ident)]
    if value.startswith("user"):
        return []
    return [Error(doc.path, closed.line, "SL025", f"{hole.ident} has '{value[:40]}'")]


def check_product(doc: Doc, notes: set[str], holes: list[Entry]) -> tuple[list[Error], list[Entry]]:
    entries = parse_entries(doc, "R")
    errors = check_sections(doc, PRODUCT_SECTIONS) + check_duplicates(doc, entries)
    errors += check_references(doc, "N", notes, "SL005")
    errors += check_references(doc, "R", {r.ident for r in entries}, "SL006")
    for line, text in bullets(doc, "Goals"):
        if text != "None" and not ids_in(text, "R"):
            errors.append(Error(doc.path, line, "SL033", text[:50]))
    assumed = {h.ident for h in holes if h.fields.get("Closed by", Field("", 0)).value.startswith("assumed")}
    listed: set[str] = set()
    for line, text in bullets(doc, "Assumptions"):
        named = ids_in(text, "H")
        listed.update(named)
        if text != "None" and (not named or any(h not in assumed for h in named)):
            errors.append(Error(doc.path, line, "SL034", text[:50]))
    for hole in holes:
        product = hole.fields.get("Phase", Field("", 0)).value.strip("`") == "product"
        if product and hole.ident in assumed and hole.ident not in listed:
            errors.append(Error(doc.path, 1, "SL034", f"{hole.ident} is assumed but not under Assumptions"))
    errors += check_open_questions(doc) + check_placeholders(doc, entries)
    return errors, entries


def build_steps(doc: Doc) -> set[str]:
    found: set[str] = set()
    for j in section(doc, "Build order"):
        match = STEP.match(doc.lines[j])
        if match:
            found.add(match.group(1))
    return found


def check_design(doc: Doc, notes: set[str], reqs: list[Entry]) -> tuple[list[Error], list[Entry]]:
    entries = parse_entries(doc, "DC")
    errors = check_sections(doc, DESIGN_SECTIONS) + check_duplicates(doc, entries)
    checks_at = section(doc, "Checks")
    before = [j for j in checks_at if not any(e.line - 1 <= j < e.end for e in entries)]
    if checks_at and not any(RUNS_IN.match(doc.lines[j]) for j in before):
        errors.append(Error(doc.path, checks_at[0], "SL036"))
    errors += check_references(doc, "N", notes, "SL005")
    errors += check_references(doc, "R", {r.ident for r in reqs}, "SL006")
    covered: set[str] = set()
    for entry in entries:
        if entry.letter == "D":
            errors += check_decision(doc, entry)
        else:
            errors += check_check(doc, entry, covered)
    for req in reqs:
        if req.ident not in covered:
            errors.append(Error("", req.line, "SL007", req.ident))
    errors += check_open_questions(doc) + check_placeholders(doc, [e for e in entries if e.letter == "C"])
    return errors, entries


def check_decision(doc: Doc, entry: Entry) -> list[Error]:
    errors: list[Error] = []
    if not entry.fields.get("Evidence", Field("", 0)).value:
        errors.append(Error(doc.path, entry.line, "SL011", entry.ident))
    if not entry.fields.get("Rejected", Field("", 0)).value:
        errors.append(Error(doc.path, entry.line, "SL012", entry.ident))
    precedent = entry.fields.get("Precedent", Field("", 0)).value
    if not (SOURCE_LINE.match(precedent) or NONE_REASON.match(precedent.lower())):
        errors.append(Error(doc.path, entry.line, "SL032", entry.ident))
    return errors


def check_check(doc: Doc, entry: Entry, covered: set[str]) -> list[Error]:
    errors: list[Error] = []
    ids = REFERENCE.findall(entry.fields["Covers"].value) if "Covers" in entry.fields else []
    reqs = [f"R-{n}" for letter, n in ids if letter == "R"]
    covered.update(reqs)
    if not reqs:
        errors.append(
            Error(
                doc.path, entry.fields["Covers"].line if "Covers" in entry.fields else entry.line, "SL008", entry.ident
            )
        )
    for name in ("Kind", "Setup", "Action", "Expected", "Fails if"):
        if not entry.fields.get(name, Field("", 0)).value:
            errors.append(Error(doc.path, entry.line, "SL009", f"{entry.ident} has no {name}"))
    kind = entry.fields.get("Kind")
    if kind and kind.value and kind.value.strip("`") not in CHECK_KINDS:
        errors.append(Error(doc.path, kind.line, "SL010", f"{entry.ident} has '{kind.value}'"))
    return errors


def lint(folder: Path, final: bool = False, verify_code: bool = False) -> tuple[list[Error], str]:
    names = NAMES
    missing = [Error(str(folder / n), 1, "SL001") for n in names if not (folder / n).is_file()]
    if missing:
        return missing, ""
    docs = {n: load(folder / n, str(folder / n)) for n in names}
    notes_doc = docs["sources/notes.md"]
    notes_errors, notes = check_notes(notes_doc)
    note_ids = {n.ident for n in notes}
    hole_errors, holes = check_holes(notes_doc, note_ids)
    input_errors, said = check_inputs(docs["sources/inputs.md"])
    hole_errors += check_user_quotes(notes_doc, holes, said)
    source_errors = input_errors + check_trajectory(docs["sources/trajectory.md"], final)
    product_errors, reqs = check_product(docs["product.md"], note_ids, holes)
    design_errors, design = check_design(docs["design.md"], note_ids, reqs)
    for error in design_errors:
        if error.code == "SL007":
            error.path = docs["product.md"].path
    change = change_of(notes_doc)
    if not change:
        notes_errors.append(Error(notes_doc.path, 1, "SL037"))
    inventory_errors, inventories = check_inventory(notes_doc, notes, build_steps(docs["design.md"]))
    notes_errors += inventory_errors
    if change in ("migration", "removal"):
        if not inventories:
            notes_errors.append(Error(notes_doc.path, 1, "SL038"))
        if not any(e.letter == "C" and e.fields.get("Kind", Field("", 0)).value.strip("`") == "rollout" for e in design):
            design_errors.append(Error(docs["design.md"].path, 1, "SL040"))
    if verify_code:
        notes_errors += check_quotes(notes_doc, notes, Path.cwd())
        design_errors += check_precedents(docs["design.md"], design, Path.cwd())
    errors = notes_errors + hole_errors + source_errors + product_errors + design_errors
    order = {str(folder / n): i for i, n in enumerate(names)}
    errors.sort(key=lambda e: (order.get(e.path, len(names)), e.line))
    checks = sum(1 for e in design if e.letter == "C")
    summary = (
        f"OK: {len(notes)} notes, {len(holes)} holes, {len(reqs)} requirements, "
        f"{len(design) - checks} decisions, {checks} checks"
    )
    return errors, summary


def build_parser() -> argparse.ArgumentParser:
    table = "\n".join(f"  {code}  {msg}. Fix: {hint}." for code, (msg, hint) in CODES.items())
    parser = argparse.ArgumentParser(
        prog="spec_lint.py",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Check a fast-spec folder (product.md, design.md, sources/notes.md, inputs.md, trajectory.md).",
        epilog=(
            "Output: file:line: CODE message, then a fix hint. Exit 0 when clean, 1 when any check fails,\n"
            "2 on a usage error (no folder, or a file is missing: SL001).\n\nCodes:\n" + table
        ),
    )
    parser.add_argument("folder", type=Path, help="the spec folder, for example specs/rate-limit")
    parser.add_argument(
        "--final",
        action="store_true",
        help="last run of the gate: the trajectory must also have a lint and a dry run entry",
    )
    parser.add_argument(
        "--verify-code",
        action="store_true",
        help="read the files that code notes and Precedent lines cite, from the current folder, and check they still hold",
    )
    parser.add_argument("--version", action="version", version=f"spec_lint {VERSION}")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    folder: Path = args.folder
    if not folder.is_dir():
        print(f"{folder}: not a folder", file=sys.stderr)
        return 2
    errors, summary = lint(folder, args.final, args.verify_code)
    if errors and all(e.code == "SL001" for e in errors):
        for error in errors:
            print(error.render(), file=sys.stderr)
        return 2
    if errors:
        for error in errors:
            print(error.render())
        print(f"{len(errors)} error(s)")
        return 1
    print(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
