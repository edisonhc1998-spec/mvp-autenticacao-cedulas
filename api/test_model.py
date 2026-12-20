"""Teste de desempenho do modelo de classificação de cédulas.

Avalia o modelo com o conjunto de teste separado no notebook (cédulas que ele
não viu no treino). Se algum resultado ficar abaixo do limite definido, o teste
falha e o modelo não deve ser colocado na aplicação.

Para rodar: pytest -v
"""
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

from model.banknote_model import FEATURES, ML_DIR, load_model

TEST_DATA_PATH = ML_DIR / 'cedulas_teste.csv'

# Requisitos mínimos de desempenho.
# O recall das falsificadas tem o limite mais alto porque o pior erro
# é deixar passar uma cédula falsa como verdadeira.
MIN_ACCURACY = 0.95
MIN_RECALL_FAKE = 0.97
MIN_PRECISION_FAKE = 0.95
MIN_F1 = 0.95


@pytest.fixture(scope='module')
def predictions():
    """Carrega o modelo e o conjunto de teste e devolve (classes reais, previstas)."""
    model = load_model()
    data = pd.read_csv(TEST_DATA_PATH)
    y_true = data['classe']
    y_pred = model.predict(data[FEATURES])
    return y_true, y_pred


def test_accuracy(predictions):
    y_true, y_pred = predictions
    assert accuracy_score(y_true, y_pred) >= MIN_ACCURACY


def test_recall_fake(predictions):
    y_true, y_pred = predictions
    assert recall_score(y_true, y_pred, pos_label=1) >= MIN_RECALL_FAKE


def test_precision_fake(predictions):
    y_true, y_pred = predictions
    assert precision_score(y_true, y_pred, pos_label=1) >= MIN_PRECISION_FAKE


def test_f1(predictions):
    y_true, y_pred = predictions
    assert f1_score(y_true, y_pred, pos_label=1) >= MIN_F1
