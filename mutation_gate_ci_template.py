def score_to_band(score: float) -> str:
    """Map a mutation score (0.0-1.0) to a band label.

    Bands are inclusive on the lower bound and exclusive on the upper bound
    except for the top band which is inclusive both sides.
    """
    if score < 0.0 or score > 1.0:
        raise ValueError(f"score must be in [0.0, 1.0], got {score}")
    if score < 0.5:
        return "fail"
    if score < 0.8:
        return "warn"
    return "pass"


def threshold_label(threshold_pct: int) -> str:
    """Format the threshold for human display in CI logs."""
    if threshold_pct < 0 or threshold_pct > 100:
        raise ValueError(f"threshold_pct must be in [0, 100], got {threshold_pct}")
    return f"{threshold_pct}%"