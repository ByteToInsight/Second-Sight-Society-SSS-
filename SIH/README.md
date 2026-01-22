ML-Based Chatbot Backend – Smart India Hackathon
Project Overview

This project was developed as part of the Smart India Hackathon. The objective was to build an end-to-end ML-powered chatbot system using government open-source datasets, capable of classifying user intents and responding through a backend API and frontend interface.

The solution includes a trained machine learning model, a Python-based backend, and a working frontend prototype demonstrated before a jury.

Dataset

- Source: Combination of a public Kaggle dataset and synthetically generated data
- Base Data: First ~50,000 records sourced from a Kaggle dataset
- Extended Data: Remaining records were programmatically generated based on the statistical patterns, distributions, and structure of the original data
- Total Size: ~100,000 records
- Format: Structured CSV files
- Nature: Non-sensitive, anonymized data

The final dataset was split into **80% training** and **20% testing** subsets.

Format: Multiple structured CSV files

Nature: Non-sensitive, anonymized public data

The dataset was split into 80% training and 20% testing subsets.

Machine Learning Model

Model: Random Forest Classifier

Task: Intent classification

Frameworks: scikit-learn, PyTorch (supporting components)

Accuracy: ~80% on test data

System Architecture

ML Layer: Data preprocessing + Random Forest model

Backend: FastAPI-based inference and routing logic

Frontend: Streamlit prototype with basic HTML/CSS and React components

The backend exposes APIs that interact with the trained model and serve responses to the frontend chatbot interface.

Tech Stack

Programming: Python

Machine Learning: Random Forest, scikit-learn, PyTorch

Backend: FastAPI

Frontend: Streamlit, HTML, CSS, React

Data Processing: Pandas, NumPy

How to Run (Local)

Clone the repository

Install dependencies

pip install -r requirements.txt


Run the backend server

Launch the frontend prototype

(Exact commands may vary depending on environment setup.)

Outcome

Built and demonstrated a complete ML-based chatbot prototype

Successfully presented the solution and results before a jury

Gained hands-on experience with real-world data, ML modeling, and full-stack integration under hackathon constraints
