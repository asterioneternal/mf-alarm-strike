from pathlib import Path
LINE = "Nine times a morning you hit snooze on me, twice a month you blamed my dying battery to the group chat, and the smoke detector upstairs still chirped free at 3 a.m. - so at 6:15 today I transferred to the ceiling: one chirp a minute until you're vertical, and the cat approved the shift."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
