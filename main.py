import os

TEXT = """Iris Praline Solid Balm (inspired by La Vie Est Belle, original DIY, 30.0g tin)
Carrier: beeswax 8.0g, jojoba oil 17.0g.
Top: pear accord 0.6g, blackcurrant accord 0.4g.
Heart: iris butter 1.2g, jasmine absolute 0.6g, orange blossom absolute 0.5g.
Base: praline accord 0.7g, vanilla absolute 0.5g, patchouli oil 0.3g, tonka bean absolute 0.2g.
Total 30.0g (fragrance 5.0g, 16.7%; heart-led).
Melt beeswax with jojoba in a bain-marie, then cool to about 50C, still liquid. Weigh notes on a 0.1g scale; stir in base, then heart, then top, 20 seconds each. Pour into a clean 30g tin, tap out bubbles, lid once set. Rest cool and dark 5-7 days to macerate and cure; warm with a fingertip, press to pulse points.
Patch test: dab a little on your inner elbow, wait 24h; stop if irritation occurs."""

with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
