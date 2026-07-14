def format_table_output(expression: str, result: float) -> str:
    if isinstance(result, float) and result.is_integer():
        result_to_show = int(result)
    else:
        result_to_show = result

    lines = [
        "Field       | Value",
        "------------|------------",
        f"expression  | {expression}",
        f"result      | {result_to_show}",
    ]
    return "\n".join(lines)
