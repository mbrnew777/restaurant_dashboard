import re
from collections import Counter

COMPLAINT_KEYWORDS = ["cold", "tasteless", "salty", "rude", "dirty", "waited", "terrible"]

def extract_common_complaint(texts):
    words = []
    for text in texts:
        text = text.lower()
        for word in COMPLAINT_KEYWORDS:
            if re.search(rf"\b{word}\b", text):
                words.append(word)
    if words:
        return Counter(words).most_common(1)[0][0]
    return "No common complaint"
