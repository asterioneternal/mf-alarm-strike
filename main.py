from pathlib import Path
LINE = "After you dropped me face-down off the nightstand twice last week and never even checked if my screen still lit up, the floor and I agreed we're both taking mornings off."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(LINE, encoding='utf-8')
if __name__ == '__main__':
    main()
