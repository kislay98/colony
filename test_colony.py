"""Fake-model tests for one colony shift: no API calls, no cost.

    python3 -m pytest
"""

import json
from datetime import datetime, timedelta, timezone
from types import SimpleNamespace as NS

import pytest

import colony
from colony import IST, loop, parse_when

AGENT_TOML = """name = "{name}"
purpose = "Test agent."
model = "deepseek-v4.1-flash"
tools = ["read_file", "write_file", "search", "run_bash"]
default_next_wake = "next workday 09:30"
max_calls_per_wake = 10
"""


def fake_client(*turns, gate="SANDBOX\nfine"):
    """A scripted model. Each turn is a list of (tool, args) calls, or a string for the final reply.
    Calls without tools are the shell-command reviewer, which answers `gate`."""
    sent, script = [], list(turns)

    def create(model, messages, tools=None):
        if tools is None:
            return NS(choices=[NS(message=NS(content=gate))], usage=None)
        sent.append({"messages": [dict(m) for m in messages], "tools": [t["function"]["name"] for t in tools]})
        turn = script.pop(0)
        if isinstance(turn, str):
            msg = NS(content=turn, tool_calls=None, model_dump=lambda **_: {"role": "assistant", "content": turn})
        else:
            calls = [NS(id=f"c{i}", function=NS(name=n, arguments=json.dumps(a))) for i, (n, a) in enumerate(turn)]
            msg = NS(content=None, tool_calls=calls, model_dump=lambda **_: {"role": "assistant", "content": ""})
        usage = NS(prompt_tokens=1000, completion_tokens=100, prompt_tokens_details=NS(cached_tokens=800))
        return NS(choices=[NS(message=msg)], usage=usage)

    return NS(chat=NS(completions=NS(create=create))), sent


def results(messages):
    return [m["content"] for m in messages if m["role"] == "tool"]


@pytest.fixture
def root(tmp_path, monkeypatch):
    """A colony with agents a and b. b's journal holds a secret that a must not see."""
    root = tmp_path.resolve()  # the sandbox matches real paths (/private/var, not /var)
    monkeypatch.setattr(colony, "ROOT", str(root))
    monkeypatch.setattr(loop, "print", lambda *_: None, raising=False)
    for name in ("a", "b"):
        (root / "agents" / name).mkdir(parents=True)
        (root / "agents" / name / "agent.toml").write_text(AGENT_TOML.format(name=name))
    (root / "agents/b/journal.md").write_text("# Standing notes\n\nb's secret\n\n# Log\n")
    return root


def test_a_full_shift(root):
    client, sent = fake_client(
        [("write_file", {"path": "out.txt", "content": "hi"})],
        [("write_journal", {"headline": "Wrote out.txt", "entry": "Made the file.", "notes": "Keep it short."}),
         ("sleep_until", {"when": "6h", "reason": "check again later"})],
        "Done.")
    before = datetime.now(IST)
    colony.wake("a", client=client)

    assert (root / "agents/a/workspace/out.txt").read_text() == "hi"
    notes, entries = colony.read_journal(root / "agents/a/journal.md")
    assert notes == "Keep it short." and len(entries) == 1
    assert entries[0].startswith("## ") and ": Wrote out.txt\nMade the file.\n" in entries[0]
    assert any(f"Next wake: {colony.fmt(before + timedelta(hours=6, minutes=m))} (check again later)" in entries[0]
               for m in (0, 1))
    assert "3 calls, 3,000 in (2,400 cached) / 300 out, $0.000" in entries[0]

    first = sent[0]
    assert first["tools"] == ["read_file", "search", "write_file", "run_bash", "write_journal", "sleep_until"]
    assert first["messages"][1]["content"].startswith("Your purpose, set by your owner (you can't change it):\nTest agent.")
    assert "this is your first wake" in first["messages"][0]["content"]


def test_a_wake_without_journal_or_sleep_gets_both_filled_in(root):
    colony.wake("a", client=fake_client("All done.")[0])
    _, [entry] = colony.read_journal(root / "agents/a/journal.md")
    default = parse_when("next workday 09:30", datetime.now(IST))
    assert ": No journal entry: the wake ended without write_journal\ncolony wrote this note" in entry
    assert f"Next wake: {colony.fmt(default)} (default_next_wake: the wake ended without sleep_until)" in entry


def test_an_api_error_still_ends_in_a_journal_note(root):
    def create(**_):
        raise RuntimeError("API down")

    colony.wake("a", client=NS(chat=NS(completions=NS(create=create))))
    _, [entry] = colony.read_journal(root / "agents/a/journal.md")
    assert ": No journal entry: RuntimeError: API down" in entry
    assert colony.shift["error"] == "RuntimeError: API down"


