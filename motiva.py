#!/usr/bin/env python3
"""Motiva – Tiny CLI to display a random motivational quote.

Usage:
    python3 motiva.py
"""
import random
import sys

# List of quotes – feel free to extend!
quotes = [
    "The only way to do great work is to love what you do. – Steve Jobs",
    "Success is not final, failure is not fatal: It is the courage to continue that counts. – Winston Churchill",
    "Believe you can and you're halfway there. – Theodore Roosevelt",
    "What you get by achieving your goals is not as important as what you become by achieving your goals. – Zig Ziglar",
    "Don't watch the clock; do what it does. Keep going. – Sam Levenson",
    "Your time is limited, don't waste it living someone else's life. – Steve Jobs",
    "The future belongs to those who believe in the beauty of their dreams. – Eleanor Roosevelt",
]

def main():
    quote = random.choice(quotes)
    print(f"\"{quote}\"")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
