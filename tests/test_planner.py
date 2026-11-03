from mathewelt.planner import allocate, largest_remainder


def test_example_from_instructions():
    # 50 % Brüche, 30 % Division, 20 % Multiplikation bei 15 Aufgaben
    r = largest_remainder({"brueche": 50, "division": 30, "multiplikation": 20}, 15)
    assert r == {"brueche": 8, "division": 4, "multiplikation": 3}
    assert sum(r.values()) == 15


def test_default_thirds():
    assert largest_remainder({"a": 1, "b": 1, "c": 1}, 15) == {"a": 5, "b": 5, "c": 5}


def test_normalizes_and_sum_is_total():
    for total in (1, 7, 12, 15, 20):
        for w in ({"a": 70, "b": 70}, {"a": 1, "b": 2, "c": 3, "d": 4}, {"a": 33.3, "b": 33.3, "c": 33.3}):
            assert sum(largest_remainder(w, total).values()) == total


def test_zero_weight_gets_nothing():
    assert largest_remainder({"a": 1, "b": 0}, 15) == {"a": 15, "b": 0}


def test_fixed_counts():
    r, explain = allocate(15, {"a": 1, "b": 1, "c": 1}, {"a": 7})
    assert r["a"] == 7 and r["b"] + r["c"] == 8 and sum(r.values()) == 15
    assert any("Summe: 15" in e for e in explain)


def test_fixed_counts_too_many():
    r, _ = allocate(15, {"a": 1, "b": 1}, {"a": 10, "b": 10})
    assert sum(r.values()) == 15
