# GeoPulse – Hyper-Local Retail Mobility Analytics

## Project Overview

GeoPulse is a retail mobility analytics platform developed using Python and Streamlit. It helps understand retail footfall, customer movement patterns, store performance, and customer visit duration through interactive data visualizations.

The project also includes an experimental machine learning model for forecasting retail footfall over the next 24 hours.

## Objectives

- Analyze customer visits across retail stores.
- Identify peak shopping hours and daily footfall trends.
- Compare retail store performance.
- Visualize retail mobility patterns using maps.
- Provide useful business insights through data analytics.
- Experiment with machine learning-based footfall forecasting.

## Key Features

- Interactive dashboard with store and category filters.
- Business overview with key performance indicators.
- Store performance analytics.
- Daily and hourly traffic trend analysis.
- Retail mobility heatmap.
- Customer visit records and data explorer.
- Filtered CSV data download.
- AI-based 24-hour footfall prediction using Random Forest Regression.
- Store-wise predicted customer visits.
- Model performance evaluation using MAE and RMSE.
- Actual vs Predicted Visits visualization.
- Downloadable model evaluation report.
## Dashboard Modules

The GeoPulse application contains five interactive dashboard sections:

1. **Store Analytics:** Displays key performance indicators and store-wise retail visit analysis.
2. **Traffic Trends:** Helps analyze daily and hourly customer visit patterns.
3. **Mobility Map:** Displays retail store locations and mobility heatmap visualizations.
4. **Data Explorer:** Allows users to explore filtered retail visit records and download CSV data.
5. **AI Footfall Prediction:** Presents experimental 24-hour footfall forecasts, model evaluation metrics, and actual versus predicted comparisons.

## Data Processing Workflow

1. Generate simulated retail mobility data using Python and NumPy.
2. Store the generated records in CSV format.
3. Process and filter the dataset using Pandas.
4. Perform retail analytics and create visualizations using Plotly and Folium.
5. Train a Random Forest Regression model using Scikit-learn.
6. Display analytics and prediction results through the Streamlit dashboard.

## AI Footfall Prediction

GeoPulse uses a Random Forest Regression model to forecast customer footfall for the next 24 hours.

The model uses time-based features such as hour and day of the week, along with store information.

### Model Performance

The model is evaluated using a chronological test dataset.

| Evaluation Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | 0.36 visits |
| Root Mean Squared Error (RMSE) | 0.61 visits |

The dashboard displays actual and predicted visits to help compare model performance.

**Note:** These results are based on simulated retail mobility data. They should not be interpreted as proof of real-world forecasting accuracy.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Plotly
- Folium
- Streamlit-Folium
- Scikit-learn
- Random Forest Regression

## Project Structure

```text
GeoPulse/
|
|-- data/
|   |-- geopulse_mobility.csv
|   |-- footfall_predictions.csv
|   |-- model_evaluation.csv
|
|-- app.py
|-- generate_data.py
|-- prediction_model.py
|-- requirements.txt
|-- README.md
|-- .gitignore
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

5. Generate AI predictions and model evaluation files:

```bash
python prediction_model.py
```

6. Run the Streamlit application:

```bash
streamlit run app.py
```

7. Open the local URL displayed in the terminal.

## Dataset Information

The project uses a simulated dataset containing 1,200 retail visit records. It includes customer IDs, store names, categories, geographical coordinates, visit timestamps, and dwell duration.

**Note:** The dataset and geographical coordinates are simulated for demonstration purposes. They do not represent actual customer tracking.

## Expected Outcome

GeoPulse provides an interactive way to explore retail activity, identify customer traffic patterns, compare store performance, and experiment with machine learning-based footfall forecasting to support data-driven retail decisions.

## Future Enhancements

- Improve prediction performance using larger and more realistic datasets.
- Explore additional machine learning algorithms.
- Add more advanced retail mobility analytics.
- Deploy the dashboard as a web application.

## Author

**Deepika Muppalla**

**Project:** GeoPulse – Hyper-Local Retail Mobility Analytics