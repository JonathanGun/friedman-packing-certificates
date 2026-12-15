# Friedman packing certificates

My submissions to [Erich Friedman's Packing Center](https://erich-friedman.github.io/packing/): pack n polygons inside a
polygon container as small as possible. Each packing comes with a certificate that `check.py` verifies.
Dates and notes are in [SUBMISSIONS.md](SUBMISSIONS.md).

73 problems on 22 pages, 73 certificates.

## Checking

```
pip install mpmath
python check.py                                       # every certificate
python check.py packings/squinpen/n39/2026-12-14.json # one
```

`check.py` reads every number in a certificate as an exact decimal and checks, in 160-bit interval arithmetic, that every piece
lies inside the container and that no two pieces overlap (touching is allowed). When it passes, the container's side (or
radius, for a circle) is a proven upper bound for that problem.

## Layout

`packings/<page>/n<n>/` holds one dated set per submission: `<date>.json` (the certificate) and three pictures,
`-friedman` in the style of his page, `-overlay` with this packing (red) over his published picture (grey), and `-contacts`
with a dot wherever two pieces, or a piece and the container, touch, and any loose piece in orange.

A certificate:

```json
{
 "problem": "squares in a pentagon", "N": 4, "M": 5, "n": 39, "page": "squinpen", "submitted": "2026-12-14",
 "friedman_value_before": "5.13564+",
 "container": {"cx": "...", "cy": "...", "side": "...", "first_vertex_angle": "..."},
 "pieces": [{"x": "...", "y": "...", "angle": "..."}]
}
```

- Pieces are regular N-gons of side 1, or circles of radius 1/2 when N = 0. Vertex k of a piece is at angle
  `angle` + π/2 + 2πk/N from its centre `(x, y)`.
- A polygon container is a regular M-gon of side `side`, vertex k at angle `first_vertex_angle` + 2πk/M from its centre
  `(cx, cy)`. A circle container (M = 0) has `radius` instead of `side` and the angle.
- The packings were found and checked in floating point, where touching pieces can overlap by about 1e-9, too little to
  matter and too much to prove. So each certificate spreads the pieces out from the container centre by the smallest factor
  1 + ε (ε from 1e-12) that the checker proves, and grows the container to match. Proven sizes are a hair above the
  floating-point values.
- `friedman_value_before` is his published value when the packing was submitted; a + means he cut it off there.
- His page now (README and site) comes from `status.json`, his live pages on its `_as_of` date. For most packings his page already
  had an equal or smaller value when I sent them: I had compared against an older copy of his values.

## Packings

Click a picture for the contact map.

### Circles in a hexagon

[Friedman's page](https://erich-friedman.github.io/packing/cirinhex/) · side of the container, pieces of radius 1/2

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 22 | <a href="packings/cirinhex/n22/2026-12-14-contacts.png"><img src="packings/cirinhex/n22/2026-12-14-friedman.png" width="130"></a> | 2.9758749 | 2.975875+ | 2.97587+ (tie, earlier packing) | 2026-12-14 | [json](packings/cirinhex/n22/2026-12-14.json) · [overlay](packings/cirinhex/n22/2026-12-14-overlay.png) · [contacts](packings/cirinhex/n22/2026-12-14-contacts.png) |

### Hexagons in a circle

[Friedman's page](https://erich-friedman.github.io/packing/hexincir/) · radius of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 29 | <a href="packings/hexincir/n29/2026-12-14-contacts.png"><img src="packings/hexincir/n29/2026-12-14-friedman.png" width="130"></a> | 5.5135696 | 5.51357+ | 5.51356+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexincir/n29/2026-12-14.json) · [overlay](packings/hexincir/n29/2026-12-14-overlay.png) · [contacts](packings/hexincir/n29/2026-12-14-contacts.png) |
| 43 | <a href="packings/hexincir/n43/2026-12-14-contacts.png"><img src="packings/hexincir/n43/2026-12-14-friedman.png" width="130"></a> | 6.6175297 | 6.61753+ | 6.61752+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexincir/n43/2026-12-14.json) · [overlay](packings/hexincir/n43/2026-12-14-overlay.png) · [contacts](packings/hexincir/n43/2026-12-14-contacts.png) |
| 47 | <a href="packings/hexincir/n47/2026-12-14-contacts.png"><img src="packings/hexincir/n47/2026-12-14-friedman.png" width="130"></a> | 6.9103079 | 6.91069+ | 6.91030+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexincir/n47/2026-12-14.json) · [overlay](packings/hexincir/n47/2026-12-14-overlay.png) · [contacts](packings/hexincir/n47/2026-12-14-contacts.png) |
| 49 | <a href="packings/hexincir/n49/2026-12-14-contacts.png"><img src="packings/hexincir/n49/2026-12-14-friedman.png" width="130"></a> | 7.0420592 | 7.04206+ | 7.04205+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexincir/n49/2026-12-14.json) · [overlay](packings/hexincir/n49/2026-12-14-overlay.png) · [contacts](packings/hexincir/n49/2026-12-14-contacts.png) |

