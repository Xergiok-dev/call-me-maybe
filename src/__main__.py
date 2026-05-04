import argparse
import json
from llm_sdk import Small_LLM_Model

def parse_args():
    parser = argparse.ArgumentParser(description="Function calling tool")
    parser.add_argument("--functions_definition", default="data/input/functions_definition.json")
    parser.add_argument("--input", default="data/input/function_calling_tests.json")
    parser.add_argument("--output", default="data/output/function_calls.json")    
    return parser.parse_args()


def load_json(path):
    try:
        with open(path) as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: File not found: {path}")
        return None  
    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from the file: {path}")
        return None  
    return data

if __name__ == "__main__":
    args = parse_args()
    functions = load_json(args.functions_definition)
    prompts = load_json(args.input)
    if functions is None or prompts is None:
        print("Error: Could not load input files. Exiting.")
        exit(1)
    try:
        model = Small_LLM_Model()
    except Exception as e:
        print(f"Error: Failed to load model: {e}")
        exit(1)