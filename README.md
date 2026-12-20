# MVP: Autenticação de Cédulas com Machine Learning

Projeto que classifica cédulas como **verdadeiras** ou **falsificadas** a partir de 4 medidas extraídas da imagem da cédula (variância, assimetria, curtose e entropia).

O modelo foi treinado no Google Colab e é carregado por uma API em Flask, que é consumida por uma página web simples.

**Aluno:** Edison Huarancca Chunga

## Estrutura do repositório

| Pasta | Conteúdo |
|---|---|
| `notebook/` | Notebook do Colab com todo o processo de criação do modelo |
| `data/` | Dataset Banknote Authentication (UCI) usado no treino |
| `api/` | Back-end em Flask-OpenAPI3 que carrega o modelo e faz as predições |
| `api/ml/` | Modelo exportado (`modelo_cedulas.pkl`) e dados de teste |
| `front/` | Front-end em HTML, CSS e JavaScript |

## Notebook

O notebook pode ser aberto direto no Colab pelo botão **Open in Colab** no topo do arquivo `notebook/MVP_Autenticacao_Cedulas.ipynb`. O dataset é carregado por URL, então basta executar todas as células (Ambiente de execução → Executar tudo).

Modelo escolhido: **SVM com dados padronizados**, que acertou 100% das cédulas no conjunto de teste.

## Como executar a aplicação

> O modelo foi salvo com o **scikit-learn 1.6.1**, que funciona com Python de 3.9 a 3.13.

### 1. Back-end (API)

### 1. Back-end (API)

Dentro da pasta `api`, crie e ative um ambiente virtual:

```
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Linux/Mac)
```

Se você tiver mais de uma versão do Python no Windows (por exemplo, a 3.14), crie o ambiente apontando para a 3.13:

```
py -3.13 -m venv venv
```

Sempre que abrir um terminal novo, ative o ambiente de novo com `venv\Scripts\activate` antes de rodar a API ou os testes. Quando ele está ativo, aparece `(venv)` no começo da linha.

Instale as dependências:

```
pip install -r requirements.txt
```

Suba a API:

```
python app.py
```

A API fica disponível em http://127.0.0.1:5000. Ao abrir esse endereço, você é levado à documentação (escolha **Swagger**), onde dá para testar a rota `POST /prediction`.

### 2. Front-end

Com a API rodando, abra o arquivo `front/index.html` direto no navegador (dois cliques). Preencha as medidas, ou use um dos botões de exemplo, e clique em **Classificar**.

## Teste automatizado do modelo

O teste fica em `api/test_model.py` e avalia o modelo com as cédulas do conjunto de teste, que ele não viu no treino. O modelo só é aprovado se atingir os desempenhos mínimos abaixo:

| Métrica | Mínimo |
|---|---|
| Acurácia | 95% |
| Recall das falsificadas | 97% |
| Precisão das falsificadas | 95% |
| F1 | 95% |

O recall das falsificadas tem o limite mais alto porque o pior erro, nesse problema, é uma cédula falsa ser aceita como verdadeira.

Para rodar (com o ambiente virtual ativo, dentro da pasta `api`):

```
pytest -v
```

## Vídeo de apresentação

(link do vídeo)

## Fonte dos dados

Lohweg, V. (2012). Banknote Authentication. UCI Machine Learning Repository.
https://archive.ics.uci.edu/dataset/267/banknote+authentication
