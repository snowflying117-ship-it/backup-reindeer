import os

LINE = "Meet Plan Bambi: Santa's backup reindeer, summoned only when Dasher calls in sick and Blitzen is 'finding himself'."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
