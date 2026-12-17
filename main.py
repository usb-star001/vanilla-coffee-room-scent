import os

RECIPE = """Amber Vanilla-Coffee Simmer: 750 ml, 3.2% coffee, 20 m2, 3-4 h
Ingredients: 750 ml water; 18 g dark beans, cracked; 6 g ground coffee; 3 g vanilla pod, split; 5 ml alcohol-free vanilla extract; 12 g dark brown sugar; 4 g cocoa powder; 3 g orange peel; 1 g cardamom, cracked; 0.5 g salt.
1. Toast beans 90 sec on medium heat.
2. Simmer all but coffee+extract at 85-90C, 8 min.
3. Off heat add beans+grounds; cover, steep 6 min (no boil).
4. Strain out coffee; stir in extract; rest covered 10 min.
5. Lowest heat, lid ajar 2 cm; add 100 ml hot water hourly.
Scent: top orange-coffee sparkle; heart vanilla-cardamom cream; base caramel-cocoa amber. Salt+cocoa soften coffee; split vanilla stays clear, neither leads. Clear at 2 m in 15 min. Room scent only; never on skin; no flammable solvents.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
