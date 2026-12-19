def calculate_score(done, total):
    return round(done / total * 100)


def get_message(score, name):
    if score >= 70:
        return f"{name}, you were productive today!"
    elif score >= 40:
        return f"{name}, you were not that much productive ,you will improve tomorrow! "
    else:
        return f"{name}, you were not productive today!!"


def parse_duration(text):
    text = text.strip().lower()
    number_text = text.rstrip("abcdefghijklmnopqrstuvwxyz ")
    if number_text == "":
        return 0
    unit = text.lstrip("1234567890. ")
    hours = float(number_text)
    if unit.startswith("m"):
        hours = hours / 60
    return hours
