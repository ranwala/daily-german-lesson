from dotenv import load_dotenv
from backend import send_email, germen_lesson_to_html
from dbservice import get_topic

from langchain.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Load env file and get the API key
load_dotenv()

# Get daily topic
topic = get_topic()

# Initiate gemini model
model = ChatGoogleGenerativeAI(model='gemini-2.0-flash-lite')

# Generate system prompt
system_prompt = f"""
You are a helpful assistant that generates daily German lessons for A2 level learners. 
Each lesson must include:

1. One German grammar rule:
   - Complete description in simple language about {topic}.
   - Provide a clear examples demonstrating the rule.

2. Ten new German words:
   - Include the article for each noun (der, die, das) or verb form.
   - For verbs, include:
     - simple past (Präteritum)
     - past participle (Partizip II)
   - For nouns and adjectives, include only the article and base form.

3. **Output ONLY a JSON** and nothing else. So it can be easily rendered with HTML, like this:

{{
  "grammar": {{
    "rule": "...",
    "description": "...",
    "example": "..."
  }},
  "vocabulary": [
    {{"word": "...", "article": "...", "simple_past": "...", "past_participle": "...", "sinhala_meaning": "..."}},
    {{"word": "...", "article": "..."}},
    ...
  ]
}}

Always provide exactly one grammar rule with example, and exactly 10 words per day.
Use simple, clear language suitable for A2 learners.

"""

messages = [
    SystemMessage(system_prompt),
    HumanMessage(content='Please provide the meaning in Sinhala language')]

def main():

    try:
        # Invoke the gemini model with the prompt
        response = model.invoke(messages)
        print(response.content)
        # Generate HTML template
        #html_template = germen_lesson_to_html(response.content)

        # Send email
        #send_email(html_template)

    except ValueError as value_error:
        print(f'Data Error {value_error}')
    except Exception as unknown_exception:
        print(f'Unknown exception occurred {unknown_exception}')


if __name__ == '__main__':
    main()