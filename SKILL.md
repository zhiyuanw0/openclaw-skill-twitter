---
name: twitter
description: Search and read Twitter/X using the Twitter API. Use when asked to search tweets, check what someone posted, find trending topics, or fetch tweets from specific users. Supports full engagement metrics (likes, bookmarks, retweets, impressions).
---

# Twitter

Generic Twitter/X API access via tweepy. Search any topic, fetch any user's tweets.

## Scripts

### Search tweets

```bash
source ~/.openclaw/.env && export TWITTER_BEARER_TOKEN
python3 scripts/search.py -q "your query" -n 20 --pretty
```

Options:
- `-q` / `--query` — Twitter search query (required). Supports operators: `lang:en`, `-is:retweet`, `-is:reply`, `from:username`
- `-n` / `--max` — max results (10-100, default 20)
- `--sort` — `relevancy` (default) or `recency`
- `--min-followers` — filter by minimum author followers
- `--pretty` — pretty print JSON

### Fetch user tweets

```bash
python3 scripts/user_tweets.py -u elonmusk sama daboross --pretty
```

Options:
- `-u` / `--users` — usernames without @ (required, multiple allowed)
- `-n` / `--max` — max tweets per user (default 10)

## Output Format

Both scripts output JSON arrays:

```json
[{
  "id": "...",
  "text": "tweet content",
  "author": "username",
  "author_name": "Display Name",
  "author_bio": "bio text",
  "followers": 132676,
  "likes": 3952,
  "retweets": 597,
  "replies": 148,
  "bookmarks": 623,
  "quotes": 74,
  "impressions": 543626,
  "created_at": "2026-02-07T09:20:00+00:00",
  "url": "https://x.com/i/status/..."
}]
```

## Query Examples

```bash
# Topic search
python3 scripts/search.py -q "OpenAI lang:en -is:retweet" --pretty

# User's recent posts
python3 scripts/user_tweets.py -u AnthropicAI OpenAI --pretty

# High-quality results only
python3 scripts/search.py -q "LLM benchmark" --min-followers 1000 --pretty

# Latest posts (not relevancy-ranked)
python3 scripts/search.py -q "breaking AI" --sort recency --pretty
```

## Environment

- `TWITTER_BEARER_TOKEN` in `~/.openclaw/.env` (required)
- OAuth keys also available for user-auth endpoints (see `~/.openclaw/.env`)
- Requires: `pip3 install tweepy`

## Limitations

- Free tier: no `min_faves`/`min_retweets` operators, no following list access
- Search covers last 7 days only (recent search endpoint)
- Rate limit: 450 requests per 15-minute window
