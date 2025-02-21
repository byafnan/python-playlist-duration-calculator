from conftest import run_notebook

NB = "playlist_duration_calculator.ipynb"
FILLER = ["P", "a", "1", "b", "1", "c", "1"]


def summaries(out):
    """(total, average, long) for each playlist, in order."""
    lines = out.splitlines()
    result = []
    for i, line in enumerate(lines):
        if line.startswith("Total Duration"):
            total = float(line.split(":")[1].split()[0])
            average = float(lines[i + 1].split(":")[1].split()[0])
            long = int(lines[i + 2].split(":")[1])
            result.append((total, average, long))
    return result


def categories(out):
    return [l.split(":")[1].strip() for l in out.splitlines() if l.startswith("Category")]


def test_three_categories():
    out = run_notebook(NB, ["Mix", "a", "2.5", "b", "4", "Epic", "6", *FILLER, *FILLER])
    assert categories(out)[:3] == ["Short", "Normal", "Long"]
    assert summaries(out)[0] == (12.5, 4.17, 1)
    assert "Alert: 'Epic' is too long!" in out


def test_boundaries():
    out = run_notebook(NB, ["Edge", "a", "3", "b", "5", "c", "5.01", *FILLER, *FILLER])
    assert categories(out)[:3] == ["Normal", "Normal", "Long"]
    assert summaries(out)[0] == (13.01, 4.34, 1)


def test_duration_validated():
    out = run_notebook(NB, ["P", "a", "0", "1", "b", "1", "c", "1", *FILLER, *FILLER])
    assert out.count("Invalid duration! Enter a positive value.") == 1


def test_totals_reset_per_playlist():
    out = run_notebook(NB, ["A", "a", "6", "b", "6", "c", "6", *FILLER, *FILLER])
    assert summaries(out) == [(18.0, 6.0, 3), (3.0, 1.0, 0), (3.0, 1.0, 0)]
    assert out.rstrip().endswith("END OF PROGRAM")
