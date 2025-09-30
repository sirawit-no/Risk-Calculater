import streamlit as st

st.title("📊 Position Size & Risk Calculator")

# ===== Input Section =====
balance = st.number_input("💰 Portfolio Balance (USDT)", value=10000.0, step=100.0)
risk = st.number_input("⚠️ Risk of Ruin (%)", value=2.0, step=0.5)
stoploss = st.number_input("📉 Stop-loss (%)", value=3.0, step=0.5)
leverage = st.number_input("📈 Leverage (X)", value=10.0, step=1.0)

# ===== Calculation Section =====
# จำนวนครั้งที่เหลือ (Risk of ruin แบ่งพอร์ตเป็นกี่ส่วน)
if risk > 0:
    trades_left = int(100 / risk - 1)
else:
    trades_left = 0

# เงินที่ยอมเสี่ยงต่อการเทรด (ไม่รวม leverage)
risk_capital = balance * (risk / 100)

# Position Size (ใช้ leverage)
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
st.subheader("📌 Result")
#st.write(f"✅ Position Size: **{position_size:,.2f} USDT**")
st.write(f"✅ Cost: **{margin_used:,.2f} USDT**")
st.write(f"✅ Loss if Stop-loss hit: **{loss_if_sl:,.2f} USDT**")
st.write(f"✅ Balance after SL: **{new_balance:,.2f} USDT**")
st.write(f"✅ Trades Left: **{trades_left} Times**")
