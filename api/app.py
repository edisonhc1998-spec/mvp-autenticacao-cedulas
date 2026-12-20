"""API que serve o modelo de classificação de cédulas."""
from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model import LABELS, load_model, predict_banknote
from schemas import BanknoteSchema, ErrorSchema, PredictionSchema

info = Info(title='API de Autenticação de Cédulas', version='1.0.0')
app = OpenAPI(__name__, info=info)
CORS(app)

docs_tag = Tag(name='Documentação', description='Documentação da API (Swagger)')
prediction_tag = Tag(name='Predição', description='Classificação de cédulas com o modelo treinado')

# O modelo é carregado uma vez só, quando a API sobe
model = load_model()


@app.get('/', tags=[docs_tag])
def home():
    """Redireciona para a documentação da API."""
    return redirect('/openapi')


@app.post(
    '/prediction',
    tags=[prediction_tag],
    responses={'200': PredictionSchema, '400': ErrorSchema},
)
def predict(body: BanknoteSchema):
    """Classifica uma cédula como verdadeira ou falsificada.

    Recebe as 4 medidas extraídas da imagem da cédula e devolve a classe
    prevista pelo modelo (0 = verdadeira, 1 = falsificada).
    """
    try:
        prediction = predict_banknote(
            model, body.variance, body.skewness, body.curtosis, body.entropy
        )
    except Exception:
        return {'message': 'Não foi possível classificar a cédula.'}, 400

    return {'prediction': prediction, 'label': LABELS[prediction]}, 200


if __name__ == '__main__':
    app.run(port=5000)
