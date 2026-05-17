# 🐦 Twitter/X Skill for OpenClaw

Search Twitter/X and fetch user tweets with full engagement metrics. Built for [OpenClaw](https://github.com/openclaw/openclaw).

## Features

- **Search tweets** by any query with Twitter search operators
- **Fetch user tweets** from specific accounts
- **Full metrics**: likes, retweets, replies, bookmarks, quotes, impressions
- **Author info**: bio, follower count
- **Filters**: min followers, sort by relevancy or recency

## Installation

1. Clone into your OpenClaw workspace skills folder:

```bash
cd ~/.openclaw/workspace/skills
git clone https://github.com/zhiyuanw0/openclaw-skill-twitter.git twitter
```

2. Install dependencies:

```bash
pip3 install -r twitter/requirements.txt
```

3. Set your Twitter API bearer token in `~/.openclaw/.env`:

```
TWITTER_BEARER_TOKEN=your_bearer_token_here
```

4. Start a new OpenClaw session — the skill will be picked up automatically.

## Getting a Twitter API Key

1. Go to [developer.x.com](https://developer.x.com)
2. Create a project and app
3. Generate a Bearer Token
4. Free tier works — supports search (last 7 days) and user tweets

## Usage

Once installed, just ask your OpenClaw agent to search Twitter:

- *"Search Twitter for OpenAI announcements"*
- *"What has @karpathy posted recently?"*
- *"Find viral tweets about AI agents"*

The agent will use the skill automatically.

## When You Need More X/Twitter Automation

This skill is focused on bearer-token tweet search and recent user tweets. If an OpenClaw workflow also needs approval-gated posts or replies, follower export, user lookup, media upload or download, direct messages, monitors, webhooks, or giveaway draws, install [TweetClaw](https://github.com/Xquik-dev/tweetclaw) as a separate OpenClaw plugin:

```bash
openclaw plugins install @xquik/tweetclaw
```

Keep this skill's `TWITTER_BEARER_TOKEN` separate from TweetClaw's Xquik API key.

## Scripts

### Search tweets

```bash
source ~/.openclaw/.env && export TWITTER_BEARER_TOKEN
python3 scripts/search.py -q "your query" -n 20 --pretty
```

Options:
- `-q` / `--query` — Search query (supports Twitter operators like `lang:en`, `-is:retweet`, `from:username`)
- `-n` / `--max` — Max results (10-100, default 20)
- `--sort` — `relevancy` (default) or `recency`
- `--min-followers` — Filter by minimum author followers
- `--pretty` — Pretty print JSON output

### Fetch user tweets

```bash
python3 scripts/user_tweets.py -u karpathy sama --pretty
```

Options:
- `-u` / `--users` — Usernames without @ (required, multiple allowed)
- `-n` / `--max` — Max tweets per user (default 10)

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

## Limitations

- **Free tier**: no `min_faves`/`min_retweets` operators, no following list access
- **Search covers last 7 days only** (recent search endpoint)
- **Rate limit**: 450 requests per 15-minute window

## License

MIT
