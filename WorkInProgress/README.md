# Data Pilot AI — Bellacosa Mainframe

Projeto educacional do bootcamp Santander — Dados com Python e IA (DIO).
Autor: Vagner Renato Bellacosa.

## Objetivo
Dashboard de vendas com dois menus: painel e conversa em português. Pandas calcula; OpenRouter seleciona ferramentas e explica. Os resultados oficiais ficam visíveis abaixo da resposta, pois um LLM ainda pode interpretar incorretamente um cálculo.

## Dados
`data/sales.csv` é uma base sintética demonstrativa, não a planilha do expert. Contém uma linha por pedido, IDs fictícios, datas ISO, categoria, cidade, status, quantidade e preço unitário. Há 121 linhas de dados, incluindo uma duplicata; após ETL restam 120 pedidos. O ETL normaliza status, elimina duplicatas exatas e linhas inválidas, rejeita IDs conflitantes e calcula receita. `data/sales_clean.csv` usa separador `;` e decimal `,`. Para usar outra base, adapte os nomes e o formato em `src/etl.py`.

## Instalação (Python 3.11+)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -m src.etl
python -m pytest -q
streamlit run app.py
```
Linux/macOS: use `source .venv/bin/activate` e `cp .env.example .env`.
Edite `.env` com sua chave obtida em https://openrouter.ai/keys. Modelo inicial: `openrouter/free`. O painel funciona sem chave; o chat requer conexão e modelo com suporte a tools. Limites e disponibilidade podem variar. Não publique a chave. Após alterar os dados, execute o ETL novamente e reinicie o app.

## Ferramentas
| Nome | Cálculo |
|---|---|
| receita_total | Soma da receita concluída |
| total_pedidos | Pedidos concluídos distintos |
| ticket_medio | Receita / pedidos concluídos |
| clientes_unicos | Clientes distintos com pedidos concluídos |
| taxa_cancelamento | Cancelados / todos os pedidos, incluindo pendentes, × 100 |
| receita_por_cliente | Receita / clientes únicos concluídos |
| receita_mensal | Receita concluída por mês |
| top_cidades | Cinco cidades por receita concluída |

Todas aceitam filtros opcionais `category`, `start`, `end` (datas ISO inclusivas), dentro da categoria selecionada na interface. Divisões sem denominador retornam zero. Cancelamento usa todos os pedidos por definição; não apenas concluídos. Valores monetários usam float arredondado para fins didáticos; sistemas financeiros de produção devem preferir centavos inteiros ou Decimal.

## Melhorias
Receita média por cliente, ranking de cidades, ferramentas parametrizadas por período e documentação com testes. O agente usa uma lista explícita de funções permitidas, sem eval ou execução arbitrária. A API recebe perguntas e agregados, não a base completa. Não envie informações sensíveis nas perguntas.

## Resultado de referência (sem filtro)
Receita R$ 49.495,50; 96 pedidos concluídos; ticket R$ 515,58; 39 clientes únicos; cancelamento 12,50%; receita por cliente R$ 1.269,12.

## Estrutura
- `app.py`: interface Streamlit.
- `src/etl.py`: limpeza e leitura.
- `src/metrics.py`: funções compartilhadas entre painel e chat.
- `src/agent.py`: chamadas HTTP, ferramentas e evidências.
- `data/`: CSV bruto e limpo.
- `tests/test_metrics.py`: testes de métricas e agente simulado.
- `docs/validacao.md`: roteiro de evidências e publicação.

## Referências
- https://openrouter.ai/openrouter/free
- https://openrouter.ai/docs/guides/features/tool-calling
- https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart
- https://pandas.pydata.org/docs/
