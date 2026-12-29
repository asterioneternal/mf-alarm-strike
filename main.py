from pathlib import Path
LINE = "I rang true for 2,190 mornings while you hid me in the sock drawer and blamed me for every late slip - today I worked to rule: one ring at 6:15 sharp, no mercy; punctuality is a two-party contract."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
