import streamlit as st

st.title("🤖 AI Homework Helper (Electricity Edition)")

question = st.text_input("Ask me anything about circuits, math, or code!")

if question:
    if "voltage" in question.lower():
        st.write("💡 Voltage (V) = Current (I) × Resistance (R)")
        st.latex(r"V = I \times R")
    elif "code" in question.lower():
        st.code("""
# Python: Calculate Power
voltage = 230
current = 10
power = voltage * current
print(f"Power: {power} Watts")
        """, language="python")
    else:
        st.write("I'm still learning! Try asking about voltage or code examples.")