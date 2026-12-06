def parse(text: str) -> dict:
    '''
      1. Read the text
      2. Make sure the text starts with '{' and ends with '}'
      3. If not, raise an error
      4. If there is some shit inside, parse it...
    '''
    parsed_data = {}
    if text.strip().startswith("{") and text.strip().endswith("}"):
        # Remove the curly braces and split the text into key-value pairs
        content = text[1:-1].strip()
        if content:
            pairs = content.split(",")
            for pair in pairs:
                key, value = pair.split(":")
                parsed_data[key.strip()] = value.strip()
    else:
        raise ValueError(
            "Input text must be a valid JSON-like string enclosed in curly braces."
        )

    return parsed_data


if __name__ == "__main__":
    sample_text = "{}"
    parsed_data = parse(sample_text)
    print(parsed_data)
