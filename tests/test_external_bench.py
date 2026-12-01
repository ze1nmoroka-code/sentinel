from bench.external.run import bootstrap, manifest, score


def test_external_fixture_manifest():
    manifest()


def test_location_type_and_duplicate_matches_are_counted_separately():
    labels = [
        {"file": "a.txt", "line": 1, "type": "uri"},
        {"file": "a.txt", "line": 2, "type": None},
        {"file": "b.txt", "line": 3, "type": "uri"},
    ]
    predictions = [
        ("a.txt", 1, "wrong-rule"),
        ("a.txt", 1, "wrong-rule"),
        ("a.txt", 2, "wrong-rule"),
    ]
    assert score(labels, predictions) == (1, 1, 1, 1)
    assert score(labels, predictions + [("a.txt", 1, "URI")]) == (1, 1, 1, 0)


def test_group_bootstrap_resamples_whole_counts():
    assert bootstrap([(2, 0, 0), (2, 0, 0)]) == [[1, 1], [1, 1], [1, 1]]
