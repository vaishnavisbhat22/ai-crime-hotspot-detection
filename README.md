# AI Crime Hotspot Detection

## Overview

This project analyzes crime data to identify crime patterns and detect hotspot locations using data analysis, geospatial visualization, and machine learning.

The system processes crime records, extracts time-based features, visualizes crime distribution, and generates a heatmap showing areas with higher crime concentration.

## Features

* Crime trend analysis based on time (hour, day, month)
* Visualization of crime distribution
* Crime hotspot detection using geospatial heatmaps
* Basic machine learning pipeline for crime prediction

## Technologies Used

* Python
* Pandas (data processing)
* Matplotlib (data visualization)
* Folium (interactive crime heatmap)
* Scikit-learn (machine learning)

## How to Run

1. Install required libraries

pip install pandas matplotlib folium scikit-learn

2. Run the analysis script

python crime_analysis.py

## Output

* Crime distribution graph
* Crime hotspot heatmap (`crime_heatmap.html`)
* Sample crime prediction output

## Project Structure

crime_ai/
│
├── data/
│   └── crimes.csv
├── crime_analysis.py
├── crime_heatmap.html
└── README.md
Dataset too large to upload. Download from:
https://data.cityofchicago.org
