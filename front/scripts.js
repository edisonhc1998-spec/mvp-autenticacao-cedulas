const API_URL = 'http://127.0.0.1:5000/prediction';

// Exemplos para facilitar o teste da aplicação
const EXAMPLES = {
  genuine: { variance: 3.5, skewness: 7.2, curtosis: -2.1, entropy: -0.6 },
  fake: { variance: -2.8, skewness: -5.9, curtosis: 7.5, entropy: -0.9 },
};

const FIELDS = ['variance', 'skewness', 'curtosis', 'entropy'];

/*
  Preenche o formulário com um dos exemplos
*/
function fillExample(type) {
  FIELDS.forEach((field) => {
    document.getElementById(field).value = EXAMPLES[type][field];
  });
}

/*
  Mostra o resultado (ou uma mensagem de erro) na tela
*/
function showResult(text, cssClass) {
  const result = document.getElementById('result');
  result.textContent = text;
  result.className = `result ${cssClass}`;
}

/*
  Envia as medidas da cédula para a API e exibe a classificação
*/
async function classifyBanknote(event) {
  event.preventDefault();

  const banknote = {};
  FIELDS.forEach((field) => {
    banknote[field] = parseFloat(document.getElementById(field).value);
  });

  try {
    const response = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(banknote),
    });

    if (!response.ok) {
      showResult('Valores inválidos. Confira os campos (aceito entre -30 e 30).', 'error');
      return;
    }

    const data = await response.json();
    const cssClass = data.prediction === 1 ? 'fake' : 'genuine';
    showResult(`Cédula ${data.label.toLowerCase()}`, cssClass);
  } catch (error) {
    showResult('Não foi possível conectar à API. Ela está rodando?', 'error');
  }
}

document.getElementById('banknote-form').addEventListener('submit', classifyBanknote);
