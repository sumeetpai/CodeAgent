# CodeAgent: An Autonomous AI Coding Agent

![Language](https://img.shields.io/badge/Python-3.10%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Framework](https://img.shields.io/badge/AI%20Framework-Google%20Gemini-orange)

An intelligent, command-line-driven AI agent capable of understanding and executing complex coding tasks by interacting with a local file system in a secure, sandboxed environment. Powered by the Google Gemini API, CodeAgent can plan and execute multi-step operations like code generation, file manipulation, and script execution.

---

## 🚀 Key Features

- **Autonomous Task Planning:** The agent can devise a step-by-step plan to fulfill a user's request.  
- **File System Interaction:** Securely lists directories, reads file contents, and writes to new or existing files.  
- **Code Execution:** Can run Python scripts within the designated working directory and analyze the output.  
- **Sandboxed Environment:** All operations are strictly constrained to a specified working directory (`/Calculator` in this example) to prevent unintended system access.  
- **Extensible Toolset:** The architecture is modular, allowing for easy addition of new functions and capabilities.  
- **Verbose Mode:** An optional `--verbose` flag provides detailed insight into the agent's thought process, including API token usage and function calls.  

---

## 🛠️ Project Architecture

CodeAgent operates through a loop that facilitates a conversation between the user, the Gemini model, and a set of predefined tools.

1. **Initialization (`main.py`):** The application loads the user's prompt and a system instruction that defines the agent's purpose and constraints.  
2. **Model Interaction:** The user's prompt is sent to the Gemini model along with the schemas of the available functions (`get_files_info`, `get_file_content`, `write_file`, `run_python_file`).  
3. **Function Calling:** The model determines which function (or "tool") to use to accomplish the user's goal and returns a `function_call` object.  
4. **Secure Dispatch (`call_function.py`):** The application receives the `function_call` and routes it to the appropriate Python function. This layer also enforces the working directory sandbox, ensuring the agent cannot access unauthorized paths.  
5. **Execution & Observation:** The function is executed (e.g., a file is read or a script is run), and the result (the "observation") is captured.  
6. **Response to Model:** The result is sent back to the Gemini model. This allows the model to process the outcome of its previous action and decide the next step.  
7. **Loop or Final Answer:** This cycle continues until the user's task is complete, at which point the model provides a final text-based answer.  

---

## ⚙️ Technology Stack

- **Core Language:** Python 3.10+  
- **AI Model:** Google Gemini API (`gemini-2.0-flash-001`)  
- **Libraries:**  
  - `google-generativeai`: The official Google client library for the Gemini API.  
  - `python-dotenv`: For managing environment variables (like API keys).  

---

## 📦 Setup and Installation

Follow these steps to get the agent running on your local machine.

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/CodeAgent.git
cd CodeAgent
```
### 2. Install Dependencies with uv
Make sure you have uv installed.

```bash
# Install dependencies
uv sync
```
### 3. Set Up Environment Variables
Create a file named .env in the root of the project directory and add your Gemini API key:

```bash
GEMINI_API_KEY="YOUR_API_KEY_HERE"
```
## ▶️ How to Use
Run the agent from the command line, providing a prompt as an argument. The prompt should be enclosed in quotes.

### Standard Mode
The agent will print the function calls it makes and the final result.

```bash
uv run main.py "Please list all the files in the current directory and then read the contents of the main python file."
```
### Verbose Mode
For a more detailed output, including the model's thinking process and token counts, use the --verbose flag.

```bash
uv run main.py "Refactor the calculator.py script to include a function for multiplication." --verbose
```
## 🔬 Core Components Explained
main.py: The entry point and main orchestration loop. It manages the conversation state with the Gemini model.

call_function.py: A secure dispatcher that maps the model's function calls to the actual Python functions and enforces the sandbox.

/functions/: A directory containing the individual tools the agent can use. Each file defines a specific capability and its schema for the model.

get_files_info.py: Lists files and directories.

get_file_content.py: Reads the content of a file.

write_file.py: Creates or overwrites a file.

run_python_file.py: Executes a Python script using a subprocess.

Calculator/: The sandboxed working directory. The agent can only read, write, and execute files within this folder.

## 🌟 Future Improvements
Add More Tools: Extend the agent's capabilities with new functions like running shell commands, fetching web pages, or interacting with APIs.

Interactive Chat Mode: Convert the single-prompt execution into an interactive chat session to allow for follow-up questions.

State Management: Implement a more robust way to manage state between prompts, allowing the agent to "remember" previous interactions in a long session.

Enhanced Error Handling: Improve feedback when a function fails, so the model has more context to self-correct.

## 📄 License
This project is licensed under the MIT License. See the LICENSE file for details.