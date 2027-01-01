from datetime import date

import pytest

from chartink_abv10ma import csv_rows, markdown, merge


def test_copy_block():
    result = "2701:012398\n2612:312575,301635\n"
    before, block, after = markdown(result).split("```")
    assert block == "\n" + result
    assert "SEBI registered" in before and "SEBI registered" in after


def test_export(tmp_path):
    path = tmp_path / "export.csv"
    path.write_text("""Date,Abv 20ma,Abv 10ma
1st Jan'27,99,23.98
31st Dec'26,99,25.75
23rd Oct'26,99,6.96
22nd Oct'26,99,0.005
""")
    result = merge("2612:310001,301635\n", csv_rows(path))
    assert result == "2701:012398\n2612:312575,301635\n2610:230696,220001\n"
    assert merge(result, csv_rows(path)) == result


@pytest.mark.parametrize("values", [[], [101], [-1], [1, 2]])
def test_invalid_table(values):
    with pytest.raises(ValueError):
        merge("", [(date(2027, 1, 1), v) for v in values])
