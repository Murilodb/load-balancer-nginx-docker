import streamlit as st
import socket
from datetime import datetime

# pega o hostname do container
hostname = socket.gethostname()

# pega horário atual
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

st.title("Load Balancer Lab")

st.write("Container que respondeu a requisição:")

st.code(hostname)

st.write("Horário da resposta:")

st.code(now)