#Import libraries

#to get data from an online API
import requests

#load python libraries
import pandas as pd

#today's date
from datetime import datetime

#use to create folders/directories/system path
import os

#used for NLP
from textblob import TextBlob

#for data visualization
import matplotlib.pyplot as plt

#Add NEWS API KEY
API_KEY = "d23479e64a904a3a8e88b7259d8b2bb2"

#web address to get data
url = "https://newsapi.org/v2/top-headlines"

#Set parameters
#params = {
#    "q": "stock market OR finance OR company",
#    "language" : "en",
#    "from": datetime.now().strftime("%Y-%m-%d"),
#    "sortBy" : "publishedAt",
#    "apiKey" : API_KEY,
#    "pageSize" : 10
#   }

params = {
    "category": "business",
    "language": "en",
    "apiKey": API_KEY,
    "pageSize": 10
}

#Send request to API
response = requests.get(url, params=params)

#convert  response to JSON
data = response.json()

#Extract part
articles = data["articles"]

#store article info
news_data = []
for article in articles:
    news_data.append({
        "title": article["title"],
        "description": article["description"],
        "publishedAt": article["publishedAt"]
    })

#convert list to Dataframe
df = pd.DataFrame(news_data)

#print the first rows
print(df.head())

#save the file
os.makedirs("data", exist_ok=True) #it create folder if not exist
df.to_csv("data/today_news.csv", index=False)
print("News data saved")



#---------Sentiment analysis-----------#

def get_sentiment(text):
    if not text:
        return "Neutral"
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0 :
        return "Positive"
    elif analysis.sentiment.polarity < 0 :
        return "Negative"
    else:   
        return "Neutral"
    
# apply function
df["sentiment"] = df["description"].apply(get_sentiment)

#show result
print(df[["title", "sentiment"]].head())

#save updated data
df.to_csv("data/today_news_with_sentiment.csv", index=False)
print("News with sentiment saved")


#-----------Visulaiztion---------#
sentiment_counts = df['sentiment'].value_counts()


if not sentiment_counts.empty:
    #Create pie chart
    plt.pie(
    sentiment_counts.values,
    labels= sentiment_counts.index,
    autopct = lambda p: '{:.1f}%'.format(p) if p > 0 else '',
    colors= ['green','red','gray'][:len(sentiment_counts)]
)
plt.title("Stock News Sentiment Distribution")
plt.show()