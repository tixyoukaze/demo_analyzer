from textblob import TextBlob
from collections import Counter
import re
from sqlalchemy.orm import Session
from models import RedditPost, RedditComment

class ContentAnalyzer:
    def analyze_sentiment(self, text):
        if not text:
            return 0.0
        blob = TextBlob(text)
        return blob.sentiment.polarity

    def get_top_keywords(self, texts, top_n=10):
        # Basic keyword extraction
        words = []
        stop_words = set(['the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'were', 'to', 'in', 'of', 'for', 'with', 'on', 'at', 'by', 'this', 'that', 'it', 'from', 'as', 'be'])
        
        for text in texts:
            if not text: continue
            # Clean text
            text = re.sub(r'[^\w\s]', '', text.lower())
            words.extend([w for w in text.split() if w not in stop_words and len(w) > 3])
            
        return Counter(words).most_common(top_n)

    def process_pending_analysis(self, db: Session):
        print("Analyzing collected content...")
        
        # Analyze Posts
        posts = db.query(RedditPost).filter(RedditPost.sentiment_polarity == 0.0).all()
        for post in posts:
            post.sentiment_polarity = self.analyze_sentiment(post.title + " " + post.selftext)
            
        # Analyze Comments
        comments = db.query(RedditComment).filter(RedditComment.sentiment_polarity == 0.0).all()
        for comment in comments:
            comment.sentiment_polarity = self.analyze_sentiment(comment.body)
            
        db.commit()
        print(f" Analyzed {len(posts)} posts and {len(comments)} comments.")
