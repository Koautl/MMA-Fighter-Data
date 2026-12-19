#!/usr/bin/env python3
"""Read the dataset locally without network access."""

import json
from pathlib import Path


dataset_path = Path(__file__).parents[1] / "fighters.json"
fighters = json.loads(dataset_path.read_text(encoding="utf-8"))

print(f"records: {len(fighters)}")
print(json.dumps(fighters[0], indent=2, ensure_ascii=False))
