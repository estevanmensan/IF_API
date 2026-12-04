import pandas as pd
import requests
from app.calculo import converter_vento_2m

def obtemDados(past_days: int=7) -> dict:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": -24.4936, #latitude de Registro
        "longitude": -47.8436, #longitude de Registro
        "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,shortwave_radiation",
        "timezone": "America/Sao_Paulo",
        "past_days": past_days,
        "forecast_days": 1,
    }
    resp = requests.get(url, params=params, timeout=15)
    if resp.status_code == 429:
        raise requests.HTTPError(f"429 da Open-Meteo: {resp.text[:200]}", response=resp)
    resp.raise_for_status()
    print(url)
    return resp.json()


def dictDados(dados_brutos) -> pd.DataFrame:

    #variavel para armazenar o dicionário das variáveis
    hourly = dados_brutos["hourly"]

    #dataframe para os dados
    meteoDF = pd.DataFrame ({
        "timestamp": pd.to_datetime(hourly["time"]),
        "temperatura": hourly["temperature_2m"],
        "umidade_relativa": hourly["relative_humidity_2m"],
        "vento_10m": hourly["wind_speed_10m"],
        "radiacao_wm2": hourly["shortwave_radiation"],
    })
    
    #transforma o U_10m em U_2m (velocidade do vento // wind speed)
    meteoDF["vento_2m"] = meteoDF["vento_10m"].apply(converter_vento_2m)

    #tratamento de lacunas
    colunas_numericas = ["temperatura", "umidade_relativa", 
                        "vento_2m", "radiacao_wm2"]
    meteoDF[colunas_numericas] = meteoDF[colunas_numericas].interpolate(method="linear").bfill().ffill()
    """
    O interpolate irá interpolar os valores que estiverem nulos na lista
    .bfill (Backward fill): em casos onde o valor nulo está no começo da série, este comando "olha pra frente"
                    e copia o próximo valor válido
    .ffill (Forward fill): quando o nulo está no final, o comando "olha para trás" e repete o último
                    valor válido pra frente
    """
    return meteoDF



"""
#função para agregar a série horária em valores diários, nas unidades da equação 
#agrupar (por dia) e agregar (resumir cada grupo para uma única variavel)

lambda serie: serie.mean()*3600*24/1_000_000) -> converete W/m² para MJ/m²/dia
lambda = função anônima escrita em uma única linha
seria.mean = calcula a radiação média em W/m²
"""

def agregar_diario(meteoDF: pd.DataFrame)->pd.DataFrame:  
    meteoDF = meteoDF.copy() #cria cópia do dataframe, garantindo o dataframe original intacto
    meteoDF["data"] = meteoDF["timestamp"].dt.date #coluna data descartando a hora do 'timestamp'


    diario = meteoDF.groupby("data").agg(  #groupby = separa o dataframe em grupos; a data vira o índice do DataFrame
        temperatura = ("temperatura", "mean"),
        umidade_rel = ("umidade_relativa", "mean"),
        vento_2m = ("vento_2m", "mean"),
        radiacao_mj = ("radiacao_wm2", lambda serie: serie.mean()*3600*24/1_000_000), #conversão da unidade de medida da radiacao
    ).reset_index() #transforma o data em uma coluna comum

    return diario


