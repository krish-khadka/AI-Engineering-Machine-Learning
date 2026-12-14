words = ['python','ai','transform','rag','agent','llm','neural']

high_length_words = [word.upper() for word in words if len(word) >= 4]
print(high_length_words)