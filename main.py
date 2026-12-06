import os

LINE = 'Noodle — because on his first night home he poured himself out of the carrier, across the floor, and into the gap behind the fridge.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
