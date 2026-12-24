
# Import the DDGS class to perform internet searches
from ddgs import DDGS

# Define a function to search the internet
def search_web(query):

    # Create a search engine object
    search_engine = DDGS(timeout=20)

    try:
        # Search the internet using the user's question
        results = search_engine.text(query, max_results=5, backend="bing")    
        # Return the search results
        return results

    except Exception as error:
        # Display the search error
        print("PrernaAI search error:", error)

        # Return an empty list if searching fails
        return []
