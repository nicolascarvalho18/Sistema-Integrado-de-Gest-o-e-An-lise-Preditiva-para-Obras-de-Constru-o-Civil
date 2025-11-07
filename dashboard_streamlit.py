
import streamlit as st
import pandas as pd
import sqlite3

DB = 'dados_obra.db'

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS transacoes (id INTEGER PRIMARY KEY, data TEXT, categoria TEXT, valor REAL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS atividades (id INTEGER PRIMARY KEY, nome TEXT, planejado_end TEXT, real_end TEXT, status TEXT)''')
    conn.commit()
    conn.close()

def get_transacoes():
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query('SELECT * FROM transacoes', conn, parse_dates=['data'])
    conn.close()
    return df

def get_atividades():
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query('SELECT * FROM atividades', conn, parse_dates=['planejado_end','real_end'])
    conn.close()
    return df

init_db()
st.title('Painel de Obra - Demo')
df_trans = get_transacoes()
st.subheader('Transações')
st.write(df_trans)

st.subheader('Indicadores')
if not df_trans.empty:
    st.metric('Custo total', f'R$ {df_trans.valor.sum():.2f}')

df_ativ = get_atividades()
st.subheader('Atividades')
st.write(df_ativ)

if not df_ativ.empty:
    df_ativ['atrasada'] = pd.to_datetime(df_ativ['real_end']).fillna(pd.NaT) > pd.to_datetime(df_ativ['planejado_end'])
    st.write('Atividades possivelmente atrasadas:')
    st.write(df_ativ[df_ativ['atrasada'] == True])
