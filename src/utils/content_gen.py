# Content generator for '100 of everything'
def generate_items():
    items = []
    for i in range(1, 101):
        items.append({
            "id": f"item-{i}",
            "name": f"Item {i}",
            "item_type": "WEAPON" if i % 2 == 0 else "ARMOR",
            "rarity": "COMMON",
            "required_level": 1,
            "max_stack": 1,
            "bind_type": "NONE",
            "vendor_value": 10,
            "data_json": {}
        })
    return items

# ... Add generators for monsters, NPCs, quests, zones, dungeons, raids, trials
