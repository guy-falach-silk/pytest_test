"""Trivial pass + skip so the dashboard shows multiple step states from one run.
(Add a `assert False` test here temporarily if you want to see a red step too.)"""
import pytest


def test_basic_pass():
    assert 1 + 1 == 2


@pytest.mark.skip(reason="demo skip — shows SKIPPED status on the dashboard")
def test_demo_skip():
    pass
