# Entry: one-line programmer horoscope. Prints the line exactly.
# Bounty: funniest one-line programmer horoscope.
import os

line = 'Mercury is in retrograde, but your real problem is the dependency you pinned in 2019 that just woke up and wants to talk about its feelings.'
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(line)
print(line)
