import os
import sys
from dotenv import load_dotenv
from database import init_db, SessionLocal
from reddit_client import RedditCollector
from analyzer import ContentAnalyzer
from models import RedditPost

load_dotenv()

def main():
    # Initialize DB
    print("--- Reddit Research App ---")
    init_db()
    db = SessionLocal()
    
    # Check credentials
    client_id = os.getenv("REDDIT_CLIENT_ID")
    if not client_id or client_id == "your_client_id":
        print("ERROR: Please set your Reddit API credentials in the .env file.")
        print("Use .env.example as a template.")
        sys.exit(1)

    collector = RedditCollector()
    analyzer = ContentAnalyzer()

    # Step 1: Collect Data
    subreddit = os.getenv("TARGET_SUBREDDIT", "python")
    limit = int(os.getenv("FETCH_LIMIT", 10))
    
    try:
        collector.fetch_posts(db, subreddit, limit=limit)
    except Exception as e:
        print(f"Collection error: {e}")
        # Continue to analysis anyway if we have data

    # Step 2: Analyze Data
    analyzer.process_pending_analysis(db)

    # Step 3: Show Summary Results
    print("\n--- Research Results Summary ---")
    post_count = db.query(RedditPost).count()
    print(f"Total posts in database: {post_count}")

    all_titles = [p.title for p in db.query(RedditPost).all()]
    top_words = analyzer.get_top_keywords(all_titles)
    print("\nTop Keywords in Titles:")
    for word, count in top_words:
        print(f" - {word}: {count}")

    avg_sentiment = db.query(RedditPost).with_entities(RedditPost.sentiment_polarity).all()
    if avg_sentiment:
        avg = sum(s[0] for s in avg_sentiment) / len(avg_sentiment)
        sentiment_label = "Positive" if avg > 0.05 else "Negative" if avg < -0.05 else "Neutral"
        print(f"\nOverall Sentiment: {avg:.2f} ({sentiment_label})")

    db.close()
    print("\nProcessing Complete.")

if __name__ == "__main__":
    main()
