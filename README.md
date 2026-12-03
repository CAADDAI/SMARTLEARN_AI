## SmartLearn AI: Intelligent Student Performance Analytics and Support System

## Project Overview

SmartLearn AI is an intelligent educational analytics platform designed to identify learners who may require additional academic support, generate personalized intervention recommendations, and provide actionable insights for educators.

The system combines Machine Learning, Learner Segmentation, Recommendation Generation, AI-Powered Insights, Analytics Dashboards, and PDF Reporting to support data-driven educational decision-making.

By analyzing learner engagement and performance indicators, SmartLearn AI helps educational institutions proactively identify at-risk learners and recommend appropriate intervention strategies.

---

## Project Objectives

The primary objectives of SmartLearn AI are to:

- Predict learner academic outcomes.
- Identify learners requiring additional support.
- Segment learners into meaningful learning groups.
- Generate personalized intervention recommendations.
- Produce AI-generated educational insights.
- Store historical records for future analysis.
- Provide visual analytics and reporting dashboards.
- Enable PDF report generation for stakeholders.

---

## Machine Learning Components

### CatBoost Classification Model

SmartLearn AI uses a CatBoost Classification Model to predict learner academic outcomes.

Purpose:

To determine whether a learner is likely to succeed academically or requires additional learning support.

Input Features:

- Attendance
- Assessment Scores
- Study Hours
- Learning Engagement Indicators
- Learning Activity Records

Output Classes:

- Student On Track to Succeed (1)
- Additional Learning Support Recommended (0)

Learning Type:

Supervised Machine Learning

The CatBoost model was trained using labelled historical learner performance data to learn relationships between learner behaviour and academic outcomes.

---

### K-Means Clustering Model

SmartLearn AI uses a K-Means Clustering Model to segment learners into meaningful behavioural groups.

Purpose:

To identify learner engagement patterns and categorize students with similar learning characteristics.

Output Segments:

- At Risk Learners
- Consistent Learners
- Independent Learners
- Highly Engaged Learners

Learning Type:

Unsupervised Machine Learning

Unlike the CatBoost classifier, K-Means clustering does not use predefined outcome labels. Instead, it groups learners based on similarities in their academic and engagement data.

### Hybrid Intelligence Architecture

SmartLearn AI combines both models to provide richer educational insights.

Workflow:

1. CatBoost predicts the learner's academic outcome.
2. K-Means identifies the learner's behavioural segment.
3. The Recommendation Engine combines both results.
4. AI-generated insights and intervention strategies are produced.
5. Results are stored and visualized through the analytics dashboard.

This hybrid approach enables SmartLearn AI to provide both predictive analytics and learner behavioural profiling for more informed educational decision-making.

---
## Key Features

### Learner Assessment

SmartLearn AI evaluates learner information and predicts whether a learner is:

- Student On Track to Succeed (1)
- Additional Learning Support Recommended (2)
---

### Learner Segmentation

The platform uses K-Means clustering to categorize learners into groups such as:

- At Risk Learners
- Consistent Learners
- Independent Learners
- Highly Engaged Learners

---

### Recommendation Engine

The recommendation engine generates tailored intervention strategies based on:

- Prediction outcomes
- Support priority levels
- Learner segmentation groups

Examples include:

- Additional guided learning support
- Weekly progress reviews
- Increased feedback frequency
- Structured learning activities

---

### AI Insight Generator

SmartLearn AI automatically generates educational insights explaining:

- Learner performance status
- Support priorities
- Intervention strategies
- Educational recommendations

---

### Dashboard Analytics

The system provides interactive dashboards including:

- Learner Segment Distribution
- Support Priority Distribution
- Recommendation Analytics
- Assessment Trends
- Success Rate Metrics

---

### Historical Records

The platform maintains:

- Prediction History
- Recommendation History
- AI Insight History
- Student Reports and Assessment Archive

---

### PDF Reporting

The system supports:

