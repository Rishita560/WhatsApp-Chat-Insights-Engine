from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji
import re
import os
from wordcloud import STOPWORDS

extract = URLExtract()

def fetch_stats(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    # fetch the number of messages
    num_messages = df.shape[0]

    # fetch the total number of words
    words = []
    for message in df['message']:
        words.extend(message.split())

    # fetch number of media messages
    num_media_messages = df[df['message'] == '<Media omitted>\n'].shape[0]

    # fetch number of links shared
    links = []
    for message in df['message']:
        links.extend(extract.find_urls(message))

    return num_messages,len(words),num_media_messages,len(links)

def most_busy_users(df):
    x = df['user'].value_counts().head()
    df = round((df['user'].value_counts() / df.shape[0]) * 100, 2).reset_index().rename(
        columns={'index': 'name', 'user': 'percent'})
    return x,df

def create_wordcloud(selected_user,df):

    f = open('stop_hinglish.txt', 'r')
    stop_words = f.read()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['message'] != '<Media omitted>\n']

    def remove_stop_words(message):
        y = []
        for word in message.lower().split():
            if word not in stop_words:
                y.append(word)
        return " ".join(y)

    wc = WordCloud(width=500,height=500,min_font_size=10,background_color='white')
    temp['message'] = temp['message'].apply(remove_stop_words)
    df_wc = wc.generate(temp['message'].str.cat(sep=" "))
    return df_wc

def most_common_words(selected_user,df):

    f = open('stop_hinglish.txt','r')
    stop_words = f.read()

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    temp = df[df['user'] != 'group_notification']
    temp = temp[temp['message'] != '<Media omitted>\n']

    words = []

    for message in temp['message']:
        for word in message.lower().split():
            if word not in stop_words:
                words.append(word)

    most_common_df = pd.DataFrame(Counter(words).most_common(20))
    return most_common_df

def emoji_helper(selected_user,df):
    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    emojis = []
    for message in df['message']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])

    emoji_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))))

    return emoji_df

def monthly_timeline(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    timeline = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()

    time = []
    for i in range(timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time

    return timeline

def daily_timeline(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    daily_timeline = df.groupby('only_date').count()['message'].reset_index()

    return daily_timeline

def week_activity_map(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['day_name'].value_counts()

def month_activity_map(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    return df['month'].value_counts()

def most_active_users(df):
    df = df[df["user"] != "group_notification"]
    return df["user"].value_counts()

def activity_heatmap(selected_user,df):

    if selected_user != 'Overall':
        df = df[df['user'] == selected_user]

    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)

    return user_heatmap

def daily_timeline(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    timeline = (
        df.groupby("only_date")
        .count()["message"]
        .reset_index()
    )

    return timeline

def week_activity_map(selected_user, df):

    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    activity = (
        df["day_name"]
        .value_counts()
        .reindex(
            [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
                "Saturday",
                "Sunday",
            ],
            fill_value=0,
        )
    )

    return activity

def emoji_analysis(df):
    emojis = []

    for message in df["message"]:
        emojis.extend(
            [
                c
                for c in message
                if c in emoji.EMOJI_DATA
            ]
        )

    counts = Counter(emojis).most_common()

    return counts

def most_common_words(df):
    file_path = os.path.join(
        os.path.dirname(__file__),
        "../assets/stop_hinglish.txt"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        stop_words = set(
            word.strip().lower()
            for word in f.readlines()
        )

    words = []

    df = df[df["user"] != "group_notification"]

    for message in df["message"]:
        message = message.lower()

        message = re.sub(
            r"http\S+",
            "",
            message
        )

        message = re.sub(
            r"[^\w\s]",
            " ",
            message
        )

        for word in message.split():

            if (
                word
                and word not in stop_words
                and word != "<media"
                and word != "omitted>"
            ):
                words.append(word)

    common = Counter(words).most_common(20)

    return common

def generate_wordcloud(df):

    import os
    import re

    file_path = os.path.join(
        os.path.dirname(__file__),
        "../assets/stop_hinglish.txt"
    )

    with open(file_path, "r", encoding="utf-8") as f:
        custom_stopwords = {
            word.strip().lower()
            for word in f.readlines()
        }

    stop_words = STOPWORDS.union(custom_stopwords)

    df = df[df["user"] != "group_notification"]

    frequencies = {}

    for message in df["message"]:

        message = message.lower()

        message = re.sub(
            r"http\S+",
            "",
            message
        )

        message = re.sub(
            r"[^\w\s]",
            " ",
            message
        )

        for word in message.split():

            if (
                len(word) > 2
                and word not in stop_words
                and word != "media"
                and word != "omitted"
            ):

                frequencies[word] = (
                    frequencies.get(word, 0) + 1
                )

    return dict(
        sorted(
            frequencies.items(),
            key=lambda x: x[1],
            reverse=True
        )[:100]
    )