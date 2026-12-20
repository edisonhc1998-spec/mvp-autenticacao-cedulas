"""Carga do modelo de machine learning e classificação das cédulas."""
import pickle
from pathlib import Path

import pandas as pd

# Nomes das colunas usados no treino do modelo (notebook)
FEATURES = ['variancia', 'assimetria', 'curtose', 'entropia']

ML_DIR = Path(__file__).resolve().parent.parent / 'ml'
MODEL_PATH = ML_DIR / 'modelo_cedulas.pkl'

LABELS = {0: 'Verdadeira', 1: 'Falsificada'}


def load_model(path=MODEL_PATH):
    """Carrega o pipeline (padronização + SVM) exportado no notebook.

    O arquivo vem do próprio repositório. Nunca carregar um .pkl de
    origem desconhecida, porque o pickle pode executar código.
    """
    with open(path, 'rb') as file:
        return pickle.load(file)


def predict_banknote(model, variance, skewness, curtosis, entropy):
    """Retorna a classe prevista: 0 (verdadeira) ou 1 (falsificada)."""
    banknote = pd.DataFrame(
        [[variance, skewness, curtosis, entropy]], columns=FEATURES
    )
    return int(model.predict(banknote)[0])
