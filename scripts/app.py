import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/cleaned/features.csv")

st.title("Financial Analytics Dashboard")

st.line_chart(df['Close'])

fig, ax = plt.subplots()

ax.plot(df['MA_10'], label='MA10')
ax.plot(df['MA_50'], label='MA50')

ax.legend()

st.pyplot(fig)