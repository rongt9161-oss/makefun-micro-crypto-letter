import os

# Entry for make.fun: Write the Letter a Friend Needs After Their First Crypto Mistake.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Dear friend, I know that hollow feeling — refreshing the chart like it owes you an apology. It doesn't, and neither do you. My first mistake cost me a month of rent, and the lesson that stuck was simple: decide what you can afford to lose before you buy, write it down, and let the note make the hard calls. You are not behind; you just paid tuition early. Take a week off the charts, keep the amount small enough to sleep through, and stay in the game. — Someone who has been exactly here"
# 489 characters — inside the 1-700 gate. No trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
