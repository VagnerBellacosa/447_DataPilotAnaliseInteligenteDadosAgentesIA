import pandas as pd

def scope(df, category=None, start=None, end=None):
    if category:
        if category not in df.category.unique():
            raise ValueError('Categoria inexistente no filtro atual.')
        df = df[df.category==category]
    if start and end and pd.Timestamp(start)>pd.Timestamp(end):
        raise ValueError('Período invertido.')
    if start: df = df[df.date>=pd.Timestamp(start)]
    if end: df = df[df.date<pd.Timestamp(end)+pd.Timedelta(days=1)]
    return df

def completed(df): return df[df.status=='concluido']
def revenue(df): return round(float(completed(df).revenue.sum()),2)
def orders(df): return int(completed(df).order_id.nunique())
def customers(df): return int(completed(df).customer_id.nunique())
def ticket(df): return round(revenue(df)/orders(df),2) if orders(df) else 0.0
def per_customer(df): return round(revenue(df)/customers(df),2) if customers(df) else 0.0
def cancellation(df): return round(100*df.loc[df.status=='cancelado','order_id'].nunique()/df.order_id.nunique(),2) if len(df) else 0.0

def monthly(df):
    d=completed(df).copy(); d['month']=d.date.dt.strftime('%Y-%m')
    return d.groupby('month',as_index=False).revenue.sum().round(2)

def top_cities(df):
    return completed(df).groupby('city',as_index=False).revenue.sum().sort_values(['revenue','city'],ascending=[False,True]).head(5).round(2)
