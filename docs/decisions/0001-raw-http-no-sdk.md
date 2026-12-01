# 0001: Call the Claude API with raw HTTP, no SDK
Status: active
Date: no data
Context: All model calls go through `app/api_client.py`.
Decision: Use raw HTTP requests (`requests`) to the Messages API instead of the Anthropic SDK.
Alternatives: The official SDK (not used).
Consequences: This is a rule of the author's learning plan, so the author sees what the SDK would hide. Retries, streaming, caching headers etc. must be written by hand.
