import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.function_schemas import available_functions

def main():
    #Initialize the API connection
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API Key not found")
    client = genai.Client(api_key=api_key)

    #Parse user input to get a prompt
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt to the chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    #Call the API
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
        )
    response._from_response

    #Print output
    print_output(response, args.user_prompt, args.verbose)    

#Format and print response output with optional format options
def print_output(response, prompt, verbose = False):
    if verbose:
        print(f"User prompt: {prompt}")
        if response.usage_metadata == None:
            raise RuntimeError("Usage metadata not found. An error has occured with the  API call.")
        else:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else:
        print(f"Total tokens: {response.usage_metadata.prompt_token_count + response.usage_metadata.candidates_token_count}")
    if response.function_calls != None:
        for func_call in response.function_calls:
            print(f"Calling function: {func_call.name}({func_call.args})")
    else:
        print(f"Response:\n{response.text}")


if __name__ == "__main__":
    main()