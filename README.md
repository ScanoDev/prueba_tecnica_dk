# Prueba técnica DataKnow

Proyección de costos de dos equipos de construcción con un agente de IA en AWS que responde preguntas sobre los resultados

**App desplegada:** https://agente-dataflow.streamlit.app

## Contenido del repositorio

| Carpeta | Contenido |
|---|---|
| notebook/ | Limpieza, análisis exploratorio, modelo y validación |
| Datos/ | Datos originales y procesados (medallion) |
| lambda/ | Código Lambda que consulta el pronóstico y el histórico en S3 |
| informe/ | Informe del caso en PDF y word|
| arquitectura/ | Diagramas de la arquitectura actual y la propuesta |
| app.py | Frontend en Streamlit que conversa con el agente |

## Ejecutar el notebook

Abre notebook/PruebaTecnica_DataKnow.ipynb en Google Colab o local y ejecuta las celdas en orden. Los datos se leen desde la carpeta Datos/.  
Es muy importante utilizar las rutas correctas, en mi caso fueron "../Datos/ruta".

## Ejecutar la app en local

El agente vive en Amazon Bedrock AgentCore, por lo que la app necesita credenciales de AWS.

1. Clona el repositorio e instala las dependencias:
```
git clone https://github.com/ScanoDev/prueba_tecnica_dk.git
cd prueba_tecnica_dk
pip install -r requirements.txt
pip install -r notebook/requirements.txt
```
2. Crea el archivo .streamlit/secrets.toml con las credenciales:
```
aws_access_key_id="llave"
aws_secret_access_key="secreto"
```
La llave y el secreto fueron enviados por correo al equipo de DataKnow.

3. Ejecuta la app:
```
python -m streamlit run app.py
```

## Arquitectura

Los datos se organizan en S3 con arquitectura medallion (bronze, plata y oro). Un agente en Amazon Bedrock AgentCore que utiliza el modelo Nova 2 Lite usa un gateway con tres herramientas, una Lambda que consulta el pronóstico y el histórico, una base de conocimiento con el informe y búsqueda web. La app de Streamlit invoca al agente.  
Todos los códigos utilizados en AWS se encuentran en este repositorio.

## IA convencional vs agente

Un modelo de IA convencional responde con lo que aprendió al momento de ser entrenado y tampoco actúa por su cuenta o utiliza herramientas personalizables. En cambio, el agente decide de forma autónoma qué herramienta usar según la pregunta. En este caso, el agente acude al lambda si la pregunta tiene que ver con pronóstico o datos históricos, si tiene que ver con búsqueda en la web lo hace por sí solo, y si tiene que ver con el contexto o metodología utiliza el knowledge base.

## Imágenes del modelo funcionando

Las imágenes de cómo se comporta el modelo se encuentran en el archivo images/  

**Saludo**
![Saludo](images/general.png)
-------------  
**Pronóstico**
![Pronóstico](images/pronostico.png)
-------------  
**Consulta del histórico**
![Histórico](images/historico.png)
-------------  
**Pregunta sobre el informe**
![Informe](images/informe.png)
-------------  
**Explicación desde el contexto del modelo**
![Contexto](images/contexto.png)
-------------  
**Búsqueda web**
![Web](images/web.png)
-------------  
**Pronóstico + búsqueda web**
![Combinada](images/combinada.png)
-------------  
**Fecha fuera del pronóstico**
![Fuera de rango](images/noRango.png)
-------------  