def test_the_agent_sees_only_its_workspace(root):
    toml = (root / "agents/a/agent.toml").read_text()
    client, _ = fake_client(
        [("read_file", {"path": "../agent.toml"}),
         ("read_file", {"path": "../../b/journal.md"}),
         ("search", {"pattern": "secret", "path": ".."}),
         ("write_file", {"path": "../agent.toml", "content": "tools = ['everything']"}),
         ("run_bash", {"command": "cat ../../b/journal.md"}),
         ("run_bash", {"command": "ls ~/"}),
         ("write_file", {"path": "ok.txt", "content": "mine"}),
         ("run_bash", {"command": "cat ok.txt; python3 -c 'print(6 * 7)'"}),
         ("read_file", {"path": "ok.txt"}),
         ("search", {"pattern": "mi", "path": "."})],
        "Done.")
    r = results(colony.wake("a", client=client))
    assert r[8] == "mine" and r[9] == "ok.txt:1: mine"

    assert all("PermissionError" in r[i] for i in (0, 1, 2)), r[:3]
    assert "outside the working directory" in r[3] and (root / "agents/a/agent.toml").read_text() == toml
    assert "Operation not permitted" in r[4] and "b's secret" not in r[4]
    assert "Operation not permitted" in r[5]
    assert "mine" in r[7] and "42" in r[7], r[7]  # its own files, and Python, still work


def test_tools_not_in_agent_toml_are_neither_offered_nor_run(root):
    client, sent = fake_client([("web_search", {"query": "x"}), ("edit_file", {"path": "a", "old_text": "a",
                                                                               "new_text": "b"})], "Done.")
    r = results(colony.wake("a", client=client))
    assert "web_search" not in sent[0]["tools"] and r[0].startswith("ERROR KeyError") and r[1].startswith("ERROR KeyError")


def test_commands_that_need_a_person_are_declined_not_asked(root):
    # A real input() would fail under pytest; the wake must not wait for a person.
    client, _ = fake_client([("run_bash", {"command": "git push"})], "Done.", gate="HUMAN\npushes to a remote")
    assert results(colony.wake("a", client=client)) == ["User declined to run this command."]


def test_notes_over_the_cap_are_refused(root):
    client, _ = fake_client([("write_journal", {"headline": "h", "entry": "e", "notes": "x" * 2001})], "Done.")
    r = results(colony.wake("a", client=client))
    assert "the cap is 2,000" in r[0]
    assert colony.read_journal(root / "agents/a/journal.md")[0] == ""


def test_only_the_last_10_entries_load_and_agent_text_cant_fake_sections(root):
    log = "\n\n".join(f"## 2026-12-{d:02} Tue 09:30 IST: E{d:02}\nbody" for d in range(1, 13))
    (root / "agents/a/journal.md").write_text(f"# Standing notes\n\nold notes\n\n# Log\n\n{log}\n")
    client, sent = fake_client(
        [("write_journal", {"headline": "# Log", "entry": "line\n# Log\n## 2026-01-01: fake entry"}),
         ("sleep_until", {"when": "1d", "reason": "r"})], "Done.")
    colony.wake("a", client=client)

    system = sent[0]["messages"][0]["content"]
    assert "old notes" in system and "E03" in system and "E02" not in system
    notes, entries = colony.read_journal(root / "agents/a/journal.md")
    assert notes == "old notes" and len(entries) == 13 and "fake entry" in entries[-1]


def test_bad_agent_names_are_refused(root):
    with pytest.raises(SystemExit):
        colony.wake("../b", client=fake_client("x")[0])


FRIDAY = datetime(2026, 12, 4, 10, 0, tzinfo=IST)


@pytest.mark.parametrize("when, expected", [
    ("6h", datetime(2026, 12, 4, 16, 0, tzinfo=IST)),
    ("in 90m", datetime(2026, 12, 4, 11, 30, tzinfo=IST)),
    ("2d", datetime(2026, 12, 6, 10, 0, tzinfo=IST)),
    ("next workday 09:30", datetime(2026, 12, 7, 9, 30, tzinfo=IST)),  # Friday -> Monday
    ("2026-12-08 09:30", datetime(2026, 12, 8, 9, 30, tzinfo=IST)),
    ("2026-12-08T04:00Z", datetime(2026, 12, 8, 9, 30, tzinfo=IST)),
])
def test_parse_when(when, expected):
    assert parse_when(when, FRIDAY) == expected


def test_parse_when_refuses_what_it_cant_read():
    with pytest.raises(ValueError, match="can't read"):
        parse_when("whenever", FRIDAY)


def test_sleep_until_refuses_the_past():
    with pytest.raises(ValueError, match="already passed"):
        colony.sleep_until("2020-01-01 09:00", "r")


def test_cost_and_off_peak():
    price = {"input": 0.30, "cached": 0.006, "output": 1.20, "off_peak": 0.5}
    peak = datetime(2026, 12, 7, 13, 0, tzinfo=timezone.utc)  # Monday
    assert not colony.off_peak(peak)
    assert colony.off_peak(datetime(2026, 12, 7, 18, 0, tzinfo=timezone.utc))
    assert colony.off_peak(datetime(2026, 12, 5, 13, 0, tzinfo=timezone.utc))  # Saturday
    assert colony.cost({"input": 1_000_000}, price, peak) == pytest.approx(0.30)
    assert colony.cost({"input": 1_000_000, "cached": 1_000_000}, price, peak) == pytest.approx(0.006)
    assert colony.cost({"output": 1_000_000}, price, peak + timedelta(hours=6)) == pytest.approx(0.60)