### Hexagons in a hexagon

[Friedman's page](https://erich-friedman.github.io/packing/hexinhex/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 29 | <a href="packings/hexinhex/n29/2026-12-14-contacts.png"><img src="packings/hexinhex/n29/2026-12-14-friedman.png" width="130"></a> | 5.9989395 | 5.99894+ | 5.99893+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexinhex/n29/2026-12-14.json) · [overlay](packings/hexinhex/n29/2026-12-14-overlay.png) · [contacts](packings/hexinhex/n29/2026-12-14-contacts.png) |
| 50 | <a href="packings/hexinhex/n50/2026-12-14-contacts.png"><img src="packings/hexinhex/n50/2026-12-14-friedman.png" width="130"></a> | 7.7182990 | 7.71830+ | 7.71829+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexinhex/n50/2026-12-14.json) · [overlay](packings/hexinhex/n50/2026-12-14-overlay.png) · [contacts](packings/hexinhex/n50/2026-12-14-contacts.png) |

### Hexagons in a square

[Friedman's page](https://erich-friedman.github.io/packing/hexinsqu/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 36 | <a href="packings/hexinsqu/n36/2026-12-14-contacts.png"><img src="packings/hexinsqu/n36/2026-12-14-friedman.png" width="130"></a> | 10.7624003 | 10.76836+ | 10.76239+ (smaller than mine) | 2026-12-14 | [json](packings/hexinsqu/n36/2026-12-14.json) · [overlay](packings/hexinsqu/n36/2026-12-14-overlay.png) · [contacts](packings/hexinsqu/n36/2026-12-14-contacts.png) |
| 46 | <a href="packings/hexinsqu/n46/2026-12-14-contacts.png"><img src="packings/hexinsqu/n46/2026-12-14-friedman.png" width="130"></a> | 12.0369971 | 12.03926+ | 12.03698+ (smaller than mine) | 2026-12-14 | [json](packings/hexinsqu/n46/2026-12-14.json) · [overlay](packings/hexinsqu/n46/2026-12-14-overlay.png) · [contacts](packings/hexinsqu/n46/2026-12-14-contacts.png) |
| 49 | <a href="packings/hexinsqu/n49/2026-12-14-contacts.png"><img src="packings/hexinsqu/n49/2026-12-14-friedman.png" width="130"></a> | 12.3467875 | 12.34679+ | 12.34678+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexinsqu/n49/2026-12-14.json) · [overlay](packings/hexinsqu/n49/2026-12-14-overlay.png) · [contacts](packings/hexinsqu/n49/2026-12-14-contacts.png) |

### Hexagons in a triangle

