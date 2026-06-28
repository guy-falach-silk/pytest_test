"""Trivial pass + skip so the dashboard shows multiple step states from one run.
(Add a `assert False` test here temporarily if you want to see a red step too.)"""
import pytest


def test_basic_pass():
    assert 1 + 1 == 2


@pytest.mark.skip(reason="demo skip — shows SKIPPED status on the dashboard")
def test_demo_skip():
    pass


def test_demo_intentional_fail():
    # Deliberate failure to confirm the dashboard renders a FAILED step (with the
    # assertion text in the step message). Remove once you've seen it go red.
    assert 1 == 2, "intentional failure to verify FAILED status renders"
