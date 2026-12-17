import os

TEXT = """Mahogany Teakwood-inspired kitchen candle (original blend from public notes, not the proprietary formula)
Makes one 220 g candle.
Weigh: 200 g soy-coconut wax; fragrance 20 g total (10% load): 8 g mahogany-type fragrance oil, 6 g black teakwood-type, 4 g dark oak-type, 2 g frosted lavender-type. Wick: one 3 g cotton-core wick sized for a 75 mm jar, glued center.
1) Melt wax in a double boiler to 75°C, never over direct heat.
2) Off heat at 65°C, stir in fragrance a full 2 minutes so it binds.
3) Pour slowly at 57°C into a warmed jar; center the wick with a clothespin.
4) Cool undisturbed 24 h; cure 7 days before the first burn.
Safety: burn on a heatproof tray, trim wick to 5 mm, never leave unattended or burn over 4 hours."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
