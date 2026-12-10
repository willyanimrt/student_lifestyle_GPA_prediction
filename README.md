# **Student Lifestyle GPA Prediction**

## 📌 Project Overview
Project ini bertujuan untuk memprediksi Grade Point Average (GPA) atau Indeks Prestasi Kumulatif (IPK) mahasiswa berdasarkan pola gaya hidup sehari-hari menggunakan pendekatan Machine Learning.Algoritma yang digunakan adalah Random Forest Regression untuk menganalisis hubungan antara aktivitas harian mahasiswa dengan performa akademik. Model dikembangkan untuk memprediksi nilai GPA berdasarkan beberapa faktor gaya hidup serta mengidentifikasi fitur yang paling berpengaruh terhadap hasil prediksi.

## 🎯 Project Objectives
* Membangun model Machine Learning untuk memprediksi GPA mahasiswa berdasarkan pola gaya hidup harian.
* Menganalisis hubungan antara kebiasaan sehari-hari dengan performa akademik.
* Mengidentifikasi faktor gaya hidup yang paling berpengaruh terhadap prediksi GPA.
* Mengevaluasi performa model menggunakan regression evaluation metrics.

## 📂 Dataset
Dataset yang digunakan dalam project ini adalah Student Lifestyle Dataset yang diperoleh dari Kaggle.
* Source: https://www.kaggle.com/datasets/steve1215rogg/student-lifestyle-dataset
* Total Records: 2,000 data
* Target Variable: GPA

## Features Description
| Feature | Description |
|---|---|
| Student_ID | Unique identifier setiap mahasiswa |
| Study_Hours_Per_Day | Durasi belajar per hari |
| Extracurricular_Hours_Per_Day | Durasi aktivitas ekstrakurikuler |
| Sleep_Hours_Per_Day | Durasi tidur per hari |
| Social_Hours_Per_Day | Durasi aktivitas sosial |
| Physical_Activity_Hours_Per_Day | Durasi aktivitas fisik |
| GPA | Nilai IPK mahasiswa (target variable) |

Note: Student_ID hanya digunakan sebagai identifier, sedangkan Stress_Level tidak digunakan sebagai fitur prediksi.

## 🛠️ Tools & Technologies

* Programming Language: Python
* Data Manipulation: Pandas, NumPy
* Data Visualization: Matplotlib, Seaborn
* Machine Learning: Scikit-learn
* Development Environment: Google Colab

## ⚙️ Project Workflow
Project ini melalui beberapa tahapan dalam proses pengembangan Machine Learning:
1. Data Understanding – Memahami struktur dataset, karakteristik data, dan setiap variabel yang digunakan.
2. Data Preprocessing – Melakukan pengecekan missing values, menangani missing values menggunakan mean imputation, serta menghapus duplicate data.
3. Exploratory Data Analysis (EDA) – Melakukan eksplorasi dan analisis data untuk memahami distribusi variabel serta hubungan antara pola gaya hidup dengan GPA.
4. Feature Scaling – Menggunakan StandardScaler untuk melakukan standarisasi pada fitur numerik gaya hidup.
5. Model Development – Membangun model prediksi menggunakan algoritma Random Forest Regression.
6. Hyperparameter Tuning – Mengoptimalkan parameter model menggunakan GridSearchCV dengan 5-Fold Cross-Validation.
7. Model Evaluation – Mengevaluasi performa model menggunakan R² Score, MAE, dan RMSE.

## ⚙️ Best Model Parameters
Berdasarkan proses Hyperparameter Tuning menggunakan GridSearchCV, diperoleh konfigurasi parameter terbaik sebagai berikut:
| Parameter | Value | Description |
|---|---|---|
| n_estimators | 300 | Jumlah decision trees yang digunakan |
| max_depth | 10 | Kedalaman maksimum setiap decision tree |
| min_samples_split | 10 | Minimum jumlah sampel untuk melakukan splitting |
| min_samples_leaf | 4 | Minimum jumlah sampel pada setiap leaf node |
| max_features | sqrt | Jumlah fitur yang dipertimbangkan pada setiap split |
| bootstrap | True | Menggunakan bootstrap sampling dalam membangun trees |

## 📊 Model Evaluation
Model Random Forest Regression menghasilkan performa evaluasi sebagai berikut:
| Metric | Score | Description |
|---|---:|---|
| R² Score | 0.5054 | Mengukur kemampuan model dalam menjelaskan variasi nilai GPA. |
| MAE | 0.1729 | Mengukur rata-rata selisih absolut antara nilai aktual dan prediksi. |
| RMSE | 0.2149 | Mengukur besarnya kesalahan prediksi dengan memberikan penalti lebih besar pada error yang tinggi. |

## 🔍 Key Findings
Berdasarkan hasil analisis Feature Importance, diperoleh beberapa temuan utama:
* Study Hours: Menjadi fitur dengan pengaruh paling besar terhadap hasil prediksi GPA.
* Sleep Hours: Menjadi fitur dengan tingkat kepentingan terbesar kedua.
* Other Lifestyle Factors: Aktivitas ekstrakurikuler, aktivitas sosial, dan aktivitas fisik juga memberikan kontribusi terhadap prediksi GPA.
Hasil ini menunjukkan bahwa durasi belajar dan pola tidur merupakan faktor penting dalam memahami performa akademik mahasiswa berdasarkan dataset yang digunakan.

## 📝 Conclusion
Project ini menunjukkan penerapan algoritma Random Forest Regression untuk memprediksi GPA mahasiswa berdasarkan pola gaya hidup sehari-hari.
Berdasarkan hasil eksperimen, durasi belajar dan durasi tidur menjadi dua fitur yang paling berpengaruh terhadap hasil prediksi. Dengan demikian, project ini menggambarkan proses pengembangan Machine Learning secara end-to-end, mulai dari Data Preprocessing, Exploratory Data Analysis, Model Development, Hyperparameter Tuning, hingga Model Evaluation.
