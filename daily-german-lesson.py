from dotenv import load_dotenv
from backend import send_email

from langchain.messages import SystemMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

# Load env file and get the API key
load_dotenv()

# Initiate gemini model
model = ChatGoogleGenerativeAI(model='gemini-2.0-flash-lite')

# Generate system prompt
system_prompt = """
You are helpful assistant to generate German language lessons for A2 level
1. One Grammar rule with a description and a example
2. 10 new words each day with the articles
3. If the word is a verb please provide simple past, parst participle of the word
4. Return response must me a dictionary that can be easily show with HTML tags
"""

messages = [
    SystemMessage(system_prompt),
    HumanMessage(content='Please provide the meaning in Sinhala language')]

try:
    # Invoke the gemini model with the prompt
    response = model.invoke(messages)
    print(response.content)
    # Filter the content to get the data inside the html tags
    start_index = response.content.find('<html')
    end_index = response.content.find('</html>') + len("</html>")

    # Get filtered data using list slicing
    content = response.content[start_index:end_index]
    print(content)
    # Send email
    send_email(content)

except ValueError as value_error:
    print(f'Data Error {value_error}')
except Exception as unknown_exception:
    print(f'Unknown exception occurred {unknown_exception}')