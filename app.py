import io
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "sample_packaging_data.csv"

st.set_page_config(
    page_title="PackVision AI",
    page_icon="📦",
    layout="wide",
)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

st.title("📦 PackVision AI")
st.caption("Sanitized academic demonstration of AI-assisted packaging information management.")

st.info(
    "This public demo uses generic sample data. It is a reference implementation, "
    "not a validated industrial computer-vision system."
)

with st.sidebar:
    st.header("Packaging lookup")

    material_category = st.selectbox(
        "Material category",
        ["All"] + sorted(df["material_category"].dropna().unique().tolist()),
    )

    container_type = st.selectbox(
        "Container type",
        ["All"] + sorted(df["container_type"].dropna().unique().tolist()),
    )

    cap_colour = st.selectbox(
        "Cap colour",
        ["All"] + sorted(df["cap_colour"].dropna().unique().tolist()),
    )

    pack_size = st.text_input("Pack size contains", placeholder="e.g. 1 L")

filtered = df.copy()

if material_category != "All":
    filtered = filtered[filtered["material_category"] == material_category]

if container_type != "All":
    filtered = filtered[filtered["container_type"] == container_type]

if cap_colour != "All":
    filtered = filtered[filtered["cap_colour"] == cap_colour]

if pack_size.strip():
    filtered = filtered[
        filtered["pack_size"].astype(str).str.contains(
            pack_size.strip(), case=False, na=False
        )
    ]

left, right = st.columns([1, 1])

with left:
    st.subheader("1. Optional image input")
    uploaded = st.file_uploader(
        "Upload a packaging reference image",
        type=["jpg", "jpeg", "png", "webp"],
    )

    if uploaded:
        image_bytes = io.BytesIO(uploaded.getvalue())
        st.image(image_bytes, caption="Reference image", use_container_width=True)
        st.warning(
            "Image understanding is not automatically validated in this demo. "
            "Use the structured filters to perform the catalogue lookup."
        )
    else:
        st.write("No image uploaded.")

with right:
    st.subheader("2. Structured master-data match")
    st.metric("Matching records", len(filtered))

    if filtered.empty:
        st.warning("No matching packaging records found.")
    else:
        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True,
        )

st.divider()

st.subheader("Conceptual AI workflow")
st.code(
    "IMAGE INPUT → IMAGE UNDERSTANDING → PACKAGING IDENTIFICATION "
    "→ MASTER-DATA MATCH → SPECIFICATION DISPLAY"
)

st.caption(
    "Future versions can replace the manual filter stage with a validated "
    "computer-vision model and confidence-based matching."
)
