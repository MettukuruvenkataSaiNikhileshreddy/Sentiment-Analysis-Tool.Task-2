

positive_words = [
    "good", "great", "excellent", "happy", "love", "like",
    "amazing", "nice", "awesome", "best", "wonderful",
    "satisfied", "enjoyed", "perfect", "helpful"
]

negative_words = [
    "bad", "worst", "sad", "hate", "terrible", "awful",
    "poor", "disappointed", "boring", "problem", "issue",
    "failure", "delay", "complaint", "angry", "slow", "lost"
]

print("=" * 50)
print("        SENTIMENT ANALYSIS TOOL")
print("        Console Based Application")
print("=" * 50)
print("Instructions:")
print("• Enter any sentence or question")
print("• The system will predict the sentiment")
print("• Type 'exit' to stop the program")
print("-" * 50)

while True:
    user_text = input("\nEnter text: ")

    if user_text.lower() == "exit":
        print("\nThank you for using the Sentiment Analysis Tool")
        print("=" * 50)
        break

    text = user_text.lower()
    words = text.split()

    pos = 0
    neg = 0

    for w in words:
        if w in positive_words:
            pos += 1
        elif w in negative_words:
            neg += 1

    # Decision logic
    if pos > neg:
        sentiment = "POSITIVE"
    elif neg > pos:
        sentiment = "NEGATIVE"
    else:
        if "not" in words or "no" in words or "?" in text:
            sentiment = "NEGATIVE"
        else:
            sentiment = "POSITIVE"

    print("\nAnalysis Result")
    print("-" * 50)
    print("Input Text       :", user_text)
    print("Detected Sentiment:", sentiment)
    print("-" * 50)
