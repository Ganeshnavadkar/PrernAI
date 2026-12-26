# Tokenizer component of the PrernaAI engine
class Tokenizer:
# Convert a sentence into individual words
    def tokenize(self, text):
# Convert text to lowercase and seprate words
        words = text.split()
# Return the list of the words
        return words
    # Define a function to generate a response from search results
def generate_response(results):

    # Check whether search results are available
    if not results:
        return "Sorry, I could not find an answer."

    # Create an empty response
    response = ""

    seen = set()

    # Count useful search results
    count = 0

    # Process each search result
    for result in results:
        # Get the title and description
        title = result.get("title", "")
        body = result.get("body", "")
        url = result.get("href", "")

        key = title.lower().strip()
        if key in seen:
            continue 
            seen.add(key)

        # Check whether the description is available
        if body:
            # Add formatted information to the response
            response += f"Title: {title}\nAnswer: {body[:300]}\nSource: {url}\n\n"

            # Increase the useful result count
            count += 1
    
    # Return the generated response
    return response