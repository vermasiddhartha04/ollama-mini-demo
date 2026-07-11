import requests

print("=" * 50)
print("OLLAMA AI TEXT SUMMARIZER")
print("=" * 50)

text = input("\nEnter your text: ")

prompt = f"""
Summarize the following text in simple and short words.

Text:
{text}
"""

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama3.2",
    "prompt": prompt,
    "stream": False
}

print("\nAI is generating summary...")

try:
    response = requests.post(url, json=data)

    response.raise_for_status()

    result = response.json()

    print("\n" + "=" * 50)
    print("AI SUMMARY")
    print("=" * 50)

    print(result["response"])

except requests.exceptions.ConnectionError:
    print("\nError: Ollama is not running.")

except Exception as error:
    print("\nError:", error)