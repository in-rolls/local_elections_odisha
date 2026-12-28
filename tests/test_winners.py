import pandas as pd
import pytest

from local_elections_odisha.parse.winners import drop_reprinted


def test_same_gp_and_winner_elsewhere_are_not_reprints():
    rows = pd.DataFrame(
        {
            "year": [2017, 2017],
            "district": ["A", "B"],
            "gram_panchayat": ["East", "East"],
            "winner": [None, None],
            "source_page": [1, 1],
            "source_row": [2, 2],
        }
    )
    kept, dropped = drop_reprinted(rows)
    assert kept.equals(rows)
    assert dropped.empty


def test_changed_reprint_stops_the_build():
    rows = pd.DataFrame(
        {
            "year": [2022],
            "district": ["Bhadrak"],
            "gram_panchayat": ["East"],
            "winner": ["A"],
            "source_page": [32],
            "source_row": [4],
        }
    )
    with pytest.raises(ValueError, match="reprints"):
        drop_reprinted(rows)
