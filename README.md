# 🌡️ The Carbon Story — Data Storytelling App

A narrative-driven data storytelling application that explores global CO₂ emissions from 1990 to 2023 across 20 major emitting nations.

## 📖 Story Structure
The app is structured as a **5-chapter data narrative**:

| Chapter | Title | Content |
|---------|-------|---------|
| 1 | The World We Inherited | Global CO₂ overview & area chart |
| 2 | Who Is Burning the Planet? | Pie chart & top emitters bar chart |
| 3 | The Rise of China, the Decline of the West | Multi-country trend lines |
| 4 | Regional Patterns | Stacked area by world region |
| 5 | Conclusions & Recommendations | Key findings + action items |

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/data-storytelling-app.git
cd data-storytelling-app
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

Opens at `http://localhost:8501`

## 📦 Requirements
```
streamlit>=1.28.0
pandas>=2.0.0
numpy>=1.24.0
plotly>=5.17.0
```

## 📊 Dataset
**Global CO₂ Emissions by Country (1990–2023)**  
Based on: [Our World in Data – CO₂ Emissions](https://ourworldindata.org/co2-emissions)  
Kaggle dataset: [CO2 Emissions by Country](https://www.kaggle.com/datasets/ulrikthygepedersen/co2-emissions-by-country)

### Data Fields
| Column | Description |
|--------|-------------|
| Country | Nation name |
| Year | 1990–2023 |
| Region | Geographic region |
| CO2 (Mt) | CO₂ emissions in Million Metric Tonnes |

## 🎨 Design Philosophy
This app is styled as a **digital magazine/editorial piece** — combining long-form narrative writing with rich interactive visualizations. Typography uses Merriweather (serif, editorial) + Inter (clean, readable). Color palette: deep red (#e94560) for urgency, blue for insights, green for recommendations.

## 💡 Key Insights from the Data
1. Global CO₂ increased ~80% from 1990 to 2023
2. China alone accounts for ~25–30% of global emissions
3. COVID-19 (2020) caused the single largest year-on-year drop
4. European emissions dropped ~30% over this period
5. Asia's growth offset all Western reductions

## 🛠️ Tech Stack
- **Streamlit** — App framework
- **Plotly Express** — Interactive visualizations
- **Pandas / NumPy** — Data processing

## 👤 Author
**SHAIK.ARSHIYA TABASUM** · AI & ML Internship – Week 2 Assignment
