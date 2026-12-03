"""The PR health workflow and its commit-prefix rule. No model calls, no network."""

import json
import os
import re
import subprocess
import sys

import pytest

from conftest import ROOT

sys.path.insert(0, str(ROOT / "scripts"))
import check_pr  # noqa: E402

WORKFLOW = ROOT / ".github" / "workflows" / "pr-checks.yml"
SCRIPT = ROOT / "scripts" / "check_pr.py"


# --------------------------------------------------------------- the workflow file

def test_it_runs_on_pull_request_not_pull_request_target():
    text = WORKFLOW.read_text()
    assert re.search(r"^on:\n  pull_request:\n", text, re.M)
    assert "pull_request_target" not in text, "that event runs with a write token and secrets"


def test_it_reruns_when_the_description_or_labels_change():
    types = re.search(r"types: \[(.*?)\]", WORKFLOW.read_text()).group(1)
    for t in ("opened", "edited", "synchronize", "reopened", "ready_for_review", "labeled", "unlabeled"):
        assert t in types


def test_permissions_are_read_only():
    text = WORKFLOW.read_text()
    assert re.search(r"^permissions:\n  contents: read\n", text, re.M)
    assert not re.search(r":\s*write\b", text), "no write permission anywhere"


def test_the_job_is_named_pr_health():
    assert re.search(r"^    name: PR health$", WORKFLOW.read_text(), re.M)


def test_untrusted_pull_request_fields_never_appear_in_the_workflow():
    """The title, body and branch name are attacker-controlled. The script reads
    them from the event file; they must not be expanded into a shell here."""
    text = WORKFLOW.read_text()
    for field in ("pull_request.title", "pull_request.body", "head.ref", "head.label", "head_ref"):
        assert f"github.event.{field}" not in text and f"github.{field}" not in text, field


def test_every_action_is_pinned_to_a_commit_sha():
    uses = re.findall(r"uses:\s*(\S+)", WORKFLOW.read_text())
    assert uses
    for u in uses:
        assert re.fullmatch(r"[\w.-]+/[\w.-]+@[0-9a-f]{40}", u), u


def test_enforcement_is_controlled_by_a_variable_and_defaults_to_advisory():
    text = WORKFLOW.read_text()
    assert "vars.PR_HEALTH_ENFORCE" in text and '--advisory' in text
    assert re.search(r'mode="--advisory"\n\s+if \[ "\$ENFORCE" = "true" \]; then mode=""', text)


# --------------------------------------------------------------- the commit-prefix rule

@pytest.mark.parametrize("subject", [
    "[add] a thing", "[update] a thing", "[fix] a thing", "[test] cover the path",
    "fix: a thing", "docs: a thing", "ci(release): pin the actions", "feat!: a breaking change",
])
def test_both_commit_styles_are_accepted(subject):
    assert check_pr.PREFIX.match(subject)


@pytest.mark.parametrize("subject", [
    "update stuff", "fix:nospace", "wip: unknown type", "fix: ", "[wip] unknown type", "[fix]", "no prefix at all",
])
def test_bare_unknown_or_empty_subjects_are_rejected(subject):
    assert not check_pr.PREFIX.match(subject)


def finding_codes(subjects):
    commits = [(s, s) for s in subjects]
    return [f.code for f in check_pr.evaluate("t", "", [], [], commits, 5)]


def test_merge_commits_are_exempt_and_bad_subjects_are_flagged():
    assert "commit-prefix" not in finding_codes(["Merge pull request #1 from a/b", "fix: ok"])
    assert "commit-prefix" in finding_codes(["fix: ok", "did some stuff"])


# --------------------------------------------------------------- advisory vs enforcing

def make_pr_repo(tmp_path):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
    git = lambda *a: subprocess.run(["git", *a], cwd=tmp_path, env=env, check=True, capture_output=True, text=True).stdout.strip()  # noqa: E731
    git("init", "-q")
    (tmp_path / "a.txt").write_text("one\n")
    git("add", "-A")
    git("commit", "-q", "-m", "[add] base")
    base = git("rev-parse", "HEAD")
    (tmp_path / "a.txt").write_text("two\n")
    git("commit", "-q", "-am", "did some stuff")
    head = git("rev-parse", "HEAD")
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"title": "t", "body": "", "labels": [], "draft": False,
                                                  "user": {"login": "alice"}}}))
    return base, head, event


def run_check(tmp_path, *extra):
    base, head, event = make_pr_repo(tmp_path)
    return subprocess.run([sys.executable, str(SCRIPT), "--event", str(event), "--base", base, "--head", head, *extra],
                          cwd=tmp_path, capture_output=True, text=True)


def test_by_default_a_bad_pr_fails(tmp_path):
    r = run_check(tmp_path)
    assert r.returncode == 1
    assert "::error title=commit-prefix" in r.stdout


def test_advisory_mode_reports_the_same_problems_as_warnings_and_exits_zero(tmp_path):
    r = run_check(tmp_path, "--advisory")
    assert r.returncode == 0
    assert "::warning title=commit-prefix" in r.stdout and "::error" not in r.stdout
    assert "Advisory mode" in r.stdout
