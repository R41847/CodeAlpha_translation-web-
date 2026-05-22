from deep_translator import GoogleTranslator
from langdetect import detect
def translate_text(text, source_lang, target_lang):
        translated = GoogleTranslator(
        source=source_lang,
        target=target_lang
    ).translate(text)
        return {
    "translated": translated,
    "source": source_lang,
    "target": target_lang,
    "original": text
}