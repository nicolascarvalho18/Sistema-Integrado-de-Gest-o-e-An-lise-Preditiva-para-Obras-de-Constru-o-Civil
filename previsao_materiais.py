import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

def forecast(path='materiais.csv', periods=12):
    df = pd.read_csv(path, parse_dates=['ds'])
    df = df[['ds','cement_kg']].rename(columns={'cement_kg':'y'})
    m = Prophet()
    m.fit(df)
    future = m.make_future_dataframe(periods=periods, freq='W')
    fcst = m.predict(future)
    fig = m.plot(fcst)
    plt.title('Previsão de consumo de cimento (kg)')
    plt.savefig('previsao_cimento.png')
    fcst[['ds','yhat','yhat_lower','yhat_upper']].to_csv('forecast_cimento.csv', index=False)
    print('Forecast salvo em forecast_cimento.csv e figura em previsao_cimento.png')

if __name__ == '__main__':
    forecast()