"""Schemas usados para validar a entrada e documentar as respostas da API."""
from pydantic import BaseModel, Field

# Limite com folga em relação aos valores do dataset, só para barrar
# entradas absurdas antes de chegarem ao modelo
LIMIT = 30


class BanknoteSchema(BaseModel):
    """Medidas extraídas da imagem da cédula."""
    variance: float = Field(..., ge=-LIMIT, le=LIMIT, examples=[3.5])
    skewness: float = Field(..., ge=-LIMIT, le=LIMIT, examples=[7.2])
    curtosis: float = Field(..., ge=-LIMIT, le=LIMIT, examples=[-2.1])
    entropy: float = Field(..., ge=-LIMIT, le=LIMIT, examples=[-0.6])


class PredictionSchema(BaseModel):
    """Resultado da classificação."""
    prediction: int = Field(..., examples=[0])
    label: str = Field(..., examples=['Verdadeira'])


class ErrorSchema(BaseModel):
    """Mensagem de erro."""
    message: str
