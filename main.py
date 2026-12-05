#!/usr/bin/env python3
"""Write the Indonesia in One Line entry to /output/entry.txt."""
import os

LINE = "Surf Bali at sunrise, hike a live volcano by noon, and feast on rendang under the stars — Indonesia packs a lifetime of wonder into a single trip, and you'll leave already planning your return."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
