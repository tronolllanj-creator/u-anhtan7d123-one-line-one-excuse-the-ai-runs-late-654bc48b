# MAKEFUN entry
import os

LINE = "Sorry I'm late; my sentient vacuum routine rebooted mid-sweep and left me clinging to the ceiling fan."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    file_path = os.path.join(out_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
