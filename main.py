import os

TEXT = "Dad's grilled cheese: spread mayo, not butter, on the outside; fry low till the crust shatters and the cheddar pulls in ropes — eat it standing up, pretending it's just a snack."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
