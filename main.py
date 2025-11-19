import yfinance as yf
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as sns

st.title("""Данные о котировках компании Apple""")  
st.write("""Apple — американская технологическая компания, основанная в 1976 году Стивом Джобсом, Стивом Возняком и Рональдом Уэйном.
Компания известна своими инновационными продуктами, включая iPhone, Mac, iPad, Apple Watch и AirPods, а также программным 
обеспечением (iOS, macOS) и сервисами (App Store, iCloud, Apple Music). Apple является одной из самых дорогих компаний в 
мире по рыночной капитализации и торгуется на бирже под тикером AAPL. Её философия emphasizes ориентирована на создание 
закрытой экосистемы устройств с премиальным дизайном и бесшовной интеграцией.""")
tickersSymbol ="AAPL"
tickerData = yf.Ticker(tickersSymbol)
tickerDf = tickerData.history(period="max")

st.title("Цены закрытия акций")
st.line_chart(tickerDf.Close)
st.title("Объём торгов")
st.line_chart(tickerDf.Volume)
