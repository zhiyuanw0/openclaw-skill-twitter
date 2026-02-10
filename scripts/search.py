#!/usr/bin/env python3
"""Search Twitter/X for recent tweets. Generic, topic-agnostic.

Usage:
    python3 search.py -q "query" [-n 20] [--sort relevancy|recency] [--json] [--pretty]

Output: JSON array of tweets with full metrics.

Environment:
    TWITTER_BEARER_TOKEN — required
"""

import argparse
import json
import os
import sys

import tweepy

TWEET_FIELDS = ["created_at", "public_metrics", "author_id", "lang", "entities"]
USER_FIELDS = ["name", "username", "verified", "public_metrics", "description"]


def get_client():
    bearer = os.environ.get("TWITTER_BEARER_TOKEN")
    if not bearer:
        print("Error: TWITTER_BEARER_TOKEN not set", file=sys.stderr)
        sys.exit(1)
    return tweepy.Client(bearer_token=bearer)


def parse_tweet(tweet, users):
    author = users.get(tweet.author_id)
    metrics = tweet.public_metrics or {}
    author_metrics = (author.public_metrics if author and hasattr(author, "public_metrics") else {}) or {}

    return {
        "id": str(tweet.id),
        "text": tweet.text,
        "author": author.username if author else "unknown",
        "author_name": author.name if author else "unknown",
        "author_bio": author.description if author and hasattr(author, "description") else "",
        "followers": author_metrics.get("followers_count", 0),
        "likes": metrics.get("like_count", 0),
        "retweets": metrics.get("retweet_count", 0),
        "replies": metrics.get("reply_count", 0),
        "bookmarks": metrics.get("bookmark_count", 0),
        "quotes": metrics.get("quote_count", 0),
        "impressions": metrics.get("impression_count", 0),
        "created_at": tweet.created_at.isoformat() if tweet.created_at else None,
        "url": f"https://x.com/i/status/{tweet.id}",
    }


def search_tweets(query, max_results=20, sort_order="relevancy"):
    client = get_client()
    try:
        resp = client.search_recent_tweets(
            query=query,
            max_results=max(min(max_results, 100), 10),
            sort_order=sort_order,
            tweet_fields=TWEET_FIELDS,
            user_fields=USER_FIELDS,
            expansions=["author_id"],
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return []

    if not resp.data:
        return []

    users = {u.id: u for u in (resp.includes.get("users") or [])}
    return [parse_tweet(t, users) for t in resp.data]


def main():
    parser = argparse.ArgumentParser(description="Search Twitter/X")
    parser.add_argument("--query", "-q", required=True, help="Search query")
    parser.add_argument("--max", "-n", type=int, default=20, help="Max results (10-100)")
    parser.add_argument("--sort", choices=["relevancy", "recency"], default="relevancy")
    parser.add_argument("--min-followers", type=int, default=0, help="Min author followers")
    parser.add_argument("--pretty", action="store_true", help="Pretty print JSON")
    args = parser.parse_args()

    results = search_tweets(args.query, args.max, args.sort)

    if args.min_followers > 0:
        results = [t for t in results if t["followers"] >= args.min_followers]

    indent = 2 if args.pretty else None
    print(json.dumps(results, indent=indent, ensure_ascii=False))


if __name__ == "__main__":
    main()
