def save_report(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def read_report(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()