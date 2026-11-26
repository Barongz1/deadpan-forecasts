"""Deadpan Forecasts for Cities That Do Not Exist — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The forecast: a deadpan TV weather read for the invented city Blorpville — a 40% chance of falling spoons by noon, a low of 2 degrees, and one very confused umbrella.
TEXT = "In Blorpville, expect 40% chance of falling spoons by noon, with a low of 2 degrees and one very confused umbrella."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
