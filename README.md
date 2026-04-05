# WhatsApp Chat Insights Engine

**Live Demo:** https://whatsapp-chat-insights-engine.streamlit.app/

An end-to-end data science project that provides detailed insights and visualizations from WhatsApp chat exports. This application works for both individual and group chats, allowing users to discover patterns in their conversations.

## 🚀 Features
* **Overall Statistics:** View total messages, words, media shared, and links shared.

* **Monthly & Daily Timelines:** Visualize how chat activity has changed over months and years.

* **Activity Maps:** Identify the most active days of the week and busiest times of the day using heatmaps.

* **Word Cloud:** See the most frequently used words in your conversations.

* **Emoji Analysis:** Breakdown of the most used emojis with a visual pie chart.

* **Member Statistics:** In group chats, identify the most active members and analyze individual contribution levels.

## 🛠️ Tech Stack
```Language:``` Python

```Libraries:``` Pandas, Matplotlib, Seaborn, Streamlit, WordCloud, Emoji, Urlextract

```Interface:``` Streamlit (Web Application Framework)

## 📋 How to Use
* **Export Chat:** Open WhatsApp on your phone, go to a chat, click the three dots > More > Export chat > Without Media.

* **Upload:** Run the application and upload the .txt file you exported.

* **Analyze:** Select a specific user or choose "Overall" to see the full analysis and click "Show Analysis".

## 💻 Local Installation
To run this project on your local machine, follow these steps:

### Clone the repository:

```Bash
git clone https://github.com/Rishita560/WhatsApp-Chat-Insights-Engine.git
```
### Navigate to the project directory:

```Bash
cd WhatsApp-Chat-Insights-Engine
```
### Install the required dependencies:

```Bash
pip install -r requirements.txt
```
### Run the Streamlit app:

```Bash
streamlit run app.py
```
## 🔮 Future Enhancements

* Media Analysis: Include analytics for photos and videos (if media is exported).

* Sentiment Analysis: Understand the emotional tone of the chat.

* Topic Modeling: Automatically identify the main subjects of conversation.
