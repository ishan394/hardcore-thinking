# Manifesto Protocol (MCP) Integration for OpenRouter

This repository contains a Python-based command-line interface (CLI) tool that allows users to apply various thinking frameworks from the Manifesto Protocol to interact with Large Language Models (LLMs) via the OpenRouter API.

## Features

- **Interactive CLI:** A user-friendly command-line interface to guide you through complex thinking frameworks.
- **Dynamic Framework Menu:** The application automatically detects and lists the available frameworks from the `manifesto.json` file.
- **Context Engineering Framework (CEF):** A full, interactive implementation of the CEF to structure your problem-solving process.
- **Extensible Design:** Easily add new frameworks by defining them in `manifesto.json` and adding a corresponding function in the Python script.
- **Secure Configuration:** Your API key is loaded securely from an environment variable and is never hardcoded.

## Prerequisites

- Python 3.6 or higher
- The `requests` library (`pip install requests`)

## Configuration

Before running the application, you must set the `OPENROUTER_API_KEY` environment variable.

### Linux / macOS
```bash
export OPENROUTER_API_KEY="your_openrouter_api_key_here"
```

### Windows
```powershell
$Env:OPENROUTER_API_KEY="your_openrouter_api_key_here"
```

You can also set the following optional environment variables to identify your app on the OpenRouter dashboard:
- `YOUR_SITE_URL`: The URL of your project (e.g., a GitHub repository).
- `YOUR_SITE_NAME`: A name for your project.

## Usage

To run the application, simply execute the following command in your terminal:

```bash
python mcp_integration.py
```

The application will start, and you can select a framework from the menu to begin.

## The `manifesto.json` File

The `manifesto.json` file is the heart of this application. It contains the definitions, phases, and commands for all the thinking frameworks used by the tool. You can modify this file to change the existing frameworks or add new ones.

The application is designed to dynamically read from this file, so any changes you make will be reflected in the CLI the next time you run it.
