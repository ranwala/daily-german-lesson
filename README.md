# 🇩🇪 German A2 Lesson Generator
A lightweight Python project that uses an LLM (Gemini) to automatically generate daily

## German A2 lessons, including:

- 1 grammar rule (with description + example)
- 10 vocabulary words (with articles, verb forms)
- Output as a Python dictionary
- Rendered into a clean HTML email template
- Delivered via your preferred email service (SMTP, Gmail API, SES, etc.)

## Features
- Generates daily A2-level grammar lessons
- Provides vocabulary with verb conjugations
- Uses an LLM with a structured system prompt
- Automatic cleaning of LLM output (removes ```python fences, text noise, explanations)
- Converts lessons into HTML email format
- Easy to integrate with schedulers (cron, Airflow, GitHub Actions)

## Requirements

- Python 3.7 or later
- The following Python packages:
    - `treepoem`
    - `string`
    - `numpy`

## Installation

1. **Clone the repository:**

    ```
    https://github.com/ranwala/daily-german-lesson.git
    cd daily-german-lesson
    pip install -r requirements.txt
    ```

3. **How to run**
    ```
    python daily-german-lesson.py
    ```

## Configuration
Create a .env file, and add below:
- GOOGLE_API_KEY=your_model_key
- GMAIL_APP_PASSWORD=your app password
- GMAIL_SENDER=your@email.com
- GMAIL_RECEIVERS=target2@email.com,target2@email.com


## Author

Chandu Ranwala 
[GitHub Profile](https://github.com/ranwala)

---




