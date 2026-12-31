# %%
def load_dict(filepath: str) -> list:
    dict = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            word = line.strip()
            if word:
                dict.append(word)
    return dict

posemo = load_dict("dict_posemo.txt")
print(f"Loaded {len(posemo)} words")
print(posemo[:20])

negemo = load_dict("dict_negemo.txt")
print(f"Loaded {len(negemo)} words")
print(negemo[:20])


# %%
input_text = "Today I feel so grateful and full of energy. The morning sun was warm and bright, and it instantly lifted my mood. At work, I felt confident and focused, and every small success made me proud and motivated. Spending time with friends in the evening filled me with joy and comfort, reminding me how lucky I am to have such supportive people in my life."
#所要辨認之文本

# %%
import re

def split_dict(dict_list):
    roots = []
    fullwords = []
    for item in dict_list:
        if item.endswith('*'):
            roots.append(item[:-1])
        else:
            fullwords.append(item)
    return roots, fullwords

posemo_roots, posemo_full = split_dict(posemo)
negemo_roots, negemo_full = split_dict(negemo)

words = [re.sub(r'[^\w]', '', w) for w in input_text.lower().split() if re.sub(r'[^\w]', '', w)]

def match_emotion(words, roots, fullwords):
    matched = []
    for word in words:
        if any(word.startswith(root) for root in roots) or word in fullwords:
            matched.append(word)
    return matched

posemo_words = match_emotion(words, posemo_roots, posemo_full)
negemo_words = match_emotion(words, negemo_roots, negemo_full)
posemo_count = len(posemo_words)
negemo_count = len(negemo_words)

print(f"Positive emotion words found: {posemo_words}")
print(f"Negative emotion words found: {negemo_words}")
print(f"Positive emotion words: {posemo_count}")
print(f"Negative emotion words: {negemo_count}")
text_count = len(words)
print(f"Total words: {text_count}")
posemo_ratio = posemo_count / text_count
negemo_ratio = negemo_count / text_count
print(f"Positive emotion ratio: {posemo_ratio:.2%}")
print(f"Negative emotion ratio: {negemo_ratio:.2%}")


