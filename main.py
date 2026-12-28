# make.fun entry
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write('Whisk 200g flour, 2 tsp baking powder and salt with 300ml buttermilk and 1 egg until just lumpy, rest 10 minutes, fry ladles on a medium pan until bubbles pop, flip once, stack with salted butter.')
