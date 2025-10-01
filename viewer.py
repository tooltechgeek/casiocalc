# viewer.py

import scifi

# Split into lines of 21 chars
def split_lines(text, width=21):
    lines = []
    for line in text.split("\n"):
        while len(line) > width:
            lines.append(line[:width])
            line = line[width:]
        lines.append(line)
    return lines

# Split into pages of 6 lines
def split_pages(lines):
    pages = []
    for i in range(0, len(lines), 6):
        pages.append(lines[i:i+6])
    return pages

def show_page(page):
    for line in page:
        print(line)
    # fill empty lines if page shorter
    for _ in range(6 - len(page)):
        print("")

def main():
    lines = split_lines(scifi.text)
    pages = split_pages(lines)
    total = len(pages)
    current = 0

    while True:
        show_page(pages[current])
        cmd = input("<- exe>0=Xit")
        if cmd == "" and current < total-1:
            current += 1
        elif cmd == "-" and current > 0:
            current -= 1
        elif cmd == "0":
            break

main()