- Student Report PDF Generation
- AI Insight PDF Export
- Downloadable Educational Reports

---

## Technology Stack

### Frontend

- Streamlit

### Backend

- Python

### Database

- SQLite

### Data Analysis

- Pandas
- NumPy

### Machine Learning

- Scikit-Learn

### Data Visualization

- Plotly

### Report Generation

- ReportLab

---

## System Architecture

User Input

↓

Data Preprocessing

↓

Prediction Model

↓

Learner Segmentation

↓

Recommendation Engine

↓

AI Insight Generation

↓

SQLite Database

↓

Dashboard Analytics

↓

PDF Reporting

---

## Project Structure

SMARTLEARN_AI/
│
├── artifacts/
│   ├── model.pkl
│   ├── tuned_model.pkl
│   ├── preprocessor.pkl
│   ├── segmentation_scaler.pkl
│   ├── processed_data.csv
│   ├── train.csv
│   ├── test.csv
│   ├── smartlearn.db
│   ├── cluster_profile.csv
│   ├── SMARTLEARN_REPORT.pdf
│   └── STUDENT_REPORT_*.pdf
│
├── Data/
│   ├── raw/
│   ├── processed/
│   └── model_results/
│
├── pages/
│   ├── Learner_Assessment.py
│   ├── Dashboard_Analytics.py
│   ├── Prediction_History.py
│   ├── Recommendation_Display.py
│   ├── AI_Insights.py
│   ├── Learner_Segments.py
│   ├── Assessment_Archive.py
│   └── Student_Reports_And_Assessment_Archive.py
│
├── screenshots/
│
├── src/
│   │
│   ├── agent/
│   │   └── smartlearn_agent.py
│   │
│   ├── clustering/
│   │
│   ├── components/
│   │   ├── data_ingestion.py
│   │   ├── data_transformation.py
│   │   ├── data_validation.py
│   │   ├── hyperparameter.py
│   │   └── model_trainer.py
│   │
│   ├── database/
│   │   ├── db_connection.py
│   │   ├── prediction_repository.py
│   │   ├── recommendation_repository.py
│   │   ├── ai_insight_repository.py
│   │   ├── check_tables.py
│   │   └── test_db.py
│   │
│   ├── pipeline/
│   │   ├── training_pipeline.py
│   │   ├── prediction_pipeline.py
│   │   └── segmentation_pipeline.py
│   │
│   ├── recommendation/
│   │   └── recommendation_engine.py
│   │
│   ├── exception.py
│   ├── logger.py
│   ├── utils.py
│   └── pdf_generator.py
│
├── notebook/
├── logs/
├── catboost_info/
│
├── Styles/
│   └── Style.css
│
├── app.py
├── setup.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
---

## Application Pages

### Dashboard Analytics

Provides:

- KPI Metrics
- Learner Segmentation Charts
- Recommendation Analytics
- Assessment Trends

### Learner Assessment

Supports:

- Prediction Generation
- Segmentation Analysis
- Recommendations
- AI Insights

### Prediction History

Stores historical prediction records.

### Recommendation History

Stores generated recommendations and intervention strategies.

### AI Insight History

Stores historical AI-generated educational insights.

### Student Reports & Assessment Archive

Provides:

- Search and filtering
- Assessment reporting
- PDF report generation
- Historical assessment tracking

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Navigate to Project

```bash
cd SMARTLEARN_AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## Future Enhancements

Potential future improvements include:

- User Authentication
- Role-Based Access Control
- Cloud Deployment
- Email Notifications
- Predictive Risk Scoring
- Real-Time Analytics
- Advanced AI Educational Recommendations
- Student Self-Service Portal

---

## Author

Collins Aboagye Addai

SmartLearn AI was developed as an intelligent educational analytics and student support platform combining machine learning, learner segmentation, recommendation systems, and educational reporting capabilities.

This project is licensed under the MIT License. See the LICENSE file for details.