from pathlib import Path
LINE = "Nine months of you hammering my snooze button and calling me unreliable in front of guests, so this morning I rang once, right on time, for the cat \u2014 at least she says thank you."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
