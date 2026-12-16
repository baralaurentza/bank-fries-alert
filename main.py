import os
LINE = 'ALERT: $4.99 fries at 2 a.m. Balance: $3.18. We are not mad, just impressed by the confidence.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Revision: confidence noted by the bank.
