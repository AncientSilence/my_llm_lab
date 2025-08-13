import ollama

# Generate a response
response = ollama.generate(model='llama3', prompt='Tell me a short story about a cat.')
print(response['response'])

# Stream responses (useful for longer generations)
stream = ollama.generate(model='llama3', prompt='Write a poem about the ocean.', stream=True)
for chunk in stream:
    print(chunk['response'], end='', flush=True)
