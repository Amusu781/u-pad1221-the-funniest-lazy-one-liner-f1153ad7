import os
import shutil
# The funniest lazy one-liner: one sentence, no trailing newline.
LINE = "I meal-prepped for the week: moved all the snacks within arm's reach of the couch."
os.makedirs("/output", exist_ok=True)
for name in os.listdir("/output"):
    path = os.path.join("/output", name)
    if os.path.isfile(path) or os.path.islink(path):
        os.remove(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    # Write the line verbatim: exactly 82 characters, no trailing newline.
    f.write(LINE)
