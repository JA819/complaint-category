import re
from datetime import datetime, timedelta

_EPOCH = datetime(1899, 12, 30)
_SN_PATTERN = re.compile(r"\d{5,6}|\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2}:\d{2})?")


def _sn2date(sn: str) -> str:
    if re.fullmatch(r"\d{5,6}", sn):
        return (_EPOCH + timedelta(days=int(sn))).strftime("%Y-%m-%d")

    match = re.fullmatch(r"(\d{4}-\d{2}-\d{2})(?: \d{2}:\d{2}:\d{2})?", sn.strip())
    if match:
        return match.group(1)

    return sn


def drop_first_col(line: str) -> str:
    parts = line.split("|", 1)
    if len(parts) > 1:
        return parts[1].strip()
    return ""


def main(arg1: str, arg2: list) -> dict:
    blocks = arg1.strip().split("\n\n")
    if not blocks:
        return {"result": ""}

    lines = blocks[0].strip().splitlines()
    if len(lines) < 3:
        raise ValueError("输入文本至少需要 3 行")

    header1, header2, header3 = lines[0], lines[1], lines[2]
    body_lines = lines[3:]

    if len(body_lines) != len(arg2):
        raise ValueError(f"body 行数({len(body_lines)}) 与 arg2 长度({len(arg2)}) 不匹配")

    new_body = []
    for raw, extra in zip(body_lines, arg2):
        converted = _SN_PATTERN.sub(lambda m: _sn2date(m.group(0)), raw)
        first, second = (extra.split("，", 1) + ["", ""])[:2]
        new_body.append(f"{converted} | {first} | {second} |")

    markdown_lines = [
        f"{drop_first_col(header1)} | Unnamed | Unnamed |",
        f"{drop_first_col(header2)} | ------ | ------ |",
        f"{drop_first_col(header3)} | 第一层级分类 | 第二层级分类 |",
        *new_body,
    ]

    return {"result": "\n".join(markdown_lines)}
