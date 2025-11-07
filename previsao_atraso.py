import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt
import os

def forecast(path='materiais.csv', periods=12):
    if not os.path.exists(path):
        print(f"Arquivo '{path}' não encontrado. Coloque o CSV na mesma pasta.")
        return

    try:
        df = pd.read_csv(path)

       
        if 'cement_kg' not in df.columns or 'ds' not in df.columns:
            print("CSV precisa ter colunas 'ds' e 'cement_kg'")
            return

       
        df['ds'] = pd.to_datetime(df['ds'], errors='coerce')
        df = df.dropna(subset=['ds'])  

       
        df = df[['ds', 'cement_kg']].rename(columns={'cement_kg':'y'})

      
        m = Prophet()
        m.fit(df)

    
        future = m.make_future_dataframe(periods=periods, freq='W')
        fcst = m.predict(future)

      
        fig = m.plot(fcst)
        plt.title('Previsão de consumo de cimento (kg)')
        plt.savefig('previsao_cimento.png')
        plt.close(fig)

        
        fcst[['ds','yhat','yhat_lower','yhat_upper']].to_csv('forecast_cimento.csv', index=False)

        print("✅ Forecast salvo em 'forecast_cimento.csv' e figura em 'previsao_cimento.png'")

    except Exception as e:
        print("Erro ao gerar forecast:", e)

if __name__ == '__main__':
    forecast()
