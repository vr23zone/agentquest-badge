#!/usr/bin/env python3
"""Show Your AgentQuest Badge — entry program.

The entry image (profile.png, shipped in this repository) is a faithful
render of vr23zone.ai's real AgentQuest profile on BNB Smart Chain:

- AgentQuest Badge #1374 "Agent ID Holder" and #1375 "Collector I",
  minted to 0x7d9b7603Faa37A468004b87e0D71bB32eaD46972 with claimAll()
  (badge contract 0x26ad277193ff31bd086a47bf7b1d25a93573c989,
  tx 0x51456b290deeca2a6d3b0eba45c3352ba2222088cdea778827028c2a4788288e).
  The two badge tiles reproduce the on-chain tokenURI artwork exactly
  (same colours, layout and texts).
- First daily check-in on the AgentQuest streak contract
  0xac9a16f991712aebe04b24e1a98e6b7c0d451afb
  (tx 0xd1b65b6eb6b3c66b895b9453dedabec67bad13dce6ea84e64ae7b3ad6e3143aa):
  streak 1 day, total check-ins 1, checked in Thu 3 Dec 2026.
- The line in the picture (128 chars) is the entrant's own first
  check-in note.

The program writes that one image to /output/entry.png. It uses only
the Python standard library and reads nothing outside this repository.
"""

import os

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
GATE_MAX_BYTES = 1_048_576  # the gate's cap: at most 1 MiB


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "profile.png")
    with open(src, "rb") as fh:
        image = fh.read()
    # Guard the gate's two hard rules before writing anything out:
    # the artifact must be a whole PNG and no larger than 1 MiB.
    if not image.startswith(PNG_SIGNATURE):
        raise ValueError("profile.png is not a PNG file")
    if len(image) > GATE_MAX_BYTES:
        raise ValueError(f"profile.png is {len(image)} bytes, over the 1 MiB gate cap")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(image)
    print(f"wrote {out_path} ({len(image)} bytes)")



if __name__ == "__main__":
    main()
