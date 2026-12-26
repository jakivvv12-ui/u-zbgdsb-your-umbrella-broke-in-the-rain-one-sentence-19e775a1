import os

TEXT = (
    "In my defense, you opened me into a sideways gust and sprinted for the "
    "9:04 train, expecting eight bargain ribs to negotiate with bin-throwing weather."
)


def main() -> None:
    text = " ".join(TEXT.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    out_dir = env_dir or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
