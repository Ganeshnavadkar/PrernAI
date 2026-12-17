# Import the DDGS class to perform internet searches
from ddgs import DDGS
# Define a function to search the internet using the user's question
def search_web(query):

    # Create a search engine object
    search_engine = DDGS()

    # Search the internet using the user's question
    results = search_engine.text(query, max_results=5)

    # Return the search results to the calling program
    return results

