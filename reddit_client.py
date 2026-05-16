import os
import praw
from datetime import datetime
from dotenv import load_dotenv
from models import RedditPost, RedditComment
from sqlalchemy.orm import Session

load_dotenv()

class RedditCollector:
    def __init__(self):
        self.reddit = praw.Reddit(
            client_id=os.getenv("REDDIT_CLIENT_ID"),
            client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
            user_agent=os.getenv("REDDIT_USER_AGENT", "python:reddit_research:v1.0")
        )

    def fetch_posts(self, db: Session, subreddit_name: str, limit: int = 10):
        print(f"Fetching {limit} posts from r/{subreddit_name}...")
        subreddit = self.reddit.subreddit(subreddit_name)
        
        for submission in subreddit.hot(limit=limit):
            # Check if post already exists
            existing_post = db.query(RedditPost).filter(RedditPost.id == submission.id).first()
            if existing_post:
                continue

            post = RedditPost(
                id=submission.id,
                title=submission.title,
                author=str(submission.author),
                score=submission.score,
                num_comments=submission.num_comments,
                created_utc=datetime.fromtimestamp(submission.created_utc),
                selftext=submission.selftext,
                url=submission.url,
                subreddit=subreddit_name
            )
            db.add(post)
            
            # Fetch top level comments
            submission.comments.replace_more(limit=0)
            for comment in submission.comments[:5]: # Limit to top 5 comments for speed
                reddit_comment = RedditComment(
                    id=comment.id,
                    post_id=submission.id,
                    author=str(comment.author),
                    body=comment.body,
                    score=comment.score,
                    created_utc=datetime.fromtimestamp(comment.created_utc)
                )
                db.add(reddit_comment)
            
            db.commit()
            print(f" Saved post: {submission.title[:50]}...")

    def test_connection(self):
        try:
            print(f"Authenticated as: {self.reddit.user.me()}")
            return True
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
