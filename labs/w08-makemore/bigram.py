"""Student tasks for a count-based character bigram."""

BOUNDARY = "."


def vocabulary(names):
    """Return (tuple of sorted chars with '.' first, char to integer dict)."""
    raise NotImplementedError("W08-T1: build a stable character mapping")


def counts(names, ids):
    """Return a square list of rows; increment both start and end transitions."""
    raise NotImplementedError("W08-T2: count adjacent pairs")


def probabilities(matrix, smoothing=1):
    """Add positive smoothing to each entry and normalize by row."""
    raise NotImplementedError("W08-T3: normalize each previous-character distribution")


def sample_name(probs, chars, rng, max_chars=24):
    """Sample with rng; return (generated prefix, ended_with_boundary)."""
    raise NotImplementedError("W08-T4: sample next chars with a termination guard")
