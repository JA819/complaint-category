def main(arg1: str) -> dict:
    # Split by triple newlines and keep the second segment when present.
    parts = arg1.split("\n\n\n")

    if len(parts) > 1:
        result = parts[1]
    else:
        result = parts[0]

    return {"result": result}
