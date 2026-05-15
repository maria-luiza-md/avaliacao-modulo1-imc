import streamlit as st

st.title("calculdora iMC")
st.subheader (" meu primero programa streamlit")

altura = st.number_input (" digite a sua altura:", min_value = 0.0)
peso = st.number_input ("digite o seu peso", min_value = 0.0)

if st.button("calculadora"):
    imc = peso / altura ** 2
    st.success (f"seu imc e: {imc:.2f}")


    if imc < 18.5:
        st.error("abaixo do peso.")
   
    elif imc < 24.9:
        st.success("peso normal.")

    elif imc < 29.9:
        st.success ("Sobrepeso")

    elif imc < 34.9:
        st.error("Obesidade Grau I")

    elif imc < 39.9:
        st.error ("sobrepesobesidade grau ii")

    else:
        st.error ("obesidade grau iii ( morbida)")
