# 🛒 DAM Product Price Predictor & Trend Analyzer

[![Live App](https://img.shields.io/badge/Live_Demo-Streamlit_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://bangladesh-agro-price-predictor.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Linear_Regression-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Pipeline-150458?style=for-the-badge&logo=pandas&logoColor=white)

An end-to-end Machine Learning web application that predicts daily retail commodity prices (in BDT) and visualizes historical price fluctuations inspired by the **Department of Agricultural Marketing (DAM), Bangladesh** market structure.

🔗 **Live Application:** (https://bangladesh-agro-price-predictor.streamlit.app/)

---

## 🎯 Key Highlights & Unique Skills Demonstrated

* **Automated Data Ingestion & Resilient Fallback Pipeline:** Built a fault-tolerant data collector capable of parsing HTML market tables while seamlessly generating realistic seasonal & regional synthetic baselines when upstream government portals change structure.
* **Temporal & Categorical Feature Engineering:** Extracted cyclic calendar signals (`month`, `day_of_year`) alongside regional market variations (`market`) and commodity types (`product_name`) to capture seasonal price movements.
* **End-to-End Scikit-Learn ML Pipeline:** Encapsulated preprocessing (`ColumnTransformer` + `OneHotEncoder` with `handle_unknown="ignore"`) and regression (`LinearRegression`) inside a single serialized `.joblib` artifact to prevent data leakage and ensure inference parity.
* **Interactive Decision-Support Dashboard:** Designed a multi-metric Streamlit interface combining real-time price inference, delta comparison against historical averages, and interactive time-series trend visualization.

---

## 🧰 Libraries & Tech Stack

| Category | Tools & Libraries | Purpose |
| :--- | :--- | :--- |
| **Core Language** | `Python 3.x` | Application logic, scripting, and ML workflow |
| **Data Manipulation** | `Pandas`, `NumPy` | Data cleaning, date feature extraction, and numerical operations |
| **Web Scraping** | `Requests`, `BeautifulSoup4` | Fetching and parsing DAM market price HTML tables |
| **Machine Learning** | `Scikit-Learn` | `OneHotEncoder`, `ColumnTransformer`, `Pipeline`, `LinearRegression`, MAE & $R^2$ evaluation |
| **Model Serialization** | `Joblib` | Saving and loading the trained inference pipeline (`price_model.joblib`) |
| **Web Frontend & Cloud** | `Streamlit`, `Streamlit Community Cloud` | Interactive UI, KPI metric cards, trend line charts, and cloud deployment |

---

## 🏗️ System Architecture

```text
+-------------------------------------------------------------------+
|                     1. DATA COLLECTION LAYER                      |
|  DAM Market Portal (dam.gov.bd) / Resilient Synthetic Generator   |
|              └──► Cleaned Dataset (dam_prices.csv)                |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                2. FEATURE ENGINEERING & ML PIPELINE               |
|  • Categorical: OneHotEncoder(product_name, market)               |
|  • Temporal: month, day_of_year                                   |
|  • Estimator: LinearRegression()                                  |
|  • Evaluation: MAE = 4.58 BDT | R² Score = 0.9873                 |
|              └──► Serialized Artifact (price_model.joblib)        |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                 3. STREAMLIT PRESENTATION LAYER                   |
|  Live Web UI (bangladesh-agro-price-predictor.streamlit.app)      |
|     ├──► Real-Time Price Prediction (BDT) + Avg Delta KPI         |
|     ├──► Interactive Historical Price Trend Chart                 |
|     └──► Recent Market Records Table                              |
+-------------------------------------------------------------------+
