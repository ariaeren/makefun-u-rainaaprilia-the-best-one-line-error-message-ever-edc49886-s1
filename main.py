import os

ENTRY = "Error: build green. 47 tests skipped “temporarily” at commit 1,204. Run them before prod does."

def main() -> None:
    # The sealed gate wants UTF-8 text of 1..200 chars, not blank; fail loudly, never write junk.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() == ENTRY and ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

if __name__ == "__main__":
    main()
