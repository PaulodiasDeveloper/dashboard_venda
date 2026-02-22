# Dashboard de Vendas

Este projeto é um dashboard interativo de vendas desenvolvido com Streamlit e Plotly, ideal para análise de dados comerciais. O objetivo é fornecer visualizações rápidas e intuitivas a partir de um arquivo JSON de vendas.

### Link do Dashboard: https://dashboardvenda-ehjlgew3mnx8xhgjaoi8oy.streamlit.app/

## Funcionalidades
- Visualização de dados de vendas por período
- Gráficos interativos com Plotly
- Interface simples e responsiva via Streamlit
- Carregamento centralizado dos dados (dataset.py)

## Estrutura do Projeto
```
Dashboar_vendas/
├── app.py              # Entrypoint Streamlit
├── dataset.py          # Carregamento e tratamento dos dados
├── graficos.py         # Funções de gráficos (opcional)
├── requirements.txt    # Dependências do projeto
├── utils.py            # Funções utilitárias
├── dados/
│   └── vendas.json     # Dados de vendas (JSON)
├── pages/
│   └── dataframe.py    # Página extra (opcional)
└── README.md           # Este arquivo
```

## Instalação Local
1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/Dashboar_vendas.git
   cd Dashboar_vendas
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv .venv
   # Windows
   .\.venv\Scripts\Activate.ps1
   # Bash
   source .venv/Scripts/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

## Execução Local
Inicie o dashboard:
```bash
streamlit run app.py
```
Acesse o navegador em http://localhost:8501

## Deploy no Streamlit Cloud
1. Faça push do projeto para o GitHub.
2. Acesse [Streamlit Cloud](https://streamlit.io/cloud) e conecte seu repositório.
3. Configure o arquivo principal como `app.py`.
4. O deploy será automático após cada push.

## Observações
- Os nomes das colunas do JSON estão em português e devem ser mantidos.
- O carregamento dos dados é feito exclusivamente por `dataset.py`.
- Para adicionar novas visualizações, edite `app.py` e utilize o DataFrame `df` importado.

## Contato
Dúvidas ou sugestões? Abra uma issue ou envie um pull request.

---
Projeto desenvolvido por [Seu Nome].