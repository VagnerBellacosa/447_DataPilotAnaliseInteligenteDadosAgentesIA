# Validação e publicação

Testes locais: seis testes passaram, incluindo uma chamada simulada do agente. O Streamlit não estava instalado no ambiente de geração e nenhuma chamada real ao OpenRouter foi realizada.

1. Instale as dependências e execute o app conforme README.
2. Confirme os seis indicadores de referência sem filtros.
3. Selecione Casa e compare a receita do painel com a resposta a “Qual é a receita total?”. Abra os cálculos oficiais.
4. Pergunte “Qual a receita entre 2026-01-01 e 2026-03-31?” e verifique os filtros na evidência.
5. Capture prints reais do painel e chat, sem chaves ou dados pessoais. Salve-os nesta pasta e acrescente links ao README.
6. Crie um repositório público vazio `data-pilot-ai` no GitHub. Na pasta local, execute:

```bash
git init
git add .
git status
git commit -m "Implementa Data Pilot AI"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/data-pilot-ai.git
git push -u origin main
```

Substitua SEU-USUARIO pelo seu login. Confirme que `.env` não aparece no GitHub. Envie a URL do repositório na DIO.
