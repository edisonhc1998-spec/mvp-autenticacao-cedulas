"""Schemas usados para validar a entrada e documentar as respostas da API."""
from pydantic import BaseModel, Field

# Limite com folga em relação aos valores do dataset, só para barrar
# entradas absurdas antes de chegarem ao modelo
LIMIT = 30


class BanknoteSchema(BaseModel):
    """Medidas extraídas da imagem da cédula."""
    variance: float = Field(..., ge=-LIMIT, le=LIMIT)
    skewness: float = Field(..., ge=-LIMIT, le=LIMIT)
    curtosis: float = Field(..., ge=-LIMIT, le=LIMIT)
    entropy: float = Field(..., ge=-LIMIT, le=LIMIT)

    # Exemplo que aparece preenchido no Swagger (cédula verdadeira)
    model_config = {
        'json_schema_extra': {
            'example': {'variance': 3.5, 'skewness': 7.2, 'curtosis': -2.1, 'entropy': -0.6}
        }
    }


class PredictionSchema(BaseModel):
    """Resultado da classificação."""
    prediction: int
    label: str

    model_config = {
        'json_schema_extra': {'example': {'prediction': 0, 'label': 'Verdadeira'}}
    }


class ErrorSchema(BaseModel):
    """Mensagem de erro."""
    message: str
