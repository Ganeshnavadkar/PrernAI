from PrernaAI.search import search_web

question = input("Ask PrernaAI: ")

from PrernaAI.engine import generate_response

results = search_web(question)

print("PrernaAI Search Results:")
# Generate a response using the search results
answer = generate_response(results)

# Display the generated response
print("PrernaAI:", answer)