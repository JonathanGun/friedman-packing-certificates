# Friedman packing certificates

Certificates for 73 packings of regular polygons and circles in regular polygons and circles that beat the values published on
[Erich Friedman's Packing Center](https://erich-friedman.github.io/packing/) (submitted to him on 14 December 2026). The
packings were found with [PolyPack](https://polypack.fly.dev) and are posted there.

## Checking them

```
pip install mpmath
python check.py                                  # all 73
python check.py certificates/squinpen/n39.json   # one
```

`check.py` reads every number in a certificate as an exact decimal and checks, with interval arithmetic (mpmath, 160 bits),
that every piece lies inside the container and that no two pieces overlap (touching is allowed). When it passes, the
container side (or radius, for a circle container) in the certificate is a proven upper bound for that problem.

## Pictures

`pictures/<page>/` has three pictures of each packing: `-friedman` in the style of his page, `-overlay` with ours (red) drawn
over his published picture (grey), and `-contacts` with a dot wherever two pieces, or a piece and the container, touch, and
loose pieces in orange.

## Format

```json
{
 "problem": "squares in a pentagon", "N": 4, "M": 5, "n": 39,
 "friedman_page_value": "5.13564+",
 "container": {"cx": "...", "cy": "...", "side": "...", "first_vertex_angle": "..."},
 "pieces": [{"x": "...", "y": "...", "angle": "..."}]
}
```

- Pieces are regular N-gons of side 1, or circles of radius 1/2 when N = 0. Vertex k of a piece is at angle
  `angle` + π/2 + 2πk/N from its centre `(x, y)`.
- A polygon container is a regular M-gon of side `side` with vertex k at angle `first_vertex_angle` + 2πk/M from its centre
  `(cx, cy)`. A circle container (M = 0) has `radius` in place of `side` and the angle.

The site's own coordinates touch to within about 1e-9, which is too close to prove. So each certificate spreads the pieces
out from the container centre by a factor of 1 + ε, with the smallest ε from 1e-12 that the checker proves, and grows the
container to match. The certified sizes are therefore a hair above the site's values, and still below Friedman's.

## Records

| Problem | n | Container (side, or radius for a circle) | Friedman's page before | Certificate | Pictures |
|---|---|---|---|---|---|
| circles in a hexagon | 22 | 2.9758749 | 2.975875+ | [n22.json](certificates/cirinhex/n22.json) | [overlay](pictures/cirinhex/n22-overlay.png), [contacts](pictures/cirinhex/n22-contacts.png) |
| hexagons in a circle | 29 | 5.5135696 | 5.51357+ | [n29.json](certificates/hexincir/n29.json) | [overlay](pictures/hexincir/n29-overlay.png), [contacts](pictures/hexincir/n29-contacts.png) |
| hexagons in a circle | 43 | 6.6175297 | 6.61753+ | [n43.json](certificates/hexincir/n43.json) | [overlay](pictures/hexincir/n43-overlay.png), [contacts](pictures/hexincir/n43-contacts.png) |
| hexagons in a circle | 47 | 6.9103079 | 6.91069+ | [n47.json](certificates/hexincir/n47.json) | [overlay](pictures/hexincir/n47-overlay.png), [contacts](pictures/hexincir/n47-contacts.png) |
| hexagons in a circle | 49 | 7.0420592 | 7.04206+ | [n49.json](certificates/hexincir/n49.json) | [overlay](pictures/hexincir/n49-overlay.png), [contacts](pictures/hexincir/n49-contacts.png) |
| hexagons in a hexagon | 29 | 5.9989395 | 5.99894+ | [n29.json](certificates/hexinhex/n29.json) | [overlay](pictures/hexinhex/n29-overlay.png), [contacts](pictures/hexinhex/n29-contacts.png) |
| hexagons in a hexagon | 50 | 7.7182990 | 7.71830+ | [n50.json](certificates/hexinhex/n50.json) | [overlay](pictures/hexinhex/n50-overlay.png), [contacts](pictures/hexinhex/n50-contacts.png) |
| hexagons in an octagon | 37 | 4.9671399 | 4.96714+ | [n37.json](certificates/hexinoct/n37.json) | [overlay](pictures/hexinoct/n37-overlay.png), [contacts](pictures/hexinoct/n37-contacts.png) |
| hexagons in an octagon | 39 | 5.0673099 | 5.06731+ | [n39.json](certificates/hexinoct/n39.json) | [overlay](pictures/hexinoct/n39-overlay.png), [contacts](pictures/hexinoct/n39-contacts.png) |
| hexagons in a square | 36 | 10.7624003 | 10.76836+ | [n36.json](certificates/hexinsqu/n36.json) | [overlay](pictures/hexinsqu/n36-overlay.png), [contacts](pictures/hexinsqu/n36-contacts.png) |
| hexagons in a square | 46 | 12.0369971 | 12.03926+ | [n46.json](certificates/hexinsqu/n46.json) | [overlay](pictures/hexinsqu/n46-overlay.png), [contacts](pictures/hexinsqu/n46-contacts.png) |
| hexagons in a square | 49 | 12.3467875 | 12.34679+ | [n49.json](certificates/hexinsqu/n49.json) | [overlay](pictures/hexinsqu/n49-overlay.png), [contacts](pictures/hexinsqu/n49-contacts.png) |
| hexagons in a triangle | 47 | 18.4170195 | 18.41702+ | [n47.json](certificates/hexintri/n47.json) | [overlay](pictures/hexintri/n47-overlay.png), [contacts](pictures/hexintri/n47-contacts.png) |
| octagons in a circle | 43 | 9.1867480 | 9.18675+ | [n43.json](certificates/octincir/n43.json) | [overlay](pictures/octincir/n43-overlay.png), [contacts](pictures/octincir/n43-contacts.png) |
| octagons in a circle | 45 | 9.3508199 | 9.35082+ | [n45.json](certificates/octincir/n45.json) | [overlay](pictures/octincir/n45-overlay.png), [contacts](pictures/octincir/n45-contacts.png) |
| octagons in a circle | 46 | 9.4683538 | 9.46857+ | [n46.json](certificates/octincir/n46.json) | [overlay](pictures/octincir/n46-overlay.png), [contacts](pictures/octincir/n46-contacts.png) |
| octagons in a circle | 47 | 9.5600993 | 9.56022+ | [n47.json](certificates/octincir/n47.json) | [overlay](pictures/octincir/n47-overlay.png), [contacts](pictures/octincir/n47-contacts.png) |
| octagons in a circle | 50 | 9.7968106 | 9.79711+ | [n50.json](certificates/octincir/n50.json) | [overlay](pictures/octincir/n50-overlay.png), [contacts](pictures/octincir/n50-contacts.png) |
| octagons in a hexagon | 28 | 8.1411781 | 8.14118+ | [n28.json](certificates/octinhex/n28.json) | [overlay](pictures/octinhex/n28-overlay.png), [contacts](pictures/octinhex/n28-contacts.png) |
| octagons in a hexagon | 31 | 8.5544791 | 8.55448+ | [n31.json](certificates/octinhex/n31.json) | [overlay](pictures/octinhex/n31-overlay.png), [contacts](pictures/octinhex/n31-contacts.png) |
| octagons in a hexagon | 32 | 8.6366884 | 8.63669+ | [n32.json](certificates/octinhex/n32.json) | [overlay](pictures/octinhex/n32-overlay.png), [contacts](pictures/octinhex/n32-contacts.png) |
| octagons in a hexagon | 34 | 8.7933796 | 8.79338+ | [n34.json](certificates/octinhex/n34.json) | [overlay](pictures/octinhex/n34-overlay.png), [contacts](pictures/octinhex/n34-contacts.png) |
| octagons in a hexagon | 39 | 9.5016886 | 9.50169+ | [n39.json](certificates/octinhex/n39.json) | [overlay](pictures/octinhex/n39-overlay.png), [contacts](pictures/octinhex/n39-contacts.png) |
| octagons in a hexagon | 44 | 9.9969215 | 9.99712+ | [n44.json](certificates/octinhex/n44.json) | [overlay](pictures/octinhex/n44-overlay.png), [contacts](pictures/octinhex/n44-contacts.png) |
| octagons in a hexagon | 45 | 10.1873037 | 10.18798+ | [n45.json](certificates/octinhex/n45.json) | [overlay](pictures/octinhex/n45-overlay.png), [contacts](pictures/octinhex/n45-contacts.png) |
| octagons in a hexagon | 47 | 10.3272331 | 10.32874+ | [n47.json](certificates/octinhex/n47.json) | [overlay](pictures/octinhex/n47-overlay.png), [contacts](pictures/octinhex/n47-contacts.png) |
| octagons in a hexagon | 50 | 10.6665689 | 10.66657+ | [n50.json](certificates/octinhex/n50.json) | [overlay](pictures/octinhex/n50-overlay.png), [contacts](pictures/octinhex/n50-contacts.png) |
| octagons in an octagon | 34 | 6.5675189 | 6.56752+ | [n34.json](certificates/octinoct/n34.json) | [overlay](pictures/octinoct/n34-overlay.png), [contacts](pictures/octinoct/n34-contacts.png) |
| octagons in an octagon | 48 | 7.7246182 | 7.72465+ | [n48.json](certificates/octinoct/n48.json) | [overlay](pictures/octinoct/n48-overlay.png), [contacts](pictures/octinoct/n48-contacts.png) |
| octagons in a pentagon | 28 | 9.9708593 | 9.97086+ | [n28.json](certificates/octinpen/n28.json) | [overlay](pictures/octinpen/n28-overlay.png), [contacts](pictures/octinpen/n28-contacts.png) |
| octagons in a pentagon | 36 | 11.2869300 | 11.28693+ | [n36.json](certificates/octinpen/n36.json) | [overlay](pictures/octinpen/n36-overlay.png), [contacts](pictures/octinpen/n36-contacts.png) |
| octagons in a pentagon | 37 | 11.4268393 | 11.42684+ | [n37.json](certificates/octinpen/n37.json) | [overlay](pictures/octinpen/n37-overlay.png), [contacts](pictures/octinpen/n37-contacts.png) |
| octagons in a pentagon | 45 | 12.5069783 | 12.50698+ | [n45.json](certificates/octinpen/n45.json) | [overlay](pictures/octinpen/n45-overlay.png), [contacts](pictures/octinpen/n45-contacts.png) |
| octagons in a pentagon | 46 | 12.6503797 | 12.65068+ | [n46.json](certificates/octinpen/n46.json) | [overlay](pictures/octinpen/n46-overlay.png), [contacts](pictures/octinpen/n46-contacts.png) |
| octagons in a pentagon | 47 | 12.7614254 | 12.76143+ | [n47.json](certificates/octinpen/n47.json) | [overlay](pictures/octinpen/n47-overlay.png), [contacts](pictures/octinpen/n47-contacts.png) |
| octagons in a square | 31 | 13.7332289 | 13.73323+ | [n31.json](certificates/octinsqu/n31.json) | [overlay](pictures/octinsqu/n31-overlay.png), [contacts](pictures/octinsqu/n31-contacts.png) |
| octagons in a square | 38 | 15.1071188 | 15.10712+ | [n38.json](certificates/octinsqu/n38.json) | [overlay](pictures/octinsqu/n38-overlay.png), [contacts](pictures/octinsqu/n38-contacts.png) |
| octagons in a square | 39 | 15.2011783 | 15.20118+ | [n39.json](certificates/octinsqu/n39.json) | [overlay](pictures/octinsqu/n39-overlay.png), [contacts](pictures/octinsqu/n39-contacts.png) |
| octagons in a square | 45 | 16.3833477 | 16.38335+ | [n45.json](certificates/octinsqu/n45.json) | [overlay](pictures/octinsqu/n45-overlay.png), [contacts](pictures/octinsqu/n45-contacts.png) |
| octagons in a square | 46 | 16.4742484 | 16.47425+ | [n46.json](certificates/octinsqu/n46.json) | [overlay](pictures/octinsqu/n46-overlay.png), [contacts](pictures/octinsqu/n46-contacts.png) |
| octagons in a triangle | 18 | 16.4091099 | 16.40911+ | [n18.json](certificates/octintri/n18.json) | [overlay](pictures/octintri/n18-overlay.png), [contacts](pictures/octintri/n18-contacts.png) |
| octagons in a triangle | 29 | 20.4257678 | 20.42577+ | [n29.json](certificates/octintri/n29.json) | [overlay](pictures/octintri/n29-overlay.png), [contacts](pictures/octintri/n29-contacts.png) |
| octagons in a triangle | 36 | 21.7746280 | 21.77463+ | [n36.json](certificates/octintri/n36.json) | [overlay](pictures/octintri/n36-overlay.png), [contacts](pictures/octintri/n36-contacts.png) |
| octagons in a triangle | 38 | 23.1742992 | 23.17430+ | [n38.json](certificates/octintri/n38.json) | [overlay](pictures/octintri/n38-overlay.png), [contacts](pictures/octintri/n38-contacts.png) |
| octagons in a triangle | 40 | 23.5597010 | 23.55971+ | [n40.json](certificates/octintri/n40.json) | [overlay](pictures/octintri/n40-overlay.png), [contacts](pictures/octintri/n40-contacts.png) |
| octagons in a triangle | 46 | 25.2817175 | 25.28172+ | [n46.json](certificates/octintri/n46.json) | [overlay](pictures/octintri/n46-overlay.png), [contacts](pictures/octintri/n46-contacts.png) |
| octagons in a triangle | 50 | 26.1421031 | 26.14215+ | [n50.json](certificates/octintri/n50.json) | [overlay](pictures/octintri/n50-overlay.png), [contacts](pictures/octintri/n50-contacts.png) |
| pentagons in a circle | 47 | 5.6778577 | 5.67786+ | [n47.json](certificates/penincir/n47.json) | [overlay](pictures/penincir/n47-overlay.png), [contacts](pictures/penincir/n47-contacts.png) |
| pentagons in a square | 40 | 9.2737490 | 9.27375+ | [n40.json](certificates/peninsqu/n40.json) | [overlay](pictures/peninsqu/n40-overlay.png), [contacts](pictures/peninsqu/n40-contacts.png) |
| pentagons in a square | 42 | 9.5031890 | 9.50319+ | [n42.json](certificates/peninsqu/n42.json) | [overlay](pictures/peninsqu/n42-overlay.png), [contacts](pictures/peninsqu/n42-contacts.png) |
| pentagons in a square | 44 | 9.7606574 | 9.76066+ | [n44.json](certificates/peninsqu/n44.json) | [overlay](pictures/peninsqu/n44-overlay.png), [contacts](pictures/peninsqu/n44-contacts.png) |
| pentagons in a square | 45 | 9.8510165 | 9.85102+ | [n45.json](certificates/peninsqu/n45.json) | [overlay](pictures/peninsqu/n45-overlay.png), [contacts](pictures/peninsqu/n45-contacts.png) |
| pentagons in a triangle | 26 | 11.4549598 | 11.45496+ | [n26.json](certificates/penintri/n26.json) | [overlay](pictures/penintri/n26-overlay.png), [contacts](pictures/penintri/n26-contacts.png) |
| pentagons in a triangle | 41 | 14.2379766 | 14.23798+ | [n41.json](certificates/penintri/n41.json) | [overlay](pictures/penintri/n41-overlay.png), [contacts](pictures/penintri/n41-contacts.png) |
| pentagons in a triangle | 42 | 14.3731559 | 14.37320+ | [n42.json](certificates/penintri/n42.json) | [overlay](pictures/penintri/n42-overlay.png), [contacts](pictures/penintri/n42-contacts.png) |
| pentagons in a triangle | 43 | 14.4789795 | 14.47898+ | [n43.json](certificates/penintri/n43.json) | [overlay](pictures/penintri/n43-overlay.png), [contacts](pictures/penintri/n43-contacts.png) |
| pentagons in a triangle | 50 | 15.6603187 | 15.66032+ | [n50.json](certificates/penintri/n50.json) | [overlay](pictures/penintri/n50-overlay.png), [contacts](pictures/penintri/n50-contacts.png) |
| squares in a hexagon | 41 | 4.3540904 | 4.35410+ | [n41.json](certificates/squinhex/n41.json) | [overlay](pictures/squinhex/n41-overlay.png), [contacts](pictures/squinhex/n41-contacts.png) |
| squares in a hexagon | 45 | 4.5294962 | 4.52969+ | [n45.json](certificates/squinhex/n45.json) | [overlay](pictures/squinhex/n45-overlay.png), [contacts](pictures/squinhex/n45-contacts.png) |
| squares in a hexagon | 50 | 4.7058503 | 4.70693+ | [n50.json](certificates/squinhex/n50.json) | [overlay](pictures/squinhex/n50-overlay.png), [contacts](pictures/squinhex/n50-contacts.png) |
| squares in an octagon | 36 | 2.9280287 | 2.92863+ | [n36.json](certificates/squinoct/n36.json) | [overlay](pictures/squinoct/n36-overlay.png), [contacts](pictures/squinoct/n36-contacts.png) |
| squares in an octagon | 38 | 3.0203294 | 3.02033+ | [n38.json](certificates/squinoct/n38.json) | [overlay](pictures/squinoct/n38-overlay.png), [contacts](pictures/squinoct/n38-contacts.png) |
| squares in a pentagon | 39 | 5.1356177 | 5.13564+ | [n39.json](certificates/squinpen/n39.json) | [overlay](pictures/squinpen/n39-overlay.png), [contacts](pictures/squinpen/n39-contacts.png) |
| squares in a pentagon | 44 | 5.4373194 | 5.43732+ | [n44.json](certificates/squinpen/n44.json) | [overlay](pictures/squinpen/n44-overlay.png), [contacts](pictures/squinpen/n44-contacts.png) |
| squares in a pentagon | 46 | 5.5572193 | 5.55722+ | [n46.json](certificates/squinpen/n46.json) | [overlay](pictures/squinpen/n46-overlay.png), [contacts](pictures/squinpen/n46-contacts.png) |
| squares in a triangle | 44 | 10.8870580 | 10.88706+ | [n44.json](certificates/squintri/n44.json) | [overlay](pictures/squintri/n44-overlay.png), [contacts](pictures/squintri/n44-contacts.png) |
| triangles in an octagon | 43 | 2.0950645 | 2.09508+ | [n43.json](certificates/triinoct/n43.json) | [overlay](pictures/triinoct/n43-overlay.png), [contacts](pictures/triinoct/n43-contacts.png) |
| triangles in an octagon | 45 | 2.1382998 | 2.13831+ | [n45.json](certificates/triinoct/n45.json) | [overlay](pictures/triinoct/n45-overlay.png), [contacts](pictures/triinoct/n45-contacts.png) |
| triangles in an octagon | 46 | 2.1499708 | 2.15000+ | [n46.json](certificates/triinoct/n46.json) | [overlay](pictures/triinoct/n46-overlay.png), [contacts](pictures/triinoct/n46-contacts.png) |
| triangles in an octagon | 47 | 2.1777862 | 2.17780+ | [n47.json](certificates/triinoct/n47.json) | [overlay](pictures/triinoct/n47-overlay.png), [contacts](pictures/triinoct/n47-contacts.png) |
| triangles in an octagon | 50 | 2.2514394 | 2.25146+ | [n50.json](certificates/triinoct/n50.json) | [overlay](pictures/triinoct/n50-overlay.png), [contacts](pictures/triinoct/n50-contacts.png) |
| triangles in a pentagon | 43 | 3.4637593 | 3.46376+ | [n43.json](certificates/triinpen/n43.json) | [overlay](pictures/triinpen/n43-overlay.png), [contacts](pictures/triinpen/n43-contacts.png) |
| triangles in a triangle | 50 | 7.3197298 | 7.31973+ | [n50.json](certificates/triintri/n50.json) | [overlay](pictures/triintri/n50-overlay.png), [contacts](pictures/triintri/n50-contacts.png) |
