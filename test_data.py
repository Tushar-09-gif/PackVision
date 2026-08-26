from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parents[1] / "data" / "sample_packaging_data.csv"

def test_sample_data_exists():
    assert DATA_PATH.exists()

def test_required_columns_exist():
    df = pd.read_csv(DATA_PATH)
    required = {
        "material_code",
        "brand",
        "pack_size",
        "container_type",
        "cap_colour",
        "material_category",
        "cfb_size_mm",
        "qty_per_cfb",
        "label_type",
    }
    assert required.issubset(df.columns)

def test_sample_data_is_sanitized_demo_data():
    df = pd.read_csv(DATA_PATH)
    assert df["material_code"].astype(str).str.startswith("DEMO-").all()
