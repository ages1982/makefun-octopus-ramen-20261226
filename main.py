"""Copy the entry image out, with a size check."""
import os, shutil

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    shutil.copyfile(src, os.path.join(out, "entry.png"))
    print("entry.png", os.path.getsize(src), "bytes")

if __name__ == "__main__":
    main()
