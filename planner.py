#!/usr/bin/env python3
"""Batch-generate YouTube Shorts plans from a topic list. No API key needed.
Usage: python3 planner.py topics.txt > plans.txt   (one topic per line)
"""
import sys

def plan(topic: str) -> str:
    return f"""TITLE: {topic} — Explained in 45 Seconds
HOOK (0-3s): Most people get {topic} completely wrong.
SCRIPT: [3-15s] One simple cause, one clear effect. [15-30s] One number, one example, one visual. [30-42s] Practical takeaway. [42-45s] Follow for one clear idea every day.
HASHTAGS: #shorts #explained #learn
CHECKLIST: vertical 1080x1920, captions, original media only, pin a question comment.
"""

if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8") if len(sys.argv) > 1 else sys.stdin
    topics = [l.strip() for l in src if l.strip()]
    print("\n---\n".join(plan(t) for t in topics) or "No topics given.")