[Friedman's page](https://erich-friedman.github.io/packing/hexintri/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 47 | <a href="packings/hexintri/n47/2026-12-14-contacts.png"><img src="packings/hexintri/n47/2026-12-14-friedman.png" width="130"></a> | 18.4170195 | 18.41702+ | 18.41701+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexintri/n47/2026-12-14.json) · [overlay](packings/hexintri/n47/2026-12-14-overlay.png) · [contacts](packings/hexintri/n47/2026-12-14-contacts.png) |

### Hexagons in an octagon

[Friedman's page](https://erich-friedman.github.io/packing/hexinoct/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 37 | <a href="packings/hexinoct/n37/2026-12-14-contacts.png"><img src="packings/hexinoct/n37/2026-12-14-friedman.png" width="130"></a> | 4.9671399 | 4.96714+ | 4.96713+ (tie, earlier packing) | 2026-12-14 | [json](packings/hexinoct/n37/2026-12-14.json) · [overlay](packings/hexinoct/n37/2026-12-14-overlay.png) · [contacts](packings/hexinoct/n37/2026-12-14-contacts.png) |
| 39 | <a href="packings/hexinoct/n39/2026-12-14-contacts.png"><img src="packings/hexinoct/n39/2026-12-14-friedman.png" width="130"></a> | 5.0673099 | 5.06731+ | 5.06730+ (credited to me) | 2026-12-14 | [json](packings/hexinoct/n39/2026-12-14.json) · [overlay](packings/hexinoct/n39/2026-12-14-overlay.png) · [contacts](packings/hexinoct/n39/2026-12-14-contacts.png) |

### Octagons in a circle

[Friedman's page](https://erich-friedman.github.io/packing/octincir/) · radius of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 43 | <a href="packings/octincir/n43/2026-12-14-contacts.png"><img src="packings/octincir/n43/2026-12-14-friedman.png" width="130"></a> | 9.1867480 | 9.18675+ | 9.18674+ (tie, earlier packing) | 2026-12-14 | [json](packings/octincir/n43/2026-12-14.json) · [overlay](packings/octincir/n43/2026-12-14-overlay.png) · [contacts](packings/octincir/n43/2026-12-14-contacts.png) |
| 45 | <a href="packings/octincir/n45/2026-12-14-contacts.png"><img src="packings/octincir/n45/2026-12-14-friedman.png" width="130"></a> | 9.3508199 | 9.35082+ | 9.35034+ (smaller than mine) | 2026-12-14 | [json](packings/octincir/n45/2026-12-14.json) · [overlay](packings/octincir/n45/2026-12-14-overlay.png) · [contacts](packings/octincir/n45/2026-12-14-contacts.png) |
| 46 | <a href="packings/octincir/n46/2026-12-14-contacts.png"><img src="packings/octincir/n46/2026-12-14-friedman.png" width="130"></a> | 9.4683538 | 9.46857+ | 9.46835+ (credited to me) | 2026-12-14 | [json](packings/octincir/n46/2026-12-14.json) · [overlay](packings/octincir/n46/2026-12-14-overlay.png) · [contacts](packings/octincir/n46/2026-12-14-contacts.png) |
| 47 | <a href="packings/octincir/n47/2026-12-14-contacts.png"><img src="packings/octincir/n47/2026-12-14-friedman.png" width="130"></a> | 9.5600993 | 9.56022+ | 9.56009+ (tie, earlier packing) | 2026-12-14 | [json](packings/octincir/n47/2026-12-14.json) · [overlay](packings/octincir/n47/2026-12-14-overlay.png) · [contacts](packings/octincir/n47/2026-12-14-contacts.png) |
| 50 | <a href="packings/octincir/n50/2026-12-14-contacts.png"><img src="packings/octincir/n50/2026-12-14-friedman.png" width="130"></a> | 9.7968106 | 9.79711+ | 9.79681+ (credited to me) | 2026-12-14 | [json](packings/octincir/n50/2026-12-14.json) · [overlay](packings/octincir/n50/2026-12-14-overlay.png) · [contacts](packings/octincir/n50/2026-12-14-contacts.png) |

### Octagons in a hexagon

[Friedman's page](https://erich-friedman.github.io/packing/octinhex/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 28 | <a href="packings/octinhex/n28/2026-12-14-contacts.png"><img src="packings/octinhex/n28/2026-12-14-friedman.png" width="130"></a> | 8.1411781 | 8.14118+ | 8.14117+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n28/2026-12-14.json) · [overlay](packings/octinhex/n28/2026-12-14-overlay.png) · [contacts](packings/octinhex/n28/2026-12-14-contacts.png) |
| 31 | <a href="packings/octinhex/n31/2026-12-14-contacts.png"><img src="packings/octinhex/n31/2026-12-14-friedman.png" width="130"></a> | 8.5544791 | 8.55448+ | 8.55447+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n31/2026-12-14.json) · [overlay](packings/octinhex/n31/2026-12-14-overlay.png) · [contacts](packings/octinhex/n31/2026-12-14-contacts.png) |
| 32 | <a href="packings/octinhex/n32/2026-12-14-contacts.png"><img src="packings/octinhex/n32/2026-12-14-friedman.png" width="130"></a> | 8.6366884 | 8.63669+ | 8.63668+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n32/2026-12-14.json) · [overlay](packings/octinhex/n32/2026-12-14-overlay.png) · [contacts](packings/octinhex/n32/2026-12-14-contacts.png) |
| 34 | <a href="packings/octinhex/n34/2026-12-14-contacts.png"><img src="packings/octinhex/n34/2026-12-14-friedman.png" width="130"></a> | 8.7933796 | 8.79338+ | 8.79337+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n34/2026-12-14.json) · [overlay](packings/octinhex/n34/2026-12-14-overlay.png) · [contacts](packings/octinhex/n34/2026-12-14-contacts.png) |
| 39 | <a href="packings/octinhex/n39/2026-12-14-contacts.png"><img src="packings/octinhex/n39/2026-12-14-friedman.png" width="130"></a> | 9.5016886 | 9.50169+ | 9.50159+ (smaller than mine) | 2026-12-14 | [json](packings/octinhex/n39/2026-12-14.json) · [overlay](packings/octinhex/n39/2026-12-14-overlay.png) · [contacts](packings/octinhex/n39/2026-12-14-contacts.png) |
| 44 | <a href="packings/octinhex/n44/2026-12-14-contacts.png"><img src="packings/octinhex/n44/2026-12-14-friedman.png" width="130"></a> | 9.9969215 | 9.99712+ | 9.99692+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n44/2026-12-14.json) · [overlay](packings/octinhex/n44/2026-12-14-overlay.png) · [contacts](packings/octinhex/n44/2026-12-14-contacts.png) |
| 45 | <a href="packings/octinhex/n45/2026-12-14-contacts.png"><img src="packings/octinhex/n45/2026-12-14-friedman.png" width="130"></a> | 10.1873037 | 10.18798+ | 10.18730+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n45/2026-12-14.json) · [overlay](packings/octinhex/n45/2026-12-14-overlay.png) · [contacts](packings/octinhex/n45/2026-12-14-contacts.png) |
| 47 | <a href="packings/octinhex/n47/2026-12-14-contacts.png"><img src="packings/octinhex/n47/2026-12-14-friedman.png" width="130"></a> | 10.3272331 | 10.32874+ | 10.32723+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinhex/n47/2026-12-14.json) · [overlay](packings/octinhex/n47/2026-12-14-overlay.png) · [contacts](packings/octinhex/n47/2026-12-14-contacts.png) |
| 50 | <a href="packings/octinhex/n50/2026-12-14-contacts.png"><img src="packings/octinhex/n50/2026-12-14-friedman.png" width="130"></a> | 10.6665689 | 10.66657+ | 10.66656+ (credited to me) | 2026-12-14 | [json](packings/octinhex/n50/2026-12-14.json) · [overlay](packings/octinhex/n50/2026-12-14-overlay.png) · [contacts](packings/octinhex/n50/2026-12-14-contacts.png) |

