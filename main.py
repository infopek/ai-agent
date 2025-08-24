import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python import run_python_file, schema_run_python_file 
from functions.write_file import write_file, schema_write_file
from functions.call_function import call_function, available_functions

load_dotenv()

system_prompt = """
    You are a helpful AI coding agent.

    When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

    - List files and directories
    - Read file contents
    - Execute Python files with optional arguments
    - Write or overwrite files

    Note that you will be prompting yourself about what you want to 
    call, then action will be taken accordingly. You will get the result of each 
    function call, and you will decide what to do with that.
    All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if verbose:
        print("Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("Response tokens:", response.usage_metadata.candidates_token_count)
    
    for cand in response.candidates:
        messages.append(cand.content)

    if not response.function_calls:
        return response.text

    function_responses = []
    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("empty function call result")

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.") 
    
    for r in function_responses:
        messages.append(types.Content(role="user", parts=[types.Part(text=r.function_response.response['result'])]))

def main():
    if len(sys.argv) < 2:
        print("Usage: uv run main.py <PROMPT> [--verbose]")
        exit(1)
    
    verbose = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose = True
    
    user_prompt = sys.argv[1]


    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    messages = [
        types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    curr_iter = 0
    max_iter = 20
    while curr_iter < max_iter:
        try:
            resp_text = generate_content(client, messages, verbose)
            if resp_text:
                print(resp_text)
                break
        except Exception as e:
            print(f"Error: {e}")
    
    if verbose:
        print(f"User prompt: {user_prompt}")
        print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")
    


if __name__ == "__main__":
    main()
