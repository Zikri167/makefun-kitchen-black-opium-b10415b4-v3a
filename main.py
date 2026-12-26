import os

ENTRY = """Midnight Espresso, White Flowers - original DIY perfume inspired by Black Opium notes, not its proprietary formula. Makes 30.00g.

Base: black coffee CO2 2.20g, vanilla absolute 1.05g, patchouli 0.45g, cedarwood 0.40g (4.10g). Heart: jasmine absolute 0.22g, orange blossom absolute 0.18g (0.40g). Top: pear accord 0.25g, pink pepper 0.12g (0.37g). Concentrate 4.87g (16.2%); perfumer's alcohol 96% 25.13g; total 30.00g.

Weigh base, heart, then top into an amber bottle (0.01g scale, tare between additions); warm thick coffee/vanilla in warm water if needed. Add alcohol slowly, cap, shake 1 minute, label/date. Macerate 3 weeks cool and dark: shake daily week one, then every few days. Rest 2 days; paper-filter if cloudy.

Dark bitter coffee leads; vanilla rounds it without dessert sweetness. Restrained white florals lift the middle; patchouli-cedar grounds the drydown.

Patch-test inner elbow 24-48 hours; stop if irritated. Flammable; avoid eyes and broken skin.
"""

def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
