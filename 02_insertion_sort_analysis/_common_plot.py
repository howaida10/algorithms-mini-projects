"""Tiny helper: draw a plot only if matplotlib is installed. CSV is always written by callers."""
def have_matplotlib():
    try:
        import matplotlib  # noqa
        matplotlib.use("Agg")
        return True
    except ImportError:
        print("matplotlib not installed: skipping plots (CSV results are still written).")
        return False
