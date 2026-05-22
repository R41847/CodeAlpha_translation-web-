import re
import emoji

def remove_emojis(text):
    return emoji.replace_emoji(text, replace='')

def remove_special_characters(text):
    return re.sub(r'[^a-zA-Z0-9\u0600-\u06FF\s]', '', text)
def remove_extra_spaces(text):
    return re.sub(r'\s+', ' ', text).strip()
def normalize_repeated_characters(text):
    return re.sub(r'(.)\1{2,}', r'\1', text)
def to_lowercase(text):
    return text.lower()
def preprocess_text(text):

    text = remove_emojis(text)

    text = remove_special_characters(text)

    text = normalize_repeated_characters(text)

    text = remove_extra_spaces(text)

    text = to_lowercase(text)

    return text

