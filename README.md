# **Project:** GeoPulse - Hyper-Local Retail Mobility Analyticsgit status – Hyper-Local Retail Mobility Analytics

## Project Overview

GeoPulse is a retail mobility analytics platform developed using Python and Streamlit. It helps understand retail footfall, customer movement patterns, store performance, and customer visit duration through interactive data visualizations.

## Objectives

- Analyze customer visits across retail stores.
- Identify peak shopping hours and daily footfall trends.
- Compare retail store performance.
- Visualize retail mobility patterns using maps.
- Provide useful business insights through data analytics.

## Key Features

- Interactive dashboard with store and category filters.
- Business overview with key performance indicators.
- Store performance analytics.
- Daily and hourly traffic trend analysis.
- Retail mobility heatmap.
- Customer visit records and data explorer.
- Filtered CSV data download.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Folium
- Streamlit-Folium

## Project Structure

```text
GeoPulse/
│
├── data/
│   └── geopulse_mobility.csv
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Execution

1. Clone the repository:

```bash
git clone https://github.com/MuppallaDeepika/GeoPulse-Retail-Analytics.git
```

2. Open the project folder:

```bash
cd GeoPulse-Retail-Analytics
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Generate the dataset if it is not already available:

```bash
python generate_data.py
```

5. Run the Streamlit application:

```bash
streamlit run app.py
```

6. Open the local URL displayed in the terminal.

## Dataset Information

The project uses a simulated dataset containing 1,200 retail visit records. It includes customer IDs, store names, categories, geographical coordinates, visit timestamps, and dwell duration.

**Note:** The dataset and geographical coordinates are simulated for demonstration purposes. They do not represent actual customer tracking.

## Expected Outcome

GeoPulse provides an interactive way to explore retail activity, identify customer traffic patterns, compare store performance, and support data-driven retail decisions.

## Author

Deepika Muppalla

**Project:** GeoPulse – Hyper-Local Retail Mobility Analytics
