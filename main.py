from pathlib import Path

entry = "Daniel, Mrs. Chen watered your plastic monstera twice while I died holding your 'back Sunday' note, and now you water me every morning — one of us still hasn't noticed."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
