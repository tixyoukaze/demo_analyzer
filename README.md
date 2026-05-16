# Reddit Data Collector & Analyzer

A simple Python application to collect Reddit posts/comments and analyze them for research purposes.

## Requirements

- Python 3.14.3
- Reddit API Credentials

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   - Copy `.env.example` to `.env`
   - Fill in your Reddit API credentials (`REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`).
   - Create an app at [reddit.com/prefs/apps](https://www.reddit.com/prefs/apps) (select **script** type).

3. **Database**:
   - By default, it uses SQLite (`reddit_data.db`).
   - To use **PostgreSQL**, change `DATABASE_URL` in `.env` to:
     `postgresql://user:password@localhost:5432/dbname`

## Usage

Run the main script:
```bash
python main.py
```

The script will:
1. Connect to Reddit.
2. Fetch the latest hot posts from the target subreddit.
3. Save them to the database.
4. Perform sentiment analysis.
5. Print a summary of top keywords and overall sentiment.

## Project Structure

- `main.py`: Entry point.
- `reddit_client.py`: Handles API interaction.
- `analyzer.py`: Text analysis logic.
- `models.py`: Database schema.
- `database.py`: DB connection setup.
