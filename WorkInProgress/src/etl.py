from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/sales.csv'
CLEAN = ROOT / 'data/sales_clean.csv'

def prepare(source=RAW, target=CLEAN):
    df = pd.read_csv(source, dtype={'order_id':str,'customer_id':str})
    required = {'order_id','customer_id','date','category','city','status','quantity','unit_price'}
    if not required.issubset(df.columns):
        raise ValueError(f'Colunas ausentes: {required-set(df.columns)}')
    df = df.drop_duplicates().copy()
    for col in ['order_id','customer_id','category','city']:
        df[col] = df[col].astype('string').str.strip()
        df[col] = df[col].replace('',pd.NA)
    df['date'] = pd.to_datetime(df['date'],format='%Y-%m-%d',errors='coerce')
    df['status'] = df['status'].astype('string').str.strip().str.lower().replace({'completed':'concluido','concluído':'concluido','cancelled':'cancelado','canceled':'cancelado','pending':'pendente'})
    for col in ['quantity','unit_price']:
        df[col] = pd.to_numeric(df[col],errors='coerce')
    df = df.dropna(subset=list(required))
    df = df[df.status.isin(['concluido','cancelado','pendente']) & (df.quantity>0) & (df.quantity%1==0) & (df.unit_price>=0)].copy()
    if df.order_id.duplicated().any():
        raise ValueError('IDs de pedido conflitantes: a base pressupõe uma linha por pedido.')
    df['revenue'] = (df.quantity*df.unit_price).round(2)
    df.to_csv(target,sep=';',decimal=',',index=False,date_format='%Y-%m-%d')
    return df

def load(path=CLEAN):
    return pd.read_csv(path,sep=';',decimal=',',parse_dates=['date'],dtype={'order_id':str,'customer_id':str})

if __name__=='__main__':
    print(f'{len(prepare())} pedidos limpos.')
