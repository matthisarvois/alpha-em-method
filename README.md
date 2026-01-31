# Projet d'apprentissage non supervisé

Ce projet a pour objectif d'étudier la méthode d'apprentissage non supervisée $\alpha$-EM en utilisant une interface streamlit pour rendre l'étude plus visuelle.

# Fonctionnement du projet

### Cloner le projet 

```
git clone https://gitlab-mi.univ-reims.fr/arvo0004/app-non-sup-alpha-em.git
```
Cloner le projet  et aller dans dans le dossier `app-non-sup-alpha-em`

## Installer uv si ce n'est pas déjà fait

```
pip install uv
```
## Synchroniser l'environnement virtuel

```
uv sync
```


## Faire tourner le projet 

```
uv run streamlit run src/frontend/main.py
```