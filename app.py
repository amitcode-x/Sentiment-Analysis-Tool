from flask import Flask,request,render_template,jsonify
app = Flask(__name__)
@app.route("/")
def h():
    return render_template('index.html')
@app.route("/Text")
def T():
    return render_template('Text_based_analysis.html')
@app.route("/Audio")
def A():
    return render_template('Audio_based_analysis.html')
@app.route("/text_op",methods=['POST'])
def math_ops():
    if(request.method=="POST"):
        ops=request.form['select_box']
        if ops=='en':
            
            text=str(request.form['text-input'])
            import nltk
            from nltk.sentiment.vader import SentimentIntensityAnalyzer
            nltk.download('vader_lexicon')
            analyzer = SentimentIntensityAnalyzer()
            sentiment_scores = analyzer.polarity_scores(text)
            compound_score = sentiment_scores['compound']
            if compound_score >= 0.05:
                sentiment = "Positive"
            elif compound_score <= -0.05:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"
            # print("Sentiment:", sentiment)
            # print("Sentiment Scores:", sentiment_scores)
            return render_template("Result.html",text_i=text,result=sentiment)

# import matplotlib.pyplot as plt
# a=sentiment_scores['neg']
# b=sentiment_scores['neu']
# c=sentiment_scores['pos']
# s=["Negative","Neutral","Positive"]
# l=[a,b,c]
# plt.bar(s,l,color='r')

        else:
            
            text=str(request.form['text-input'])
            import nltk
            from nltk.sentiment.vader import SentimentIntensityAnalyzer
            from textblob import TextBlob
            from googletrans import Translator
# Download the VADER lexicon (if not already downloaded)
            nltk.download('vader_lexicon')

# Initialize the VADER sentiment analyzer
            analyzer = SentimentIntensityAnalyzer()

# Sample text for sentiment analysis
            translator = Translator()
# Translate Marathi text text to English
            english_text = translator.translate(text, src=ops, dest='en').text
# Perform sentiment analysis
            sentiment_scores = analyzer.polarity_scores(english_text)

# Interpret the sentiment scores
            compound_score = sentiment_scores['compound']

            if compound_score >= 0.05:
                sentiment = "Positive"
            elif compound_score <= -0.05:
                sentiment = "Negative"
            else:
                sentiment = "Neutral"

            return render_template("Result.html",text_i=text,result=sentiment)
if __name__=="__main__":
    app.run(debug=True)