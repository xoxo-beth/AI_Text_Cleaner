
import re
import unicodedata


def clean_text(text):

    # Step 1: Normalize Unicode characters
    text = unicodedata.normalize("NFKC", text)

    # Step 2: Remove Markdown code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)

    # Step 3: Remove Markdown headings
    text = re.sub(
        r"^\s{0,3}#{1,6}\s*",
        "",
        text,
        flags=re.MULTILINE
    )

    # Step 4: Remove Markdown bold and italic markers
    text = re.sub(r"\*{1,3}(.*?)\*{1,3}", r"\1", text)
    text = re.sub(r"_{1,3}(.*?)_{1,3}", r"\1", text)

    # Step 5: Remove inline code markers
    text = text.replace("`", "")

    # Step 6: Convert underscores to spaces
    text = text.replace("_", " ")

    # Step 7: Remove Markdown links but keep link text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)

    # Step 8: Remove common bullet symbols
    text = re.sub(r"^[\s]*[•▪◦●]\s*", "", text, flags=re.MULTILINE)

    # Step 9: Keep useful characters
    cleaned_characters = []

    allowed_punctuation = set(
        ".,!?;:'\"()-+=$/%&<>[]{}"
    )

    for character in text:

        category = unicodedata.category(character)

        if category.startswith(("L", "N")):
            cleaned_characters.append(character)

        elif character in allowed_punctuation:
            cleaned_characters.append(character)

        elif character in "\n\t ":
            cleaned_characters.append(character)

    text = "".join(cleaned_characters)

    # Step 10: Remove repeated punctuation
    text = re.sub(r"([.,!?;:])\1+", r"\1", text)

    # Step 11: Clean unnecessary spaces
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
