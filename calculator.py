def percent(part, whole):
    if whole == 0:
        raise ValueError("whole ต้องไม่เป็น 0")
    return part / whole * 100