import os
import streamlit as st
import requests

st.title("Frontend Departamento IT")

backend_url = os.getenv("BACKEND_BASE_URL", "http://backend:8000")

r = requests.get(f"{backend_url}/api/health")
st.json(r.json())
