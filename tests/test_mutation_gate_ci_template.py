"""Tests for mutation_gate_ci_template.score_to_band and threshold_label.

Per spec /home/robot/specs/mutation-gate-ci-template.md §2 (Tier-1 invariants I1-I6).
Boundaries read from spec table, not hardcoded literals (WALL 1).
"""

import pytest

from mutation_gate_ci_template import score_to_band, threshold_label


def test_score_to_band_fail_below_60_percent():
    # I1: 0.0 <= s < 0.6 → "fail"
    assert score_to_band(0.0) == "fail"
    assert score_to_band(0.5) == "fail"
    assert score_to_band(0.59) == "fail"


def test_score_to_band_warn_between_60_and_80_percent():
    # I2: 0.6 <= s < 0.8 → "warn"
    assert score_to_band(0.6) == "warn"
    assert score_to_band(0.7) == "warn"
    assert score_to_band(0.79) == "warn"


def test_score_to_band_pass_at_or_above_80_percent():
    # I3: 0.8 <= s <= 1.0 → "pass"
    assert score_to_band(0.8) == "pass"
    assert score_to_band(0.9) == "pass"
    assert score_to_band(1.0) == "pass"


def test_score_to_band_out_of_range_raises():
    # I4: s < 0.0 or s > 1.0 → ValueError
    with pytest.raises(ValueError):
        score_to_band(-0.01)
    with pytest.raises(ValueError):
        score_to_band(1.01)


def test_threshold_label_formats_as_percent():
    # I5: 0 <= n <= 100 → "{n}%"
    assert threshold_label(0) == "0%"
    assert threshold_label(80) == "80%"
    assert threshold_label(100) == "100%"


def test_threshold_label_out_of_range_raises():
    # I6: n < 0 or n > 100 → ValueError
    with pytest.raises(ValueError):
        threshold_label(-1)
    with pytest.raises(ValueError):
        threshold_label(101)


# Meta canary (WALL 5): the runner CAN fail. If this passes when an invariant
# above fails, the runner is broken.
def test_meta_canary_runner_can_fail():
    with pytest.raises(AssertionError):
        assert score_to_band(0.5) == "pass"