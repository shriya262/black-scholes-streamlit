import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from bs_model import option_prices, greeks

st.set_page_config(page_title="Black–Scholes Model", layout="wide")
st.title("📈 Black–Scholes Option Pricing & Greeks")

st.sidebar.header("Input Parameters")

if st.sidebar.button("Load NIFTY Preset"):
    st.session_state.S = 25665.0
    st.session_state.K = 25650.0
    st.session_state.T = 0.0356
    st.session_state.r = 0.0665
    st.session_state.sigma = 0.0813

S = st.sidebar.number_input("Spot Price (S)", value=st.session_state.get("S", 25665.0))
K = st.sidebar.number_input("Strike Price (K)", value=st.session_state.get("K", 25650.0))
T = st.sidebar.number_input("Time to Maturity (years)", value=st.session_state.get("T", 0.0356))
r = st.sidebar.number_input("Risk-Free Rate (r)", value=st.session_state.get("r", 0.0665))

sigma = st.sidebar.slider("Volatility (σ)", 0.05, 0.30, st.session_state.get("sigma", 0.0813), 0.005)

call, put = option_prices(S, K, T, r, sigma)
delta_c, delta_p, gamma, vega, theta = greeks(S, K, T, r, sigma)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Option Prices")
    st.metric("Call Price", f"₹ {call:.2f}")
    st.metric("Put Price", f"₹ {put:.2f}")

with col2:
    st.subheader("Greeks")
    st.write(f"Delta (Call): {delta_c:.4f}")
    st.write(f"Delta (Put): {delta_p:.4f}")
    st.write(f"Gamma: {gamma:.6f}")
    st.write(f"Vega (per 1%): {vega:.2f}")
    st.write(f"Theta (per day): {theta:.2f}")

st.subheader("Sensitivity Analysis")

vol_range = np.linspace(0.05, 0.30, 50)
call_vol = [option_prices(S, K, T, r, v)[0] for v in vol_range]

fig1, ax1 = plt.subplots()
ax1.plot(vol_range, call_vol)
ax1.set_xlabel("Volatility")
ax1.set_ylabel("Call Price")
ax1.set_title("Call Price vs Volatility")
st.pyplot(fig1)

spot_range = np.linspace(S * 0.9, S * 1.1, 50)
call_spot = [option_prices(s, K, T, r, sigma)[0] for s in spot_range]

fig2, ax2 = plt.subplots()
ax2.plot(spot_range, call_spot)
ax2.set_xlabel("Spot Price")
ax2.set_ylabel("Call Price")
ax2.set_title("Call Price vs Spot")
st.pyplot(fig2)
