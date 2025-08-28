import json
import os
import requests

# --- Configuration ---
API_HOST = 'https://openrouter.ai/api/v1'

# Load configuration from environment variables
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
YOUR_SITE_URL = os.environ.get("YOUR_SITE_URL", "http://localhost")
YOUR_SITE_NAME = os.environ.get("YOUR_SITE_NAME", "MCP Integration")

def check_api_key():
    """Check if the API key is set and exit if not."""
    if not OPENROUTER_API_KEY:
        print("Error: The OPENROUTER_API_KEY environment variable is not set.")
        print("Please set the environment variable and try again.")
        exit(1)

# --- Manifesto Protocol ---
def load_manifesto(filepath="manifesto.json"):
    """Loads the Manifesto Protocol from a JSON file."""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: The file '{filepath}' is not a valid JSON file.")
        return None

# --- OpenRouter API Interaction ---
def chat_with_openrouter(messages, model="openai/gpt-3.5-turbo"):
    """
    Sends a chat request to the OpenRouter API and returns the response.
    """
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "HTTP-Referer": YOUR_SITE_URL,
        "X-Title": YOUR_SITE_NAME,
        "Content-Type": "application/json"
    }

    data = {
        "model": model,
        "messages": messages
    }

    try:
        response = requests.post(f"{API_HOST}/chat/completions", headers=headers, json=data, timeout=30)

        if response.status_code == 401:
            print("Error: Authentication failed. Please check your OpenRouter API key.")
            return None
        elif response.status_code == 404:
            print(f"Error: Model '{model}' not found. Please check the model name.")
            return None

        response.raise_for_status()  # Raise an exception for other bad status codes (4xx or 5xx)
        return response.json()

    except requests.exceptions.HTTPError as e:
        print(f"Error: HTTP Error from OpenRouter API: {e.response.status_code} - {e.response.text}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Error: Could not connect to OpenRouter API. Please check your internet connection. Details: {e}")
        return None

# --- Framework Implementation ---

def _print_phase_intro(phase_num, phase_data):
    """Prints the introduction and details for a given phase."""
    try:
        phase_name = phase_data['Name']
        commands = phase_data['Commands']
        outputs = phase_data['Outputs']
    except KeyError as e:
        print(f"\nError: Malformed 'manifesto.json' in phase {phase_num}. Missing key: {e}")
        return False # Indicate failure

    print("\n" + "="*50)
    print(f"Phase {phase_num}: {phase_name}")
    print("="*50)
    print("Commands for this phase:")
    for command in commands:
        print(f"  - {command}")
    print("\nOutputs for this phase:")
    for output in outputs:
        print(f"  - {output}")
    return True # Indicate success

def run_cef_framework(manifesto):
    """Runs the Context Engineering Framework (CEF) interactively."""
    print("\n" + "*"*60)
    print(" " * 10 + "Running Context Engineering Framework (CEF)")
    print("*"*60)
    print("\nYou will be guided through the 5 phases of the CEF.")
    print("In each phase, provide your input based on the commands.")
    print("You can type 'exit' or 'quit' at any time to stop the framework.")

    try:
        cef = manifesto["ManifestoProtocol"]["Frameworks"]["CEF"]
        meta_principle = manifesto["ManifestoProtocol"]["MetaPrinciple"]
        phases = cef["Phases"]
    except KeyError as e:
        print(f"\nError: Malformed 'manifesto.json'. Missing key: {e}")
        print("Cannot run CEF framework.")
        return

    # Initialize conversation history with a system message
    system_message = f"""
You are an AI assistant helping a user apply the Context Engineering Framework (CEF).
Your guiding principle is the '{meta_principle.get('Name', 'Unnamed Principle')}': '{meta_principle.get('Definition', 'No definition provided.')}'
The user will provide input for each phase of the CEF. Your role is to analyze their input,
ask clarifying questions, and synthesize the information to help them achieve the phase's outputs.
"""
    messages = [{"role": "system", "content": system_message}]

    for phase_num, phase_data in phases.items():
        if not _print_phase_intro(phase_num, phase_data):
            continue # Skip to the next phase if intro fails

        print("\nPlease provide your input for this phase:")
        user_input = input("> ")

        if user_input.lower() in ['exit', 'quit']:
            print("Exiting CEF Framework.")
            break

        # Add user input to messages
        messages.append({"role": "user", "content": user_input})

        # Get AI response
        print("\n--- AI Assistant is thinking... ---")
        response = chat_with_openrouter(messages)

        if response and response.get("choices"):
            assistant_message = response["choices"][0]["message"]
            print(f"\nAssistant:\n{assistant_message['content']}")
            # Add assistant response to messages for context
            messages.append(assistant_message)
        else:
            print("\n--- Could not get a response from the AI assistant. ---")
            # Optionally, decide if the loop should break here

        if phase_num != str(len(cef["Phases"])): # Don't ask after the last phase
            proceed = input("\nProceed to the next phase? (y/n): ").lower()
            if proceed != 'y':
                break

    print("\n--- CEF Framework execution finished. ---")

