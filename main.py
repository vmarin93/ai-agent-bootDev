import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="ChatBot")
parser.add_argument("user_prompt", type=str)
parser.add_argument("--verbose", action="store_true")
args = parser.parse_args()


def main():
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[available_functions]
        ),
    )
    if response.usage_metadata is None:
        raise RuntimeError("Usage metadata is missing in the response.")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    function_results = []
    if response.function_calls:
        for function in response.function_calls:
            function_call_result = call_function(function)
            if not function_call_result.parts:
                raise Exception(
                    "The result of the function call should have a non-empty parts list"
                )
            if function_call_result.parts[0].function_response is None:
                raise Exception(
                    "The function response should not be None but a FunctionResponse object"
                )
            if function_call_result.parts[0].function_response.response is None:
                raise Exception(
                    "The response on the FunctionResponse object should not be None. It should be the actual response of the function the agent tried to run"
                )
            function_results.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(f"Response: {response.text}")


if __name__ == "__main__":
    main()
