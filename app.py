# python -m streamlit run app.py
import uuid
import boto3
import streamlit as st

client = boto3.client(
    "bedrock-agentcore", 
    region_name="us-east-1",
    aws_access_key_id=st.secrets["aws_access_key_id"],
    aws_secret_access_key=st.secrets["aws_secret_access_key"])

def preguntar_agente(texto):
    response = client.invoke_harness(
        harnessArn='arn:aws:bedrock-agentcore:us-east-1:892667863903:harness/harness_ieqf6_dataknow-yZWggBLJl6',
        runtimeSessionId=st.session_state.session_id,
        messages=[
            {
                'role': 'user', 
                'content': [{'text': texto}]
            }
        ],
    )
    for event in response['stream']:
        if 'contentBlockDelta' in event:
            delta = event['contentBlockDelta'].get('delta', {})
            if 'text' in delta:
                yield delta['text']

st.title("Asistente DataFlow")

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []

with st.chat_message("assistant"):
    st.write("Bienvenido equipo de DataKnow ;) Pregúntame cualquier cosa del flujo de datos.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Escribe tu pregunta"):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        respuesta = st.write_stream(preguntar_agente(prompt))
    st.session_state.messages.append({"role": "assistant", "content": respuesta})