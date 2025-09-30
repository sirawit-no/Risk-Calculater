import streamlit as st

st.set_page_config(page_title="Risk & Position Size Calculator", page_icon="📊")

st.title("📊 Position Size & Risk Calculator")

# ===== Input Section =====
balance = st.number_input("💰 Portfolio Balance (USDT)", value=300.0, step=50.0)
risk = st.number_input("⚠️ Risk of Ruin (%)", value=2.0, step=1.0)
stoploss = st.number_input("📉 Stop-loss (%)", value=0.5, step=0.25)
leverage = st.number_input("📈 Leverage (X)", value=100.0, step=5.0)

# ===== Calculation Section =====
if risk > 0:
    trades_left = int(100 / risk - 1)
else:
    trades_left = 0

risk_capital = balance * (risk / 100)

if stoploss > 0 and leverage > 0:
    position_size = (risk_capital / (stoploss / 100))
    margin_used = position_size / leverage
    loss_if_sl = position_size * (stoploss / 100)
    new_balance = balance - loss_if_sl
else:
    position_size = 0
    margin_used = 0
    loss_if_sl = 0
    new_balance = balance

# ===== Output Section =====
st.subheader("📌 Results")
st.write(f"✅ Cost: **{margin_used:,.2f} USDT**")
st.write(f"✅ Loss if Stop-loss hit: **{loss_if_sl:,.2f} USDT**")
st.write(f"✅ Balance after SL: **{new_balance:,.2f} USDT**")
st.write(f"✅ Trades Left: **{trades_left} Times**")

#st.info("💡 ปรับค่า Input ด้านบน ระบบจะแสดงผลลัพธ์ทันที")
