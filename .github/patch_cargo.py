#!/usr/bin/env python3
"""Point PatchBukkit's seven Pumpkin git dependencies at the local checkout."""
import sys

PATH = sys.argv[1]
DIRNAME = sys.argv[2] if len(sys.argv) > 2 else "pumpkin"
CRATES = ["pumpkin-core", "pumpkin-data", "pumpkin-protocol", "pumpkin-util",
          "pumpkin-config", "pumpkin-nbt", "pumpkin-api-macros", "pumpkin-wasm-host"]

src = open(PATH).read()
if "[patch.\"https://github.com/Pumpkin-MC/Pumpkin.git\"]" in src:
    print("patch block already present")
    sys.exit(0)

block = ['\n[patch."https://github.com/Pumpkin-MC/Pumpkin.git"]']
import os
base = os.path.dirname(os.path.abspath(PATH))
for c in CRATES:
    if os.path.isdir(os.path.join(base, "..", DIRNAME, "crates", c)):
        block.append(f'{c} = {{ path = "../{DIRNAME}/crates/{c}" }}')
open(PATH, "a").write("\n".join(block) + "\n")
print("patch block added to", PATH)
