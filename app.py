import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(page_title="System Magazynowy", layout="centered")

st.title("📦 Prosty System Magazynowy (Etap 1)")
st.write("Aplikacja demonstracyjna dla studentów logistyki. Dane są przechowywane wyłącznie w pamięci sesji.")

# Inicjalizacja danych w st.session_state (wykonywana tylko raz na sesję)
if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

# Formularz do obsługi przyjęć i wydań
with st.form("formularz_operacji", clear_on_submit=False):
    st.subheader("Dodaj lub wydaj towar")
    
    # Dane wejściowe od użytkownika
    towar_input = st.text_input("Nazwa towaru:", placeholder="np. Smartfon XYZ")
    ilosc_input = st.number_input("Ilość:", min_value=1, step=1, value=1)
    operacja = st.selectbox("Typ operacji:", ["Przyjęcie", "Wydanie"])
    
    submit_button = st.form_submit_button("Wykonaj operację")

# Przetwarzanie formularza po kliknięciu przycisku
if submit_button:
    if not towar_input.strip():
        st.error("Nazwa towaru nie może być pusta!")
    else:
        try:
            if operacja == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], towar_input, ilosc_input
                )
                st.success(f"Pomyślnie przyjęto {ilosc_input} szt. towaru: '{towar_input.strip()}'")
            elif operacja == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], towar_input, ilosc_input
                )
                st.success(f"Pomyślnie wydano {ilosc_input} szt. towaru: '{towar_input.strip()}'")
        except ValueError as e:
            # Wyświetlenie błędu zgłoszonego przez logikę biznesową
            st.error(str(e))

# Prezentacja aktualnej tabeli stanów magazynowych
st.subheader("Aktualny stan magazynu")
st.dataframe(st.session_state["towary"], use_container_width=True, hide_index=True)

