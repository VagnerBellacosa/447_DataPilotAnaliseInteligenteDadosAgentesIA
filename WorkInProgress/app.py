import streamlit as st
import plotly.express as px
from src.etl import load, prepare, CLEAN
from src import metrics as m
from src.agent import ask
st.set_page_config(page_title='Data Pilot AI',page_icon='📊',layout='wide')
@st.cache_data
def data():
    if not CLEAN.exists(): prepare()
    return load()
def brl(v): return 'R$ '+f'{v:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
st.title('📊 Data Pilot AI')
st.caption('Bellacosa Mainframe | Python calcula, IA interpreta')
df=data()
menu=st.sidebar.radio('Menu',['Painel de vendas','Converse com os dados'])
category=st.sidebar.selectbox('Categoria',['Todas']+sorted(df.category.unique().tolist()))
f=m.scope(df,category=None if category=='Todas' else category)
if st.session_state.get('category')!=category:
    st.session_state.history=[]; st.session_state.category=category
if menu=='Painel de vendas':
    cols=st.columns(3)
    for col,(label,val) in zip(cols,[('Receita',brl(m.revenue(f))),('Pedidos',m.orders(f)),('Ticket médio',brl(m.ticket(f)))]): col.metric(label,val)
    cols=st.columns(3)
    for col,(label,val) in zip(cols,[('Clientes únicos',m.customers(f)),('Cancelamento',f'{m.cancellation(f):.2f}%'),('Receita por cliente',brl(m.per_customer(f)))]): col.metric(label,val)
    st.plotly_chart(px.bar(m.monthly(f),x='month',y='revenue',title='Receita mensal',labels={'month':'Mês','revenue':'Receita (R$)'}),use_container_width=True)
    st.plotly_chart(px.bar(m.top_cities(f),x='city',y='revenue',title='Top 5 cidades',labels={'city':'Cidade','revenue':'Receita (R$)'}),use_container_width=True)
else:
    st.info('Exemplo: Qual foi a receita entre 2026-01-01 e 2026-03-31?')
    for item in st.session_state.history:
        with st.chat_message(item['role']):
            st.write(item['content'])
            if item.get('evidence'):
                with st.expander('Cálculos oficiais do Python'): st.json(item['evidence'])
    if q:=st.chat_input('Pergunte sobre as vendas'):
        with st.chat_message('user'): st.write(q)
        with st.chat_message('assistant'):
            try:
                with st.spinner('Consultando métricas...'): answer,evidence=ask(f,q,st.session_state.history)
            except Exception as exc:
                answer,evidence=f'Não foi possível consultar o agente ({type(exc).__name__}). Confira a configuração e tente novamente.',[]
            st.write(answer)
            if evidence:
                with st.expander('Cálculos oficiais do Python',expanded=True): st.json(evidence)
        st.session_state.history.extend([{'role':'user','content':q},{'role':'assistant','content':answer,'evidence':evidence}])
