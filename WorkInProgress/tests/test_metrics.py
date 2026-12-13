import pandas as pd
from src import metrics as m
from src.agent import execute, ask
from src.etl import load
import pytest

@pytest.fixture
def df():
    return pd.DataFrame({'order_id':['1','2','3'],'customer_id':['A','A','B'],'date':pd.to_datetime(['2026-01-01','2026-02-01','2026-02-02']),'category':['Casa','Casa','Casa'],'city':['Itatiba','Campinas','Itatiba'],'status':['concluido','concluido','cancelado'],'revenue':[100.,200.,500.]})

def test_metrics(df):
    assert m.revenue(df)==300 and m.orders(df)==2 and m.customers(df)==1
    assert m.ticket(df)==150 and m.per_customer(df)==300 and m.cancellation(df)==33.33

def test_scope(df):
    assert m.revenue(m.scope(df,start='2026-02-01'))==200
    assert m.revenue(m.scope(df,end='2026-01-01'))==100

def test_empty(df):
    assert m.ticket(df.iloc[:0])==0 and m.cancellation(df.iloc[:0])==0

def test_tool(df):
    assert execute(df,'receita_total',{})['value']==300
    with pytest.raises(ValueError): execute(df,'eval',{})

def test_clean():
    df=load(); assert len(df)==120 and df.order_id.is_unique
    assert set(df.status)<= {'concluido','cancelado','pendente'}

def test_agent_mock(df,monkeypatch):
    messages=iter([{'role':'assistant','tool_calls':[{'id':'x','type':'function','function':{'name':'receita_total','arguments':'{}'}}]}, {'role':'assistant','content':'Receita de R$ 300.'}])
    monkeypatch.setattr('src.agent.request',lambda _:next(messages))
    answer,evidence=ask(df,'Qual a receita?')
    assert evidence[0]['value']==300 and '300' in answer
