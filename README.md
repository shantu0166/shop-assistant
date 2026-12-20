# Shop Assistant

**Demo video:** [Watch the 48-second demo](https://youtu.be/QAQsvfHV96g)

A small AI helper that answers customers' questions for a shop, using only the shop's own FAQ.

## What it does

- Reads the shop's information from `faq.txt`.
- Answers customer questions using only that information.
- Says "I don't know, please call the shop" when the answer isn't in the FAQ, instead of making something up.

## Why it matters

Small shops answer the same questions all day: opening hours, delivery, prices. This helper answers them instantly and never invents answers.

## How to run it

1. Install Python and run `pip install google-genai`.
2. Get a free API key from Google AI Studio and store it in the `GEMINI_API_KEY` environment variable.
3. Run `python shop_assistant.py` and type a question.

## Tested on

Questions about hours, delivery, payment, returns and allergies, plus questions it should refuse to guess, such as menu items the shop doesn't sell.
