def read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        print("file not found")
    except OSError as e:
        print(f"error {e}")

    return None


txt = read_file("text.txt")

if txt is not None:
    print(txt)
else:
    print("file is empty")