import os

# The cat reviews the human's whole life — job, money, dating — by the
# only metrics that matter: breakfast timing, warm spots, sofa rights.
ENTRY = (
    "Two stars: you rise at 6:47 for a boss you mock, spend it on a flat "
    "where the sunny chair is 'for guests,' serve breakfast 11 minutes "
    "late, and date people who ask if I'm allowed on the sofa."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
