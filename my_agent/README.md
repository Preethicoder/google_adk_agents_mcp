# URL Context Agent

An AI agent built with Google Generative AI SDK that uses URL context tools to fetch and analyze content from web pages.

## Overview

This agent leverages the `url_context` tool to retrieve content from URLs and perform comparative analysis. The example implementation compares recipes from different websites.

## Features

- Fetch content from web URLs
- Compare information across multiple sources
- Natural language understanding of web content
- Safety filter handling with detailed error reporting
- Powered by Gemini 2.5 Flash Lite model

## Prerequisites

- Python 3.8+
- Google Generative AI SDK
- Valid Google API key

## Installation

Install required Python packages:
```bash
pip install google-generativeai
```

## Configuration

### API Key Setup

**⚠️ Security Warning**: The current implementation has the API key hardcoded. This is **not recommended** for production use.

**Recommended approach:**

1. Create a `.env` file in the project directory:
```env
GOOGLE_API_KEY=your_api_key_here
```

2. Update `agent2.py` to load from environment:
```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('GOOGLE_API_KEY')
client = genai.Client(api_key=api_key)
```

3. Install python-dotenv:
```bash
pip install python-dotenv
```

## Usage

Run the agent to compare recipes:

```bash
python agent2.py
```

### Customizing URLs

Modify the URLs in `agent2.py` to compare different web pages:

```python
url1 = "https://example.com/page1"
url2 = "https://example.com/page2"

response = client.models.generate_content(
    model=model_id,
    contents=f"Your comparison prompt for {url1} and {url2}",
    config=GenerateContentConfig(tools=tools)
)
```

## Project Structure

```
my_agent/
├── agent2.py         # Main agent implementation
├── README.md         # This file
└── .env             # Environment variables (recommended, not tracked in git)
```

## Safety Features

The agent includes comprehensive safety filter handling:

- Checks for blocked content
- Reports safety ratings when content is filtered
- Gracefully handles failed requests
- Provides detailed error messages

### Safety Rating Categories

Common safety categories include:
- HARM_CATEGORY_HARASSMENT
- HARM_CATEGORY_HATE_SPEECH
- HARM_CATEGORY_SEXUALLY_EXPLICIT
- HARM_CATEGORY_DANGEROUS_CONTENT

## Example Output

When successful, the agent will print:
```
[Comparison of ingredients from both recipes]
[Analysis of cooking times]
[Other relevant comparisons]
```

## Error Handling

The implementation handles several error scenarios:

1. **Content blocked by safety filters**: Displays safety ratings
2. **No response candidates**: Reports complete request failure
3. **Missing content parts**: Gracefully handles empty responses

## Troubleshooting

### Common Issues

**API Key Invalid**
```
Error: Invalid API key
```
Solution: Verify your Google API key is correct and has the necessary permissions.

**Content Blocked**
```
Response content is NONE. The request may have been blocked by safety filters.
```
Solution: Review the safety ratings output and modify your prompt if needed.

**Import Errors**
```
ModuleNotFoundError: No module named 'google.genai'
```
Solution: Install the required package: `pip install google-generativeai`

## Best Practices

1. **Never commit API keys**: Use environment variables
2. **Add .env to .gitignore**: Prevent accidental key exposure
3. **Use try-except blocks**: Add error handling for network issues
4. **Rate limiting**: Be mindful of API quotas
5. **Validate URLs**: Ensure URLs are accessible before making requests

## Resources

- [Google Generative AI Documentation](https://ai.google.dev/docs)
- [Gemini API Reference](https://ai.google.dev/api)
- [URL Context Tool Documentation](https://ai.google.dev/gemini-api/docs/grounding)

## Security Considerations

- Store API keys securely in environment variables
- Use `.gitignore` to exclude sensitive files
- Review safety settings for your use case
- Monitor API usage and set appropriate quotas

## License

[Specify your license here]
