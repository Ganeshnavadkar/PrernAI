# import the tokenizer from the PrernaAI package from PrernaAI.engine  
from PrernaAI.engine import Tokenizer
# Create a tokenizer object
tokenizer = Tokenizer()
# Process a sample sentence
result = tokenizer.tokenize("I love Python programming")
# Display the tokenized words
print(result)