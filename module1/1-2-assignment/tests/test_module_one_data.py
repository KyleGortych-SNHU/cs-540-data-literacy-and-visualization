from pathlib import Path

import pandas as pd
import pytest

DATA = Path(__file__).resolve().parents[1] / "data"

@pytest.mark.parametrize(
    ("filename", "shape"),
    [
        ("business_data.csv.zst", (1800, 7)),
        ("Crime_Data_from_2020_to_Present.csv.zst", (1005198, 28)),
        ("NCHS_-_Leading_Causes_of_Death__United_States.csv.zst", (10868, 6)),
        ("Provisional_COVID-19_Deaths_by_Sex_and_Age.csv.zst", (137700, 16)),
        ("titanic_raw.csv.zst", (891, 12)),
        ],
)

def test_dataset_laods_with_expected_shape(filename, shape):
    df = pd.read_csv(DATA / filename, low_memory=False)
    assert df.shape == shape
