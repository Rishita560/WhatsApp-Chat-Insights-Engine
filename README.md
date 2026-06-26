# 📊 WhatsApp Chat Insights Engine

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-red?style=for-the-badge&logo=streamlit">
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge">
</p>

<p align="center">
A data analytics web application that transforms exported WhatsApp chats into meaningful insights using Python, Streamlit, Pandas, and NLP-inspired text analysis.
</p>

---

# 🚀 Live Demo

🔗 **Try the application here**

https://whatsapp-chat-insights-engine.streamlit.app/

---

# 📖 Overview

WhatsApp generates a huge amount of conversational data every day, but extracting useful insights from exported chats is difficult.

This project analyzes exported WhatsApp chat files and converts raw conversations into interactive visual analytics, helping users understand communication patterns, participant activity, emoji usage, word frequency, media sharing behavior, and much more.

The application is completely browser-based and requires only a WhatsApp exported chat file to generate detailed statistics.

---

# ✨ Features

## 📈 Chat Statistics

- Total Messages
- Total Words
- Media Shared
- Links Shared

---

## 📅 Timeline Analysis

- Monthly Message Timeline
- Daily Message Timeline

Identify conversation trends over time.

---

## 👥 User Analysis

- Most Active Participants
- Individual User Analytics
- Overall Group Analytics
- Percentage Contribution

---

## 📊 Activity Analysis

- Most Active Day
- Most Active Month
- Weekly Activity Heatmap

Quickly identify peak conversation periods.

---

## ☁️ Word Cloud

Automatically generates a word cloud after removing:

- Common English stop words
- Hinglish stop words
- Media messages
- Group notifications

---

## 🔠 Most Common Words

Displays the top frequently used words after preprocessing.

---

## 😀 Emoji Analysis

Shows

- Emoji Frequency
- Emoji Distribution
- Pie Chart Visualization

---

# 🛠 Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| Framework | Streamlit |
| Data Processing | Pandas |
| Data Visualization | Matplotlib, Seaborn |
| URL Extraction | URLExtract |
| NLP Utilities | WordCloud |
| Emoji Processing | emoji |

---

# 🧠 Project Architecture

```
Export WhatsApp Chat
        │
        ▼
Preprocessing
        │
        ▼
Structured DataFrame
        │
        ▼
Statistical Analysis
        │
        ▼
Visualizations
        │
        ▼
Interactive Streamlit Dashboard
```

---

# 📂 Project Structure

```
WhatsApp-Chat-Insights-Engine
│
├── app.py                 # Streamlit application
├── helper.py              # Analytics functions
├── preprocessor.py        # Chat preprocessing
├── stop_hinglish.txt      # Stop words
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Working Pipeline

## 1. Upload Chat

Export any WhatsApp chat without media and upload the `.txt` file.

↓

## 2. Data Preprocessing

The application

- Parses timestamps
- Separates usernames
- Extracts messages
- Creates structured DataFrame
- Extracts

  - Date
  - Month
  - Year
  - Day
  - Hour
  - Minute
  - Time Period

↓

## 3. Analytics

Generates

- Chat statistics
- Timelines
- User insights
- Word frequencies
- Emoji analysis
- Heatmaps

↓

## 4. Visualization

Interactive charts rendered using

- Matplotlib
- Seaborn
- Streamlit

---

# 📊 Visual Analytics Included

✅ Top Statistics

✅ Monthly Timeline

✅ Daily Timeline

✅ Weekly Activity Heatmap

✅ Activity by Day

✅ Activity by Month

✅ Most Active Users

✅ Word Cloud

✅ Most Common Words

✅ Emoji Analysis

---

# 💡 Key Functionalities

### Message Parsing

Uses Regular Expressions to extract

- Date
- Time
- Sender
- Message

from exported WhatsApp chat files.

---

### Feature Engineering

Creates additional analytical columns such as

- only_date
- month
- month_num
- day
- day_name
- hour
- minute
- period

which power multiple visualizations.

---

### Text Processing

The application

- Removes Hinglish stop words
- Removes media messages
- Removes group notifications
- Extracts URLs
- Counts emojis

before generating insights.

---

# 🧩 Algorithms Used

- Regular Expression Parsing
- Frequency Analysis
- Word Frequency Counting
- Emoji Frequency Counting
- URL Extraction
- Group Aggregation
- Pivot Tables
- Time Series Aggregation

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/WhatsApp-Chat-Insights-Engine.git
```

Move inside the project

```bash
cd WhatsApp-Chat-Insights-Engine
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
streamlit run app.py
```

---

# 📄 Exporting WhatsApp Chat

1. Open WhatsApp

2. Open any chat

3. Click

```
More
↓
Export Chat
↓
Without Media
```

4. Upload the exported `.txt` file into the application.

---

# 📌 Future Improvements

- Sentiment Analysis
- Chat Summarization using LLMs
- Toxicity Detection
- Language Detection
- PDF Report Export
- Network Graph of Participants
- Dark Mode
- Multi-chat Comparison
- Chat Search
- AI-based Insights

---

# 🎯 Learning Outcomes

This project strengthened practical understanding of

- Data Cleaning
- Text Processing
- Regular Expressions
- Data Visualization
- Time Series Analysis
- Python Programming
- Streamlit Application Development
- Modular Code Design
