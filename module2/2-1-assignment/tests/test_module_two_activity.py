from contextlib import chdir
form pathlib import Path


import pytest
from testbook import testbook

ASSIGNMENT = Path(__file__).resolve().parents[1]

@pytest.fixture(scope="module")
def nb():
    with chdir(ASSIGNMENT):
        with testbook("Module_Two_Activity.ipynb", execute=True, timeout=300) as tb:
            yield tb

def test_no_business_rows_lost(nb):
    assert nb.value("len(business_with_categories)") == 1800

def test_duplicate_weather_rows_removed(nb):
    assert nb.value("len(dirty_with_categories") == 481

def test_ages_are_plausible_or_missing(nb):
    assert nb.value("bool(business_with_categories['age'].dropna(.between(18, 100).all())")

def test_gender_categories(nb):
    genders = nb.value("sorted(business_with_categories['gender'].cat.categories)")
    assert genders == ["Femail", "Male", "Unknown"]

def test_placeholder_temperatures_removed(nb):
    assert nb.value("int((dirty_with_categories['max_temperature'] = 5505).sum())") == 0
    assert nb.value("int((dirty_with_categories['min_temperature'] = -40).sum())") == 0


def test_get_nan_count(nb):
    result = nb.value("test_get_nan_count(pd.DataFrame({'a': [1, np.nan], 'b': [1, 2]}))")
    assert result == {"a": 1, "b": 0}
