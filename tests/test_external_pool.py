import csv

from bench.external.pool import write_blind_rows


def test_blind_rows_deduplicate_locations_and_hide_provenance(tmp_path):
    out = tmp_path / "review.csv"
    match = ("demo/pkg.py", 5)
    write_blind_rows(out, {"sentinel": [match, match], "other": [match]}, [("demo/pkg.py", 1), match])
    with out.open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    assert {(row["path"], row["line"]) for row in rows} == {("demo/pkg.py", "1"), ("demo/pkg.py", "5")}
    assert set(rows[0]) == {"id", "path", "line", "label", "type", "note"}
    assert all(not row["label"] for row in rows)
