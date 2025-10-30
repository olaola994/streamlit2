import streamlit as st

st.set_page_config(
    page_title="EN → DE Translator",
    page_icon="🌍",
    layout="centered"
)


col1, col2 = st.columns([1, 3], vertical_alignment="center")
with col1:
        st.markdown("<div style='font-size:64px; line-height:1;'>🌍</div>", unsafe_allow_html=True)
with col2:
    st.title("EN → DE Translator")
    st.caption("Tłumacz z angielskiego na niemiecki")

with st.expander("ℹ️ O aplikacji / instrukcja"):
    st.markdown(
        """
        **Do czego służy?**  
        Ta aplikacja tłumaczy tekst **z języka angielskiego na język niemiecki**,
        wykorzystując model **Hugging Face (Transformers)**.

        **Jak używać?**  
        1. Wklej lub wpisz angielski tekst w polu poniżej.  
        2. Kliknij **„Przetłumacz”**.  
        3. Otrzymasz tłumaczenie po niemiecku wraz z informacją o powodzeniu.
        """
    )

st.subheader("Tłumaczenie EN → DE")
source_text = st.text_area(
    "Wpisz tekst po **angielsku**:",
    placeholder="e.g. Today is a beautiful day to make SUML project.",
    height=160
)
btn = st.button("Przetłumacz", use_container_width=True)
max_length = 256

@st.cache_resource(show_spinner=False)
def load_pipeline():
    from transformers import pipeline
    return pipeline(
        task="translation_en_to_de",
        model="Helsinki-NLP/opus-mt-en-de"
    )

if btn:
    if not source_text.strip():
        st.error("Podaj proszę tekst po angielsku.")
    else:
        try:
            with st.status("Ładuję model i tłumaczę…", expanded=False) as status:
                translator = load_pipeline()
                status.update(label="Model załadowany. Trwa tłumaczenie…", state="running")
                output = translator(
                    source_text,
                    max_length=max_length,
                )
                translation = output[0]["translation_text"].strip()

            st.success("Tłumaczenie zakończone pomyślnie!")
            st.text_area("Wynik (DE):", translation, height=160)
            st.code(translation, language="text")
            st.toast("Sukces: przetłumaczono tekst.", icon="✅")
            st.download_button(
                "💾 Pobierz tłumaczenie (.txt)",
                data=translation,
                file_name="translation_de.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            st.error("Wystąpił błąd podczas tłumaczenia.")
            with st.expander("Szczegóły błędu"):
                st.exception(e)
            st.toast("Błąd tłumaczenia", icon="❌")

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; opacity:0.8">
        ❤️ <br/>
      <b>Nr indeksu: 29303</b>
    </div>
    """,
    unsafe_allow_html=True
)
