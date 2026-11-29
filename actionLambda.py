import boto3
import csv

s3 = boto3.client('s3')
bucket_s3 = 'medallion-bedrock-agent-dataknow'

def leer_csv(path):
    obj = s3.get_object(Bucket=bucket_s3, Key=path)
    return list(csv.DictReader(obj['Body'].read().decode('utf-8').splitlines()))

def consultarPronostico(params):
    filas = leer_csv('oro/pronostico_equipos_oro.csv')
    for fila in filas:
        if fila['equipo'] == params['equipo'] and fila['mes'] == params['mes']:
            return (f"El pronóstico para el equipo {params['equipo']} en {params['mes']} es: {fila['pronostico']}, "
                    f"con un intervalo del 80% entre {fila['P10']} y {fila['P90']}.")
    return "No hay pronóstico para este equipo en esta fecha Fecha máxima: 2024-02 para 2 equipos."

def consultarHistorico(params):
    filas = leer_csv('plata/historico_equipos_plata.csv')
    serie = params['serie']
    valores = []
    for fila in filas:
        if params['fecha_inicio'] <= fila['Date'] <= params['fecha_fin']:
            valores.append(float(fila[serie]))
    if len(valores) == 0:
        return "No hay datos para este equipo en este rango."
    if params['metrica'] == 'promedio':
        res = sum(valores) / len(valores)
    elif params['metrica'] == 'maximo':
        res = max(valores)
    elif params['metrica'] == 'minimo':
        res = min(valores)
    else:
        return "Metricas aceptadas: promedio, maximo, minimo"
    return f'El {params["metrica"]} de la serie {serie} entre {params["fecha_inicio"]} y {params["fecha_fin"]} es: {res}'


def lambda_handler(event, context):
    print(event)
    name = context.client_context.custom['bedrockAgentCoreToolName']
    params = event

    if name.endswith('consultarPronostico'):
        texto = consultarPronostico(params)
    elif name.endswith('consultarHistorico'):
        texto = consultarHistorico(params)
    else:
        texto = f'Unrecognized function: {name}'

    return texto
