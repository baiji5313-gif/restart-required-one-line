import os

ENTRY = 'Restart required: I found the perfect moment—40 unsaved tabs, one unsent email, and your last working thought. Updates will now install your regret.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