### Octagons in a pentagon

[Friedman's page](https://erich-friedman.github.io/packing/octinpen/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 28 | <a href="packings/octinpen/n28/2026-12-14-contacts.png"><img src="packings/octinpen/n28/2026-12-14-friedman.png" width="130"></a> | 9.9708593 | 9.97086+ | 9.97085+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinpen/n28/2026-12-14.json) · [overlay](packings/octinpen/n28/2026-12-14-overlay.png) · [contacts](packings/octinpen/n28/2026-12-14-contacts.png) |
| 36 | <a href="packings/octinpen/n36/2026-12-14-contacts.png"><img src="packings/octinpen/n36/2026-12-14-friedman.png" width="130"></a> | 11.2869300 | 11.28693+ | 11.28692+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinpen/n36/2026-12-14.json) · [overlay](packings/octinpen/n36/2026-12-14-overlay.png) · [contacts](packings/octinpen/n36/2026-12-14-contacts.png) |
| 37 | <a href="packings/octinpen/n37/2026-12-14-contacts.png"><img src="packings/octinpen/n37/2026-12-14-friedman.png" width="130"></a> | 11.4268393 | 11.42684+ | 11.42683+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinpen/n37/2026-12-14.json) · [overlay](packings/octinpen/n37/2026-12-14-overlay.png) · [contacts](packings/octinpen/n37/2026-12-14-contacts.png) |
| 45 | <a href="packings/octinpen/n45/2026-12-14-contacts.png"><img src="packings/octinpen/n45/2026-12-14-friedman.png" width="130"></a> | 12.5069783 | 12.50698+ | 12.50697+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinpen/n45/2026-12-14.json) · [overlay](packings/octinpen/n45/2026-12-14-overlay.png) · [contacts](packings/octinpen/n45/2026-12-14-contacts.png) |
| 46 | <a href="packings/octinpen/n46/2026-12-14-contacts.png"><img src="packings/octinpen/n46/2026-12-14-friedman.png" width="130"></a> | 12.6503797 | 12.65068+ | 12.65037+ (credited to me) | 2026-12-14 | [json](packings/octinpen/n46/2026-12-14.json) · [overlay](packings/octinpen/n46/2026-12-14-overlay.png) · [contacts](packings/octinpen/n46/2026-12-14-contacts.png) |
| 47 | <a href="packings/octinpen/n47/2026-12-14-contacts.png"><img src="packings/octinpen/n47/2026-12-14-friedman.png" width="130"></a> | 12.7614254 | 12.76143+ | 12.76142+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinpen/n47/2026-12-14.json) · [overlay](packings/octinpen/n47/2026-12-14-overlay.png) · [contacts](packings/octinpen/n47/2026-12-14-contacts.png) |

### Octagons in a square

