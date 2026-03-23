import os
from dotenv import load_dotenv
from google import genai

def main():
    print("Hello from cancer!")
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key not found")
    client = genai.Client(api_key=api_key)
    prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    response = client.models.generate_content(model="gemini-2.5-flash", 
                                    contents=prompt)
    print(f"User Prompt: {prompt}")
    if response.usage_metadata == None:
        raise RuntimeError("Usage metadata not found. An error has occured with the  API call.")
    else:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"Response:\n{response.text}")

if __name__ == "__main__":
    main()
