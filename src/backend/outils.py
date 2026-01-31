import streamlit as st 
import pandas as pd
from sklearn.datasets import load_wine

@st.cache_data
def import_data() -> pd.DataFrame:
    wine = load_wine()
    df = pd.DataFrame(
        wine.data,
        columns=wine.feature_names
    )
    return df

    