[Friedman's page](https://erich-friedman.github.io/packing/octinsqu/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 31 | <a href="packings/octinsqu/n31/2026-12-14-contacts.png"><img src="packings/octinsqu/n31/2026-12-14-friedman.png" width="130"></a> | 13.7332289 | 13.73323+ | 13.73322+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinsqu/n31/2026-12-14.json) · [overlay](packings/octinsqu/n31/2026-12-14-overlay.png) · [contacts](packings/octinsqu/n31/2026-12-14-contacts.png) |
| 38 | <a href="packings/octinsqu/n38/2026-12-14-contacts.png"><img src="packings/octinsqu/n38/2026-12-14-friedman.png" width="130"></a> | 15.1071188 | 15.10712+ | 15.10711+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinsqu/n38/2026-12-14.json) · [overlay](packings/octinsqu/n38/2026-12-14-overlay.png) · [contacts](packings/octinsqu/n38/2026-12-14-contacts.png) |
| 39 | <a href="packings/octinsqu/n39/2026-12-14-contacts.png"><img src="packings/octinsqu/n39/2026-12-14-friedman.png" width="130"></a> | 15.2011783 | 15.20118+ | 15.20117+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinsqu/n39/2026-12-14.json) · [overlay](packings/octinsqu/n39/2026-12-14-overlay.png) · [contacts](packings/octinsqu/n39/2026-12-14-contacts.png) |
| 45 | <a href="packings/octinsqu/n45/2026-12-14-contacts.png"><img src="packings/octinsqu/n45/2026-12-14-friedman.png" width="130"></a> | 16.3833477 | 16.38335+ | 16.38334+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinsqu/n45/2026-12-14.json) · [overlay](packings/octinsqu/n45/2026-12-14-overlay.png) · [contacts](packings/octinsqu/n45/2026-12-14-contacts.png) |
| 46 | <a href="packings/octinsqu/n46/2026-12-14-contacts.png"><img src="packings/octinsqu/n46/2026-12-14-friedman.png" width="130"></a> | 16.4742484 | 16.47425+ | 16.47424+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinsqu/n46/2026-12-14.json) · [overlay](packings/octinsqu/n46/2026-12-14-overlay.png) · [contacts](packings/octinsqu/n46/2026-12-14-contacts.png) |

### Octagons in a triangle

