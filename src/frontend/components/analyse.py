""" création de page ; attention, les fonction finales des pages doivent absolument s'appeler app().  
"""

import streamlit as st 

from src.backend.outils import import_data

def app() -> None:
    st.title("Analyses descriptives de bases")
    
    st.markdown("---")
    st.markdown("Affichages des premières données")

    df = import_data()
    df_head = df.head()
    
    with st.expander("Affichages des données",expanded=False):
        st.dataframe(df_head,use_container_width=True)

    return None