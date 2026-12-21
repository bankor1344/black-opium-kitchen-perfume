import os

ENTRY = """Black Opium-inspired perfume, 30g batch (about 17% fragrance oils):
Perfumer's alcohol 24.8g; vanilla absolute 1.4g, black coffee absolute 0.9g, jasmine absolute 0.7g, orange blossom absolute 0.5g, pear accord 0.4g, patchouli oil 0.6g, cedarwood oil 0.5g, pink pepper oil 0.2g. Oils total 5.2g.
1) Weigh the oils into a clean glass bottle, heaviest first, and swirl 1 minute until blended. 2) Add the alcohol slowly, cap, and shake 30 seconds. 3) Macerate in a cool, dark cupboard for 3-4 weeks, shaking gently every few days; the coffee and vanilla deepen as the pink pepper softens. 4) If cloudy, chill overnight, coffee-filter into a spray bottle, then cure 3 more days before wearing.
Patch test first: dab one drop inside the elbow and wait 24 hours. Skip it if skin turns red or itchy; never use on broken skin, near eyes, or near flame. Expect sweet coffee-vanilla warmth over soft white flowers. Inspired-by only, not the original."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
