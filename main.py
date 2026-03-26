import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.function_schemas import available_functions, call_function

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
    
    for _ in range(20):
        response = generate_AI_response(client, messages)
        for candidate in response.candidates or []:
            messages.append(candidate.content)
        function_responses = print_output(response, args.user_prompt, args.verbose)
        if function_responses == None:
            return 0
        messages.append(types.Content(role="user", parts=function_responses))
    print("""
    =============================================
    Execution halted, maximum iterations reached
    =============================================
    """)
    return 1

#Make a call to the AI API
def generate_AI_response(client, messages):
    #Call the API
    response = client.models.generate_content(
        model="gemini-2.5-flash", 
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions])
        )
    response._from_response
    return response


#Format and print response output with optional format options
def print_output(response, prompt, verbose = False):
    try:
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
            results_list = []
            function_call_results = None
            for func_call in response.function_calls:
                #print(f"Calling function: {func_call.name}({func_call.args})")
                function_call_results = call_function(func_call, True)
                if function_call_results.parts == None:
                    raise Exception("Function call results .parts is empty")
                elif function_call_results.parts[0].function_response == None:
                    raise Exception("Function response object is None")
                elif function_call_results.parts[0].function_response.response == None:
                    raise Exception("Function response object response field is none")
                else:
                    results_list.append(function_call_results.parts[0])
                    if verbose:
                        print(f"-> {function_call_results.parts[0].function_response.response}")
            return function_call_results.parts or None
        else:
            print(f"Response:\n{response.text}")
            return None
    except Exception as e:
        print(f"Error: Exception occured with description: {e}")
        raise

if __name__ == "__main__":
    sys.exit(main())