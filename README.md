
# AI-Based Cyber Threat Detection Framework

## Overview

The AI-Based Cyber Threat Detection Framework is a machine learning-based project designed to identify potentially malicious network traffic.

The project uses network traffic data and machine learning techniques to classify network activity as benign or malicious.

It aims to demonstrate how artificial intelligence can assist in detecting suspicious network behaviour.

## Objectives

- Analyse network traffic data.
- Perform data cleaning and preprocessing.
- Train a machine learning classification model.
- Detect potentially malicious network activity.
- Evaluate model performance using standard metrics.
- Display prediction results through a web dashboard.

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## Dataset

This project uses the CIC-IDS2017 dataset published by the Canadian Institute for Cybersecurity.

Dataset page:
https://www.unb.ca/cic/datasets/ids-2017.html

The dataset contains labelled network flows representing benign and different types of malicious network activity.

## Planned Project Structure

```text
AI-Based-Cyber-Threat-Detection-Framework/
│
├── dataset/
├── models/
├── notebooks/
├── src/
├── requirements.txt
├── PROJECT_PROGRESS.md
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/stutiuykz/AI-Based-Cyber-Threat-Detection-Framework.git
```

Navigate to the project:

```bash
cd AI-Based-Cyber-Threat-Detection-Framework
```

Create a virtual environment:

```bash
py -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Project Status

Currently under development.

Refer to [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md) for daily development updates.

## Dataset Reference

Iman Sharafaldin, Arash Habibi Lashkari, and Ali A. Ghorbani.

"Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization."

4th International Conference on Information Systems Security and Privacy (ICISSP), 2018.