[Friedman's page](https://erich-friedman.github.io/packing/octintri/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 18 | <a href="packings/octintri/n18/2026-12-14-contacts.png"><img src="packings/octintri/n18/2026-12-14-friedman.png" width="130"></a> | 16.4091099 | 16.40911+ | 16.40910+ (tie, earlier packing) | 2026-12-14 | [json](packings/octintri/n18/2026-12-14.json) · [overlay](packings/octintri/n18/2026-12-14-overlay.png) · [contacts](packings/octintri/n18/2026-12-14-contacts.png) |
| 29 | <a href="packings/octintri/n29/2026-12-14-contacts.png"><img src="packings/octintri/n29/2026-12-14-friedman.png" width="130"></a> | 20.4257678 | 20.42577+ | 20.42576+ (credited to me) | 2026-12-14 | [json](packings/octintri/n29/2026-12-14.json) · [overlay](packings/octintri/n29/2026-12-14-overlay.png) · [contacts](packings/octintri/n29/2026-12-14-contacts.png) |
| 36 | <a href="packings/octintri/n36/2026-12-14-contacts.png"><img src="packings/octintri/n36/2026-12-14-friedman.png" width="130"></a> | 21.7746280 | 21.77463+ | 21.77462+ (credited to me) | 2026-12-14 | [json](packings/octintri/n36/2026-12-14.json) · [overlay](packings/octintri/n36/2026-12-14-overlay.png) · [contacts](packings/octintri/n36/2026-12-14-contacts.png) |
| 38 | <a href="packings/octintri/n38/2026-12-14-contacts.png"><img src="packings/octintri/n38/2026-12-14-friedman.png" width="130"></a> | 23.1742992 | 23.17430+ | 23.17428+ (smaller than mine) | 2026-12-14 | [json](packings/octintri/n38/2026-12-14.json) · [overlay](packings/octintri/n38/2026-12-14-overlay.png) · [contacts](packings/octintri/n38/2026-12-14-contacts.png) |
| 40 | <a href="packings/octintri/n40/2026-12-14-contacts.png"><img src="packings/octintri/n40/2026-12-14-friedman.png" width="130"></a> | 23.5597010 | 23.55971+ | 23.55970+ (credited to me) | 2026-12-14 | [json](packings/octintri/n40/2026-12-14.json) · [overlay](packings/octintri/n40/2026-12-14-overlay.png) · [contacts](packings/octintri/n40/2026-12-14-contacts.png) |
| 46 | <a href="packings/octintri/n46/2026-12-14-contacts.png"><img src="packings/octintri/n46/2026-12-14-friedman.png" width="130"></a> | 25.2817175 | 25.28172+ | 25.28171+ (tie, earlier packing) | 2026-12-14 | [json](packings/octintri/n46/2026-12-14.json) · [overlay](packings/octintri/n46/2026-12-14-overlay.png) · [contacts](packings/octintri/n46/2026-12-14-contacts.png) |
| 50 | <a href="packings/octintri/n50/2026-12-14-contacts.png"><img src="packings/octintri/n50/2026-12-14-friedman.png" width="130"></a> | 26.1421031 | 26.14215+ | 26.14210+ (credited to me) | 2026-12-14 | [json](packings/octintri/n50/2026-12-14.json) · [overlay](packings/octintri/n50/2026-12-14-overlay.png) · [contacts](packings/octintri/n50/2026-12-14-contacts.png) |

### Octagons in an octagon

[Friedman's page](https://erich-friedman.github.io/packing/octinoct/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 34 | <a href="packings/octinoct/n34/2026-12-14-contacts.png"><img src="packings/octinoct/n34/2026-12-14-friedman.png" width="130"></a> | 6.5675189 | 6.56752+ | 6.56751+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinoct/n34/2026-12-14.json) · [overlay](packings/octinoct/n34/2026-12-14-overlay.png) · [contacts](packings/octinoct/n34/2026-12-14-contacts.png) |
| 48 | <a href="packings/octinoct/n48/2026-12-14-contacts.png"><img src="packings/octinoct/n48/2026-12-14-friedman.png" width="130"></a> | 7.7246182 | 7.72465+ | 7.72461+ (tie, earlier packing) | 2026-12-14 | [json](packings/octinoct/n48/2026-12-14.json) · [overlay](packings/octinoct/n48/2026-12-14-overlay.png) · [contacts](packings/octinoct/n48/2026-12-14-contacts.png) |

### Pentagons in a circle

[Friedman's page](https://erich-friedman.github.io/packing/penincir/) · radius of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 47 | <a href="packings/penincir/n47/2026-12-14-contacts.png"><img src="packings/penincir/n47/2026-12-14-friedman.png" width="130"></a> | 5.6778577 | 5.67786+ | 5.67785+ (credited to me) | 2026-12-14 | [json](packings/penincir/n47/2026-12-14.json) · [overlay](packings/penincir/n47/2026-12-14-overlay.png) · [contacts](packings/penincir/n47/2026-12-14-contacts.png) |

### Pentagons in a square

[Friedman's page](https://erich-friedman.github.io/packing/peninsqu/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 40 | <a href="packings/peninsqu/n40/2026-12-14-contacts.png"><img src="packings/peninsqu/n40/2026-12-14-friedman.png" width="130"></a> | 9.2737490 | 9.27375+ | 9.27374+ (tie, earlier packing) | 2026-12-14 | [json](packings/peninsqu/n40/2026-12-14.json) · [overlay](packings/peninsqu/n40/2026-12-14-overlay.png) · [contacts](packings/peninsqu/n40/2026-12-14-contacts.png) |
| 42 | <a href="packings/peninsqu/n42/2026-12-14-contacts.png"><img src="packings/peninsqu/n42/2026-12-14-friedman.png" width="130"></a> | 9.5031890 | 9.50319+ | 9.50318+ (tie, earlier packing) | 2026-12-14 | [json](packings/peninsqu/n42/2026-12-14.json) · [overlay](packings/peninsqu/n42/2026-12-14-overlay.png) · [contacts](packings/peninsqu/n42/2026-12-14-contacts.png) |
| 44 | <a href="packings/peninsqu/n44/2026-12-14-contacts.png"><img src="packings/peninsqu/n44/2026-12-14-friedman.png" width="130"></a> | 9.7606574 | 9.76066+ | 9.76065+ (tie, earlier packing) | 2026-12-14 | [json](packings/peninsqu/n44/2026-12-14.json) · [overlay](packings/peninsqu/n44/2026-12-14-overlay.png) · [contacts](packings/peninsqu/n44/2026-12-14-contacts.png) |
| 45 | <a href="packings/peninsqu/n45/2026-12-14-contacts.png"><img src="packings/peninsqu/n45/2026-12-14-friedman.png" width="130"></a> | 9.8510165 | 9.85102+ | 9.85101+ (tie, earlier packing) | 2026-12-14 | [json](packings/peninsqu/n45/2026-12-14.json) · [overlay](packings/peninsqu/n45/2026-12-14-overlay.png) · [contacts](packings/peninsqu/n45/2026-12-14-contacts.png) |

### Pentagons in a triangle

[Friedman's page](https://erich-friedman.github.io/packing/penintri/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 26 | <a href="packings/penintri/n26/2026-12-14-contacts.png"><img src="packings/penintri/n26/2026-12-14-friedman.png" width="130"></a> | 11.4549598 | 11.45496+ | 11.45495+ (tie, earlier packing) | 2026-12-14 | [json](packings/penintri/n26/2026-12-14.json) · [overlay](packings/penintri/n26/2026-12-14-overlay.png) · [contacts](packings/penintri/n26/2026-12-14-contacts.png) |
| 41 | <a href="packings/penintri/n41/2026-12-14-contacts.png"><img src="packings/penintri/n41/2026-12-14-friedman.png" width="130"></a> | 14.2379766 | 14.23798+ | 14.23797+ (tie, earlier packing) | 2026-12-14 | [json](packings/penintri/n41/2026-12-14.json) · [overlay](packings/penintri/n41/2026-12-14-overlay.png) · [contacts](packings/penintri/n41/2026-12-14-contacts.png) |
| 42 | <a href="packings/penintri/n42/2026-12-14-contacts.png"><img src="packings/penintri/n42/2026-12-14-friedman.png" width="130"></a> | 14.3731559 | 14.37320+ | 14.37304+ (smaller than mine) | 2026-12-14 | [json](packings/penintri/n42/2026-12-14.json) · [overlay](packings/penintri/n42/2026-12-14-overlay.png) · [contacts](packings/penintri/n42/2026-12-14-contacts.png) |
| 43 | <a href="packings/penintri/n43/2026-12-14-contacts.png"><img src="packings/penintri/n43/2026-12-14-friedman.png" width="130"></a> | 14.4789795 | 14.47898+ | 14.47897+ (tie, earlier packing) | 2026-12-14 | [json](packings/penintri/n43/2026-12-14.json) · [overlay](packings/penintri/n43/2026-12-14-overlay.png) · [contacts](packings/penintri/n43/2026-12-14-contacts.png) |
| 50 | <a href="packings/penintri/n50/2026-12-14-contacts.png"><img src="packings/penintri/n50/2026-12-14-friedman.png" width="130"></a> | 15.6603187 | 15.66032+ | 15.66031+ (tie, earlier packing) | 2026-12-14 | [json](packings/penintri/n50/2026-12-14.json) · [overlay](packings/penintri/n50/2026-12-14-overlay.png) · [contacts](packings/penintri/n50/2026-12-14-contacts.png) |

### Squares in a hexagon

[Friedman's page](https://erich-friedman.github.io/packing/squinhex/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 41 | <a href="packings/squinhex/n41/2026-12-14-contacts.png"><img src="packings/squinhex/n41/2026-12-14-friedman.png" width="130"></a> | 4.3540904 | 4.35410+ | 4.35409+ (tie, earlier packing) | 2026-12-14 | [json](packings/squinhex/n41/2026-12-14.json) · [overlay](packings/squinhex/n41/2026-12-14-overlay.png) · [contacts](packings/squinhex/n41/2026-12-14-contacts.png) |
| 45 | <a href="packings/squinhex/n45/2026-12-14-contacts.png"><img src="packings/squinhex/n45/2026-12-14-friedman.png" width="130"></a> | 4.5294962 | 4.52969+ | 4.52942+ (smaller than mine) | 2026-12-14 | [json](packings/squinhex/n45/2026-12-14.json) · [overlay](packings/squinhex/n45/2026-12-14-overlay.png) · [contacts](packings/squinhex/n45/2026-12-14-contacts.png) |
| 50 | <a href="packings/squinhex/n50/2026-12-14-contacts.png"><img src="packings/squinhex/n50/2026-12-14-friedman.png" width="130"></a> | 4.7058503 | 4.70693+ | 4.70585+ (tie, earlier packing) | 2026-12-14 | [json](packings/squinhex/n50/2026-12-14.json) · [overlay](packings/squinhex/n50/2026-12-14-overlay.png) · [contacts](packings/squinhex/n50/2026-12-14-contacts.png) |

### Squares in a pentagon

[Friedman's page](https://erich-friedman.github.io/packing/squinpen/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 39 | <a href="packings/squinpen/n39/2026-12-14-contacts.png"><img src="packings/squinpen/n39/2026-12-14-friedman.png" width="130"></a> | 5.1356177 | 5.13564+ | 5.13561+ (credited to me) | 2026-12-14 | [json](packings/squinpen/n39/2026-12-14.json) · [overlay](packings/squinpen/n39/2026-12-14-overlay.png) · [contacts](packings/squinpen/n39/2026-12-14-contacts.png) |
| 44 | <a href="packings/squinpen/n44/2026-12-14-contacts.png"><img src="packings/squinpen/n44/2026-12-14-friedman.png" width="130"></a> | 5.4373194 | 5.43732+ | 5.43731+ (credited to me) | 2026-12-14 | [json](packings/squinpen/n44/2026-12-14.json) · [overlay](packings/squinpen/n44/2026-12-14-overlay.png) · [contacts](packings/squinpen/n44/2026-12-14-contacts.png) |
| 46 | <a href="packings/squinpen/n46/2026-12-14-contacts.png"><img src="packings/squinpen/n46/2026-12-14-friedman.png" width="130"></a> | 5.5572193 | 5.55722+ | 5.55721+ (credited to me) | 2026-12-14 | [json](packings/squinpen/n46/2026-12-14.json) · [overlay](packings/squinpen/n46/2026-12-14-overlay.png) · [contacts](packings/squinpen/n46/2026-12-14-contacts.png) |

### Squares in a triangle

[Friedman's page](https://erich-friedman.github.io/packing/squintri/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 44 | <a href="packings/squintri/n44/2026-12-14-contacts.png"><img src="packings/squintri/n44/2026-12-14-friedman.png" width="130"></a> | 10.8870580 | 10.88706+ | 10.88705+ (credited to me) | 2026-12-14 | [json](packings/squintri/n44/2026-12-14.json) · [overlay](packings/squintri/n44/2026-12-14-overlay.png) · [contacts](packings/squintri/n44/2026-12-14-contacts.png) |

### Squares in an octagon

[Friedman's page](https://erich-friedman.github.io/packing/squinoct/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 36 | <a href="packings/squinoct/n36/2026-12-14-contacts.png"><img src="packings/squinoct/n36/2026-12-14-friedman.png" width="130"></a> | 2.9280287 | 2.92863+ | 2.92802+ (credited to me) | 2026-12-14 | [json](packings/squinoct/n36/2026-12-14.json) · [overlay](packings/squinoct/n36/2026-12-14-overlay.png) · [contacts](packings/squinoct/n36/2026-12-14-contacts.png) |
| 38 | <a href="packings/squinoct/n38/2026-12-14-contacts.png"><img src="packings/squinoct/n38/2026-12-14-friedman.png" width="130"></a> | 3.0203294 | 3.02033+ | 3.02032+ (credited to me) | 2026-12-14 | [json](packings/squinoct/n38/2026-12-14.json) · [overlay](packings/squinoct/n38/2026-12-14-overlay.png) · [contacts](packings/squinoct/n38/2026-12-14-contacts.png) |

### Triangles in a pentagon

[Friedman's page](https://erich-friedman.github.io/packing/triinpen/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 43 | <a href="packings/triinpen/n43/2026-12-14-contacts.png"><img src="packings/triinpen/n43/2026-12-14-friedman.png" width="130"></a> | 3.4637593 | 3.46376+ | 3.46375+ (credited to me) | 2026-12-14 | [json](packings/triinpen/n43/2026-12-14.json) · [overlay](packings/triinpen/n43/2026-12-14-overlay.png) · [contacts](packings/triinpen/n43/2026-12-14-contacts.png) |

### Triangles in a triangle

[Friedman's page](https://erich-friedman.github.io/packing/triintri/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 50 | <a href="packings/triintri/n50/2026-12-14-contacts.png"><img src="packings/triintri/n50/2026-12-14-friedman.png" width="130"></a> | 7.3197298 | 7.31973+ | 7.31972+ (tie, earlier packing) | 2026-12-14 | [json](packings/triintri/n50/2026-12-14.json) · [overlay](packings/triintri/n50/2026-12-14-overlay.png) · [contacts](packings/triintri/n50/2026-12-14-contacts.png) |

### Triangles in an octagon

[Friedman's page](https://erich-friedman.github.io/packing/triinoct/) · side of the container, pieces of side 1

| n | Picture | Proven size | Friedman's value then | His page now | Submitted | Certificate |
|---|---|---|---|---|---|---|
| 43 | <a href="packings/triinoct/n43/2026-12-14-contacts.png"><img src="packings/triinoct/n43/2026-12-14-friedman.png" width="130"></a> | 2.0950645 | 2.09508+ | 2.09506+ (tie, earlier packing) | 2026-12-14 | [json](packings/triinoct/n43/2026-12-14.json) · [overlay](packings/triinoct/n43/2026-12-14-overlay.png) · [contacts](packings/triinoct/n43/2026-12-14-contacts.png) |
| 45 | <a href="packings/triinoct/n45/2026-12-14-contacts.png"><img src="packings/triinoct/n45/2026-12-14-friedman.png" width="130"></a> | 2.1382998 | 2.13831+ | 2.13826+ (smaller than mine) | 2026-12-14 | [json](packings/triinoct/n45/2026-12-14.json) · [overlay](packings/triinoct/n45/2026-12-14-overlay.png) · [contacts](packings/triinoct/n45/2026-12-14-contacts.png) |
| 46 | <a href="packings/triinoct/n46/2026-12-14-contacts.png"><img src="packings/triinoct/n46/2026-12-14-friedman.png" width="130"></a> | 2.1499708 | 2.15000+ | 2.14996+ (smaller than mine) | 2026-12-14 | [json](packings/triinoct/n46/2026-12-14.json) · [overlay](packings/triinoct/n46/2026-12-14-overlay.png) · [contacts](packings/triinoct/n46/2026-12-14-contacts.png) |
| 47 | <a href="packings/triinoct/n47/2026-12-14-contacts.png"><img src="packings/triinoct/n47/2026-12-14-friedman.png" width="130"></a> | 2.1777862 | 2.17780+ | 2.17778+ (tie, earlier packing) | 2026-12-14 | [json](packings/triinoct/n47/2026-12-14.json) · [overlay](packings/triinoct/n47/2026-12-14-overlay.png) · [contacts](packings/triinoct/n47/2026-12-14-contacts.png) |
| 50 | <a href="packings/triinoct/n50/2026-12-14-contacts.png"><img src="packings/triinoct/n50/2026-12-14-friedman.png" width="130"></a> | 2.2514394 | 2.25146+ | 2.25143+ (tie, earlier packing) | 2026-12-14 | [json](packings/triinoct/n50/2026-12-14.json) · [overlay](packings/triinoct/n50/2026-12-14-overlay.png) · [contacts](packings/triinoct/n50/2026-12-14-contacts.png) |
