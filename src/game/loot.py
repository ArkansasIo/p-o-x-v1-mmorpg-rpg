# Loot rolling logic
import random

def roll_loot(loot_table, seed):
    random.seed(seed)
    results = []
    for entry in loot_table['entries']:
        if random.random() < entry['weight']:
            qty = random.randint(entry['min_qty'], entry['max_qty'])
            results.append({'item_id': entry['item_id'], 'qty': qty})
    return results
