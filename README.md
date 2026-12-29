# AI-Based Cyber Threat Detection Framework

## Overview

The **AI-Based Cyber Threat Detection Framework** is a machine learning-based application designed to identify potentially malicious network traffic.

The system analyses network traffic data and uses a trained machine learning classification model to classify network activity as **Benign** or **Malicious**.

It includes an interactive Streamlit dashboard that allows users to upload network traffic CSV files, generate predictions, view threat severity, and analyse detection results.

The project demonstrates how Artificial Intelligence and Machine Learning can support network security and intrusion detection.


## Application Screenshots

### 1. Dashboard Overview

The dashboard provides an overview of the cyber threat detection system, including system status, key metrics and navigation.

![Dashboard Overview 1](screenshots/dashboard-overview-1.png)

![Dashboard Overview 2](screenshots/dashboard-overview-2.png)

![Dashboard Overview 3](screenshots/dashboard-overview-3.png)

### 2. Model Performance

This section displays the trained model's evaluation metrics, including accuracy, precision, recall, F1-score and confusion matrix.

![Model Performance 1](screenshots/model-performance-1.png)

![Model Performance 2](screenshots/model-performance-2.png)

![Model Performance 3](screenshots/model-performance-3.png)

![Model Performance 4](screenshots/model-performance-4.png)

### 3. Threat Detection Results

The application analyses uploaded network traffic and displays classification results, attack probabilities and threat severity.

![Threat Detection Results 1](screenshots/threat-detection-results-1.png)

![Threat Detection Results 2](screenshots/threat-detection-results-2.png)


## Objectives

- Analyse network traffic data.
- Perform data cleaning and preprocessing.
- Train a machine learning classification model.
- Detect potentially malicious network activity.
- Evaluate model performance using standard metrics.
- Visualise network traffic and threat detection results.
- Provide an interactive web-based dashboard.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Streamlit | Interactive web dashboard |
| Joblib | Model saving and loading |

## Dataset

This project uses the **CIC-IDS2017 dataset**, published by the Canadian Institute for Cybersecurity.

Dataset: https://www.unb.ca/cic/datasets/ids-2017.html

The dataset contains labelled network traffic flows representing benign activity and different types of cyberattacks.

Selected CIC-IDS2017 traffic records were used for preprocessing, model training, and evaluation.

**Note:** The original dataset and large CSV files are kept locally and are not included in this GitHub repository.

## Machine Learning Model

The project uses a **Random Forest Classifier** to classify network traffic.

The model performs binary classification:

- **Benign (0):** Normal network traffic.
- **Malicious (1):** Potentially malicious network traffic.

The trained model is saved using Joblib and loaded by the Streamlit application for predictions.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/stutiuykz/AI-Based-Cyber-Threat-Detection-Framework.git
```

### 2. Navigate to the project directory

```bash
cd AI-Based-Cyber-Threat-Detection-Framework
```

### 3. Create a virtual environment

```bash
py -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

## 🚀 Live Demo

**Access the deployed application:** [AI-Based Cyber Threat Detection Framework] (https://ai-based-cyber-threat-detection-framework.streamlit.app/)

## Sample Datasets for Testing

To test the AI-Based Cyber Threat Detection Framework, download any of the following sample CSV datasets and upload them through the CSV uploader in the [Live Application](https://ai-based-cyber-threat-detection-framework.streamlit.app/).

| Sample Dataset | Description | Download |
|---|---|---|
| Benign Traffic | 100 records of normal network traffic | [Download CSV](sample_data/sample-01-benign.csv) |
| DDoS Attack Traffic | 100 records of DDoS attack traffic | [Download CSV](sample_data/sample-02-ddos-attack.csv) |
| Mixed Traffic | 50 benign and 50 DDoS attack records | [Download CSV](sample_data/sample-03-mixed-traffic.csv) |

**Instructions:**
1. Download a sample CSV file from github redirected tab.
2. Open the [Live Application](https://ai-based-cyber-threat-detection-framework.streamlit.app/) in new tab.
3. Upload the downloaded CSV file.
4. View the predicted threats, classification results, and visualizations.
5. Download the analysis report.

**Note:** These sample datasets are derived from the CIC-IDS2017 dataset and are provided for demonstration and testing purposes.

## Model Performance

The model was evaluated using a stratified train-test split of the prepared dataset.

| Metric | Result |
|---|---:|
| Accuracy | 99.92% |
| Precision | 99.91% |
| Recall | 99.91% |
| F1-Score | 99.91% |

### Confusion Matrix

| | Predicted Benign | Predicted Attack |
|---|---:|---:|
| Actual Benign | 2,798 | 2 |
| Actual Attack | 2 | 2,144 |

**Evaluation note:** These results represent performance on the held-out test split from the prepared CIC-IDS2017 data. They should not be interpreted as guaranteed performance on unseen real-world network environments.

## Application Features

- Interactive Cyber Threat Detection dashboard.
- CSV file upload for network traffic analysis.
- Automated network traffic classification.
- Attack probability calculation.
- Threat severity categorisation.
- Detection summary and visualisations.
- Confusion matrix and model performance metrics.
- Downloadable prediction results.

## System Architecture

The framework consists of two main workflows: model development and network traffic detection.

### 1. Model Training Workflow

```text
CIC-IDS2017 Dataset
        |
        v
Data Inspection
        |
        v
Data Preprocessing
        |
        v
Feature Selection and Label Encoding
        |
        v
Train-Test Split
        |
        v
Random Forest Classifier
        |
        +----------------------+
        |                      |
        v                      v
Trained Model (.pkl)    Model Evaluation
        |                (Accuracy, Precision,
        |                 Recall, F1-Score)
        |
        v
Saved Model for Prediction
```

### 2. Network Traffic Detection Workflow

```text
User Uploads Network Traffic CSV
                |
                v
       Input Feature Validation
                |
                v
       Data Preprocessing
                |
                v
       Load Trained Model
                |
                v
       Prediction Engine
                |
                v
       Benign / Malicious Classification
                |
                v
       Attack Probability Calculation
                |
                v
       Threat Severity Analysis
                |
                v
       Streamlit Dashboard
                |
                v
       Results, Charts and Summary
                |
                v
       Download Prediction Report
```

**Note:** Input validation and report download are shown as workflow stages; their implementation should be verified against the current application code.

## Project Structure

```text
AI-Based-Cyber-Threat-Detection-Framework/
│
├── dataset/                  # Local dataset files (not uploaded)
│
├── models/
│   ├── cyber_threat_model.pkl
│   └── model_metrics.json
│
├── notebooks/
│
├── src/
│   ├── inspect_dataset.py
│   ├── prepare_dataset.py
│   └── train_model.py
│
├── app.py                    # Streamlit dashboard
├── requirements.txt
├── PROJECT_PROGRESS.md
├── README.md
└── .gitignore
```

## Dataset Reference

Iman Sharafaldin, Arash Habibi Lashkari, and Ali A. Ghorbani.

"Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization."

4th International Conference on Information Systems Security and Privacy (ICISSP), 2018.

## Future Scope

- Extend detection capabilities to additional cyberattack categories.
- Evaluate the model on independent network traffic datasets.
- Explore real-time network traffic monitoring.
- Improve detection of previously unseen attacks.
- Integrate explainable AI techniques to understand model predictions.
- Enhance dashboard reporting and threat visualisation.
