import os
import requests

# Read the architecture.md file from the parent directory
with open('../architecture.md', 'r') as f:
    architecture_content = f.read()

# Set up the API call (assuming OpenAI API)
api_key = os.getenv('OPENAI_API_KEY')
if not api_key:
    print("Please set the OPENAI_API_KEY environment variable.")
    exit(1)

url = 'https://api.openai.com/v1/chat/completions'
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json'
}
data = {
    'model': 'gpt-3.5-turbo',
    'messages': [
        {'role': 'system', 'content': 'You are an AI assistant that generates ideas based on given architecture.'},
        {'role': 'user', 'content': f'Based on this architecture description: {architecture_content}, generate some innovative ideas.'}
    ]
}

response = requests.post(url, headers=headers, json=data)
if response.status_code == 200:
    result = response.json()
    print(result['choices'][0]['message']['content'])
else:
    print(f"Error: {response.status_code} - {response.text}")