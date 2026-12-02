from datetime import datetime

def convert_date(date_text):
    date_text = date_text.strip()

    # 20260401
    if "/" not in date_text:
        return datetime.strptime(date_text, "%Y%m%d")

    # 2026/4/1や2026/04/01
    year, month, day = date_text.split("/")

    return datetime(int(year),int(month),int(day))