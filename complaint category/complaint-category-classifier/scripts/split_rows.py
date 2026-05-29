def main(arg1: str) -> dict:
    # First block is treated as the target markdown table block.
    blocks = arg1.split("\n\n")
    first_block = blocks[0] if blocks else ""

    lines = first_block.split("\n")
    num = len(lines)

    # Rebuild each body row by prefixing the third header line.
    if num > 3:
        for i in range(3, num):
            lines[i] = lines[2] + "\n" + lines[i]
        lines = lines[3:]

    return {"result": lines}
