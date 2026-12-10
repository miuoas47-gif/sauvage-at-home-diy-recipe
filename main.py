"""Sauvage at Home: one DIY recipe recreating the Dior Sauvage scent.

Writes the recipe as UTF-8 text to entry.txt in the output directory.
Deterministic: no arguments, no network, no randomness, no clock.
"""

import os

RECIPE = (
    "Sauvage at Home \u2014 30 ml eau de toilette, 15% concentrate\n"
    "\n"
    "Concentrate (4.5 ml): Calabrian bergamot oil 1.6 ml (32 drops); "
    "Sichuan pepper oil 0.5 ml (10 drops); lavender oil 1.1 ml "
    "(22 drops); star anise oil 0.3 ml (6 drops); ambroxan 0.20 g; "
    "vanilla absolute 0.8 ml (16 drops).\n"
    "\n"
    "1. Dissolve ambroxan in the bergamot oil in a 30 ml glass bottle, "
    "stirring until clear. 2. Add pepper, lavender and star anise, "
    "then vanilla; swirl gently. 3. Seal and macerate the concentrate "
    "in a cool dark place for 14 days, swirling daily. 4. Add 25.5 ml "
    "perfumer's alcohol (96% ethanol), seal, and rest 7 more days. "
    "5. Chill overnight, filter if cloudy, bottle.\n"
    "\n"
    "Bergamot opens bright and citrusy, the peppered lavender heart "
    "turns warm and floral-spicy, and ambroxan with vanilla leaves a "
    "smooth woody-ambery base.\n"
    "\n"
    "Safety: patch-test a diluted drop on the inner forearm and wait "
    "24 h. Alcohol is flammable \u2014 no flames or sparks; mix in a "
    "ventilated room. Store sealed and upright, away from heat, light, "
    "children.\n"
)


def main() -> None:
    # The sealed scorer only accepts 1-1000 characters of UTF-8 text.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} chars, must be 1-1000")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
