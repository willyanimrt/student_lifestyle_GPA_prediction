import math
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Prediksi IPK Mahasiswa",
    page_icon="🎓",
    layout="wide",
)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "best_rf_model.pkl"

FEATURES = [
    "Study_Hours_Per_Day",
    "Extracurricular_Hours_Per_Day",
    "Sleep_Hours_Per_Day",
    "Social_Hours_Per_Day",
    "Physical_Activity_Hours_Per_Day",
]

FEATURE_LABELS = {
    "Study_Hours_Per_Day": "Durasi belajar",
    "Extracurricular_Hours_Per_Day": "Aktivitas ekstrakurikuler",
    "Sleep_Hours_Per_Day": "Durasi tidur",
    "Social_Hours_Per_Day": "Aktivitas sosial",
    "Physical_Activity_Hours_Per_Day": "Aktivitas fisik",
}


@st.cache_resource
def load_model(path):
    return joblib.load(path)


st.title("🎓 Prediksi IPK Mahasiswa")
st.write(
    "Demo prediksi IPK berdasarkan pola aktivitas harian "
    "menggunakan model **Random Forest Regression**."
)

st.info(
    "Aplikasi ini merupakan demo machine learning. Hasil prediksi adalah "
    "estimasi berdasarkan pola pada dataset, bukan nilai IPK resmi atau "
    "jaminan hasil akademik."
)

if not MODEL_PATH.exists():
    st.error(
        "File `best_rf_model.pkl` tidak ditemukan. Pastikan file model "
        "berada di folder yang sama dengan `app.py`."
    )
    st.stop()

try:
    model = load_model(str(MODEL_PATH))
except Exception as exc:
    st.error(f"Model gagal dimuat: {exc}")
    st.stop()

if list(getattr(model, "feature_names_in_", [])) != FEATURES:
    st.error(
        "Urutan atau nama fitur pada model tidak sesuai dengan aplikasi. "
        "Periksa kembali model yang digunakan."
    )
    st.stop()

st.subheader("Performa Model")
m1, m2, m3 = st.columns(3)
m1.metric("MAE", "0.1729")
m2.metric("RMSE", "0.2149")
m3.metric("R² Score", "0.5054")
st.caption("Metrik merupakan hasil evaluasi optimized model pada data testing di notebook.")

st.divider()
st.subheader("Masukkan Pola Aktivitas Harian")
st.write("Masukkan durasi aktivitas dalam jam per hari. Total harus tepat 24 jam.")

with st.form("prediction_form"):
    left, right = st.columns(2)

    with left:
        study = st.number_input(
            "Durasi belajar (jam/hari)", 5.0, 10.0, 7.5, 0.1
        )
        extracurricular = st.number_input(
            "Aktivitas ekstrakurikuler (jam/hari)", 0.0, 4.0, 2.0, 0.1
        )
        sleep = st.number_input(
            "Durasi tidur (jam/hari)", 5.0, 10.0, 7.5, 0.1
        )

    with right:
        social = st.number_input(
            "Aktivitas sosial (jam/hari)", 0.0, 6.0, 2.5, 0.1
        )
        physical = st.number_input(
            "Aktivitas fisik (jam/hari)", 0.0, 13.0, 4.5, 0.1
        )

    total = study + extracurricular + sleep + social + physical
    st.metric("Total aktivitas harian", f"{total:.1f} / 24 jam")
    submitted = st.form_submit_button(
        "Prediksi IPK", type="primary", use_container_width=True
    )

if submitted:
    if not math.isclose(total, 24.0, abs_tol=0.01):
        st.warning(
            f"Total aktivitas adalah {total:.1f} jam. "
            "Sesuaikan input hingga totalnya tepat 24 jam."
        )
    else:
        input_df = pd.DataFrame(
            [[study, extracurricular, sleep, social, physical]],
            columns=FEATURES,
        )
        try:
            prediction = float(model.predict(input_df)[0])
            st.success("Prediksi berhasil dibuat!")
            st.subheader("Hasil Prediksi")
            st.metric("Estimasi IPK", f"{prediction:.2f} / 4.00")

            with st.expander("Lihat detail input"):
                detail = pd.DataFrame(
                    {
                        "Aktivitas": [FEATURE_LABELS[c] for c in FEATURES],
                        "Durasi (jam/hari)": input_df.iloc[0].tolist(),
                    }
                )
                st.dataframe(detail, hide_index=True, use_container_width=True)
        except Exception as exc:
            st.error(f"Terjadi kesalahan saat prediksi: {exc}")

st.divider()
st.subheader("Faktor yang Digunakan Model")

importance = pd.DataFrame(
    {
        "Aktivitas": [FEATURE_LABELS[c] for c in FEATURES],
        "Importance": model.feature_importances_,
    }
).sort_values("Importance", ascending=True)

st.bar_chart(importance.set_index("Aktivitas"), horizontal=True)
st.caption(
    "Feature importance menunjukkan kepentingan relatif fitur dalam prediksi, "
    "bukan hubungan sebab-akibat."
)

st.divider()
st.caption(
    "Student Lifestyle & GPA Prediction | Random Forest Regression"
)