def run_tdf_framework(manifesto):
    """Runs the Telescopic Deterministic Framework (TDF)."""
    print("\n--- Running Telescopic Deterministic Framework (TDF) ---")
    print("TDF Framework execution is not yet implemented.")

def run_acdf_framework(manifesto):
    """Runs the Academic Contextual-Deterministic Framework (ACDF)."""
    print("\n--- Running Academic Contextual-Deterministic Framework (ACDF) ---")
    print("ACDF Framework execution is not yet implemented.")

def run_sasf_framework(manifesto):
    """Runs the Semantic-Academic-Scholarly Framework (SASF)."""
    print("\n--- Running Semantic-Academic-Scholarly Framework (SASF) ---")
    print("SASF Framework execution is not yet implemented.")

def run_ihtf_framework(manifesto):
    """Runs the Integrated Hermeneutic-Telescopic Framework (IHTF)."""
    print("\n--- Running Integrated Hermeneutic-Telescopic Framework (IHTF) ---")
    print("IHTF Framework execution is not yet implemented.")

def run_ewdr_framework(manifesto):
    """Runs the Extended Wide-Deep Research (EWDR) framework."""
    print("\n--- Running Extended Wide-Deep Research (EWDR) framework ---")
    print("EWDR Framework execution is not yet implemented.")

# --- Main Application ---

def get_framework_function(key):
    """Returns the function for a given framework key."""
    # This mapping allows us to connect JSON keys to Python functions
    function_map = {
        "CEF": run_cef_framework,
        "TDF": run_tdf_framework,
        "ACDF": run_acdf_framework,
        "SASF": run_sasf_framework,
        "IHTF": run_ihtf_framework,
        "EWDR": run_ewdr_framework,
    }
    return function_map.get(key)

def main():
    """Main function to run the MCP integration application."""
    check_api_key()

    print("="*60)
    print(" " * 12 + "Manifesto Protocol (MCP) Integration")
    print("="*60)
    print("Welcome! This application allows you to use various thinking frameworks")
    print("to interact with an AI assistant powered by OpenRouter.")

    manifesto = load_manifesto()
    if not manifesto:
        print("\nCould not load the manifesto.json file. Exiting.")
        return

    try:
        json_frameworks = manifesto["ManifestoProtocol"]["Frameworks"]
    except KeyError:
        print("\nError: Malformed 'manifesto.json'. Missing 'Frameworks' section.")
        return

    # Dynamically build the menu
    menu_items = {}
    for i, (key, data) in enumerate(json_frameworks.items(), 1):
        full_name = data.get("FullName", key)
        menu_items[str(i)] = {
            "key": key,
            "name": f"{key} ({full_name})",
            "func": get_framework_function(key)
        }

    try:
        while True:
            print("\n" + "-"*60)
            print("Please select a framework to begin:")
            for key, item in menu_items.items():
                status = "" if item["func"] else " (Not Implemented)"
                print(f"  [{key}] {item['name']}{status}")

            exit_option = len(menu_items) + 1
            print(f"  [{exit_option}] Exit")
            print("-"*60)

            choice = input(f"Enter your choice (1-{exit_option}): ")

            if choice in menu_items:
                selected = menu_items[choice]
                if selected["func"]:
                    selected["func"](manifesto)
                else:
                    print(f"\nSorry, the '{selected['name']}' framework is not yet implemented.")
            elif choice == str(exit_option):
                print("\nThank you for using the MCP Integration. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user. Exiting.")

if __name__ == "__main__":
    main()
