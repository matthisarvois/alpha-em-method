"""_summary_ : this Script creates the main application

Returns:
    _type_: Nothing
    _product_  : Streamlit dashboard
"""
#import des packages
import streamlit as st 

  
#imports des fonctions
from src.frontend.components import accueil, intro, analyse,aem


#Fonction main
def main() -> None:
    """ __summary__ : This funciton returns the principal application 

        __args__: Nothing
        __type__ : None
        __out__ : Dashboard streamlit
    """
    st.set_page_config("Alpha-EM algotithme",
                       layout="wide")
    
    #variables immovibles
    PAGES = {
        "Accueil": accueil,
        "Introduction et résumé du projet" : intro,
        "Analyse descriptives de la base de donées et visuels" : analyse,
        "Prise en main de l'algorithme a-EM": aem
    }
    
    #seleciton de la page
    st.sidebar.title("Navigation dans les pages")
    page = st.sidebar.selectbox("Navigation",list(PAGES.keys()))
    
    #Execution de la page
    selected_page = PAGES[page]
    selected_page.app()
    
    #On retourne rien sur la fonction
    return None

if __name__ =="__main__":
    main()