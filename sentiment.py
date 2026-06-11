import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def analyze_sentiment(df):
    analyzer = SentimentIntensityAnalyzer()
    
    # review column find karo
    review_col = None
    for col in ['review_content', 'review_title', 'review', 'reviews']:
        if col in df.columns:
            review_col = col
            break
    
    if review_col is None:
        df['sentiment'] = 'Neutral'
        df['score'] = 0.0
        return df
    
    df = df.copy()
    df[review_col] = df[review_col].fillna('')
    
    def get_sentiment(text):
        score = analyzer.polarity_scores(str(text))['compound']
        if score >= 0.05:
            return 'Positive'
        elif score <= -0.05:
            return 'Negative'
        else:
            return 'Neutral'
    
    df['score'] = df[review_col].apply(
        lambda x: analyzer.polarity_scores(str(x))['compound']
    )
    df['sentiment'] = df[review_col].apply(get_sentiment)
    
    return df