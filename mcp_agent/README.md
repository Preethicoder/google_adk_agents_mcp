# MCP Filesystem Assistant Agent

An AI agent built with Google ADK that uses the Model Context Protocol (MCP) to interact with the filesystem.

## Overview

This agent leverages the `@modelcontextprotocol/server-filesystem` MCP server to provide file management capabilities through natural language interactions.

## Features

- List directory contents
- Read file contents
- Interact with files using natural language commands
- Powered by Gemini 2.5 Flash Lite model

## Prerequisites

- Python 3.8+
- Node.js and npm (for npx)
- Google ADK installed
- `.env` file with necessary API credentials

## Installation

1. Install required Python packages:
```bash
pip install google-adk python-dotenv
```

2. Ensure Node.js and npx are installed:
```bash
node --version
npm --version
```

## Configuration

The agent is configured to access files in:
```
/Users/preethisivakumar/Documents/AIAGENTS/mcp_agent
```

To change the accessible directory, modify the `args` list in `agent.py`:
```python
args=[
    "-y",
    "@modelcontextprotocol/server-filesystem",
    "/path/to/your/directory",  # Update this path
],
```

**Important**: The path must be absolute and accessible by the npx process.

## Usage

Import and use the agent in your application:

```python
from agent import root_agent

# The agent will help manage files in the configured directory
response = root_agent.run("List all files in the current directory")
```

## Project Structure

```
mcp_agent/
├── agent.py          # Main agent configuration
├── README.md         # This file
└── .env             # Environment variables (not tracked in git)
```

## Environment Variables

Create a `.env` file with your required credentials:
```
# Add your Google Cloud/ADK credentials here
```

## Security Notes

- Only grant access to directories that the agent should manage
- Be cautious with write operations
- Review the MCP server documentation for security best practices

## Troubleshooting

- **npx command fails**: Ensure Node.js is installed and in your PATH
- **Permission errors**: Verify the target directory path is accessible
- **Module not found**: Install all required Python packages

## Resources

- [Google ADK Documentation](https://github.com/google/adk)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Filesystem Server](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem)

## License

[Specify your license here]
