import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import io, csv, tempfile
from analyzer import load_csv, numeric_columns, summary


def make_csv(rows):
    tmp = tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False, newline='')
    writer = csv.DictWriter(tmp, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
    tmp.close()
    return tmp.name


def test_load():
    path = make_csv([{"a": "1", "b": "x"}, {"a": "2", "b": "y"}])
    rows = load_csv(path)
    assert len(rows) == 2
    os.unlink(path)


def test_numeric_columns():
    rows = [{"x": "1.0", "label": "foo"}, {"x": "2.5", "label": "bar"}]
    assert numeric_columns(rows) == ["x"]


if __name__ == "__main__":
    test_load()
    test_numeric_columns()
    print("All tests passed.")
