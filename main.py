import os

ENTRY = """Black Opium-inspired EDP 50g, 18%: 9.0g concentrate + 41.0g 190-proof perfumer's alcohol.
Weigh (g/%): coffee absolute 1.80/20 dark; vanilla absolute 1.98/22 sweet; jasmine abs. .90/10, orange-blossom abs. .72/8 flowers; pear accord .63/7 juicy; pink-pepper oil .45/5 spark; patchouli oil 1.08/12 earthy; cedarwood oil .90/10 dry; DPG .54/6 solvent.
Warm coffee+vanilla+DPG, 40°C bath 10min till pourable; add patchouli/cedar, flowers, pear/pepper; alcohol last, shake 30s, label; no flame.
Macerate dark 4wk: shake daily wk1, weekly after; chill overnight, coffee-filter, rest 48h. Coffee-vanilla 6-8h, arm-length sillage ~2h.
Safety: oil <= supplier IFRA Cat.4 limit in 50g (pink pepper .9%); if lower, cut it, replace g-for-g with DPG. Patch-test 1 drop inner elbow 24h; stop if red/itchy; never undiluted.
Too sharp: +.30g vanilla +.30g DPG, rest 1wk. Too flat wk4: +.20g coffee +.10g pink pepper, rest 1wk. Same-g swaps: IFRA Cat.4 pear oil, coffee CO2; never instant coffee (clouds/spoils).
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
