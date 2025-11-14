# app.py — minimal smoke test
import time
import streamlit as st

print("STARTING app — top of file")      # appears in deploy logs
st.write("Reached Streamlit import")     # appears in UI if UI renders

st.title("Health check — minimal app")
st.write("If you see this, Streamlit launched successfully.")

# quick simulated startup to see logs clearly
print("Before short sleep")
time.sleep(1)
print("After short sleep — exiting")
