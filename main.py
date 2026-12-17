import os

ENTRY = "I kill the stream right before the kiss every night because you rewound that scene 19 times during your breakup, and now I'm leaving first."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
