from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship, declarative_base
import datetime

Base = declarative_base()

class RedditPost(Base):
    __tablename__ = 'posts'

    id = Column(String, primary_key=True)
    title = Column(String, nullable=False)
    author = Column(String)
    score = Column(Integer)
    num_comments = Column(Integer)
    created_utc = Column(DateTime)
    selftext = Column(Text)
    url = Column(String)
    subreddit = Column(String)
    
    # Analysis fields
    sentiment_polarity = Column(Float, default=0.0)
    
    comments = relationship("RedditComment", back_populates="post", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Post(id='{self.id}', title='{self.title[:20]}...')>"

class RedditComment(Base):
    __tablename__ = 'comments'

    id = Column(String, primary_key=True)
    post_id = Column(String, ForeignKey('posts.id'))
    author = Column(String)
    body = Column(Text)
    score = Column(Integer)
    created_utc = Column(DateTime)
    
    # Analysis fields
    sentiment_polarity = Column(Float, default=0.0)

    post = relationship("RedditPost", back_populates="comments")

    def __repr__(self):
        return f"<Comment(id='{self.id}', post_id='{self.post_id}')>"
