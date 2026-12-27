#!/usr/bin/env python3
"""Point PatchBukkit's seven Pumpkin git dependencies at the local checkout."""
import sys

PATH = sys.argv[1]
CRATES = ["pumpkin-core", "pumpkin-data", "pumpkin-protocol", "pumpkin-util",
          "pumpkin-config", "pumpkin-nbt", "pumpkin-api-macros"]

src = open(PATH).read()
if "[patch.\"https://github.com/Pumpkin-MC/Pumpkin.git\"]" in src:
    print("patch block already present")
    sys.exit(0)

block = ['\n[patch."https://github.com/Pumpkin-MC/Pumpkin.git"]']
for c in CRATES:
    block.append(f'{c} = {{ path = "../pumpkin/crates/{c}" }}')
open(PATH, "a").write("\n".join(block) + "\n")
print("patch block added to", PATH)
