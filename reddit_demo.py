import praw

reddit = praw.Reddit(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    user_agent="my_reddit_app"
)

subreddit = reddit.subreddit("python")

for post in subreddit.hot(limit=5):
    print("Title:", post.title)
    print("Score:", post.score)
    print("URL:", post.url)
    print("-" * 40)
