# LLM API Gateway

An OpenAI-compatible gateway. Prefix the model with openai, groq, gemini, or ollama and the route is chosen for you.

People look this up as `openai compatible api gateway github` when they want source code they can run, read, and change.

## Features

- openai/gpt-4.1-mini routes to OpenAI.
- groq/, gemini/, and ollama/ routes are built in.
- Unknown prefixes are rejected.
- The outbound body uses the provider model name, not the prefix.

## Quick start

```bash
python llm_api_gateway.py
python test_llm_api_gateway.py
```

## Example

```python
from llm_api_gateway import Gateway
print(Gateway().route("groq/llama-3.1-8b-instant", "Hello")["provider"])
```

## How it fits together

Gateway.route() returns the provider, URL path, and JSON body. Add authentication in the HTTP layer from environment variables, never from this file.

## Limits

This is the router. It does not hold API keys and it does not send the request.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
