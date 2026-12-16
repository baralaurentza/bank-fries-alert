import os

# The 2 A.M. Bank Text, one line.
#
# Tournament notes, from the comedy-writer and one-liner skills:
# - Premise first: the bank texts you about a tiny purchase
#   it knows you cannot actually afford right now.
# - Specificity is the engine: $4.99 fries, 2 a.m., and a
#   balance of $3.18 make the scene instantly visible.
# - The turn is tone. A fraud alert becomes a compliment,
#   because the bank is impressed, not alarmed, by you.
# - Punch word last: confidence. The bank admires the nerve
#   of ordering fries with less money than they cost.
# - Economy check: alert format, two numbers, one verdict,
#   nothing after the punchline, one line exactly.
# - Voice: polite corporate text message, quietly judging.

LINE = (
    "ALERT: $4.99 fries at 2 a.m. Balance: $3.18. "
    "We are not mad, just impressed by the confidence."
)


# Revision: the bank applauds, quietly, in writing.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
