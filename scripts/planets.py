"""One planet per language, drawn inside a unit circle (radius 1, y points down)."""

INK = "#0B0E17"
CREAM = "#EDEAE3"


def stroke(d, color, width, opacity=1):
    return (
        f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
        f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>'
    )


def fill(d, color, opacity=1):
    return f'<path d="{d}" fill="{color}" opacity="{opacity}"/>'


def crater(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9AA0AA" opacity=".3"/>'


RING = "rotate(-16) scale(1 .3)"

# base: body color. surface: clipped to the body. back / front: drawn outside it.
# reach: half-width of the whole drawing in radii, so rings get enough room.
# rise: height of the whole drawing in radii, so steam gets enough room.
PLANETS = {
    # Every continent snaps to a square: a world where shapes have to fit.
    "TypeScript": {
        "base": "#6F9BD1",
        "surface": [
            fill("M -.8 -.5 H -.5 V -.65 H -.05 V -.35 H .1 V -.05 H -.2 V .1 H -.35 V .25 H -.65 V -.05 H -.8 Z", "#3F689E"),
            fill("M .3 -.2 H .6 V -.35 H 1 V .25 H .75 V .4 H .45 V .1 H .3 Z", "#3F689E"),
            fill("M -.3 .5 H 0 V .4 H .3 V .7 H .15 V .85 H -.3 Z", "#3F689E"),
            fill("M -.3 -1 H .45 V -.85 H .15 V -.75 H -.15 V -.85 H -.3 Z", CREAM, 0.85),
            fill("M -.5 -.5 H -.35 V -.35 H -.5 Z M .6 0 H .75 V .15 H .6 Z", "#9DC0EA"),
        ],
    },
    # Coffee with a swirl of milk, still steaming.
    "Java": {
        "base": "#A97850",
        "rise": 2.65,
        "surface": [
            stroke("M -1 .25 C -.6 -.35 .1 -.75 .5 -.35 C .85 0 .45 .55 .05 .45 C -.3 .36 -.3 -.05 0 -.08 C .2 -.1 .28 .1 .14 .18", "#E6CDAF", 0.15),
            stroke("M -.75 .7 C -.3 .95 .4 .95 .85 .4", "#7A5133", 0.13),
            stroke("M -.85 -.4 C -.6 -.8 -.1 -.95 .3 -.85", "#7A5133", 0.11),
        ],
        "front": [
            stroke("M -.3 -1.14 C -.42 -1.26 -.18 -1.36 -.3 -1.5", CREAM, 0.05, 0.7),
            stroke("M 0 -1.18 C -.12 -1.32 .12 -1.44 0 -1.6", CREAM, 0.05, 0.7),
            stroke("M .3 -1.14 C .18 -1.26 .42 -1.36 .3 -1.5", CREAM, 0.05, 0.7),
        ],
    },
    # Two nested V canyons.
    "Vue": {
        "base": "#8CCBAA",
        "surface": [
            fill("M -1.1 -.75 H -.62 L 0 .3 L .62 -.75 H 1.1 L 0 1.05 Z", "#4A9B74"),
            fill("M -.62 -.75 H -.25 L 0 -.32 L .25 -.75 H .62 L 0 .3 Z", "#2F4A5C"),
        ],
    },
    # A pair of braces cut into the crust.
    "JavaScript": {
        "base": "#DCC169",
        "surface": [
            stroke("M -.22 -.55 C -.5 -.55 -.42 -.3 -.42 -.18 C -.42 -.06 -.5 0 -.62 0 C -.5 0 -.42 .06 -.42 .18 C -.42 .3 -.5 .55 -.22 .55", "#5C4A17", 0.14),
            stroke("M .22 -.55 C .5 -.55 .42 -.3 .42 -.18 C .42 -.06 .5 0 .62 0 C .5 0 .42 .06 .42 .18 C .42 .3 .5 .55 .22 .55", "#5C4A17", 0.14),
        ],
    },
    # The oval of the PHP logo, turned into a ring.
    "PHP": {
        "base": "#8A8EC6",
        "reach": 1.42,
        "surface": [
            stroke("M -1 -.45 C -.4 -.3 .4 -.5 1 -.7", "#666AA6", 0.16),
            stroke("M -1 .62 C -.4 .78 .4 .62 1 .4", "#666AA6", 0.2),
        ],
        "back": [f'<path transform="{RING}" d="M -1.4 0 A 1.4 1.4 0 0 1 1.4 0" fill="none" stroke="#C9CBEA" stroke-width=".16" opacity=".6"/>'],
        "front": [f'<path transform="{RING}" d="M -1.4 0 A 1.4 1.4 0 0 0 1.4 0" fill="none" stroke="#C9CBEA" stroke-width=".2"/>'],
    },
    # One loose S, like the Sass script.
    "SCSS": {
        "base": "#CF8BAA",
        "surface": [stroke("M .55 -.5 C .3 -.85 -.5 -.65 -.4 -.25 C -.3 .1 .45 .05 .4 .42 C .35 .75 -.35 .8 -.55 .45", "#FBE3EC", 0.2)],
    },
    # An open and a close bracket with the slash between them.
    "HTML": {
        "base": "#D98559",
        "surface": [
            stroke("M -.36 -.36 L -.68 0 L -.36 .36", "#FBE6D9", 0.17),
            stroke("M .36 -.36 L .68 0 L .36 .36", "#FBE6D9", 0.17),
            stroke("M .13 -.48 L -.13 .48", "#FBE6D9", 0.17),
        ],
    },
    # Layers that cascade, each one starting further in.
    "CSS": {
        "base": "#9C80C6",
        "surface": [
            fill("M -1 -.5 H 1 V 1 H -1 Z", "#8467B0"),
            fill("M -.45 -.05 H 1 V 1 H -.45 Z", "#6B4F97"),
            fill("M .1 .4 H 1 V 1 H .1 Z", "#E1D5F2"),
        ],
    },
    # A sharp sign.
    "C#": {
        "base": "#93B56B",
        "surface": [stroke("M -.2 -.58 V .62 M .22 -.66 V .54 M -.6 -.12 L .6 -.32 M -.6 .34 L .6 .14", "#2F4420", 0.16)],
    },
    # Cut facets, pointed like a dart.
    "Dart": {
        "base": "#5FB2BD",
        "surface": [
            fill("M -1 -1 H .35 L 1 -.35 V 0 L -.45 -.45 Z", "#A9DEE4"),
            fill("M -.45 -.45 L 1 0 V 1 H .55 Z", "#2F7C88"),
        ],
    },
    # Two halves curled around each other.
    "Python": {
        "base": "#6590B8",
        "surface": [
            fill("M 0 -1 A .5 .5 0 0 1 0 0 A .5 .5 0 0 0 0 1 A 1 1 0 0 0 0 -1 Z", "#DCC169"),
            '<circle cx="0" cy="-.5" r=".13" fill="#EDEAE3"/><circle cx="0" cy=".5" r=".13" fill="#0B0E17"/>',
        ],
    },
    # The prompt and its cursor.
    "Shell": {
        "base": "#8E98A6",
        "surface": [stroke("M -.5 -.4 L -.1 0 L -.5 .4 M .1 .42 H .55", INK, 0.17)],
    },
    # Two rounded loops hooked into each other, like the Svelte mark.
    "Svelte": {
        "base": "#D2593F",
        "surface": [
            '<g transform="rotate(32)">'
            + stroke("M .3 -.42 V -.5 A .3 .3 0 0 0 -.3 -.5 V -.3 A .3 .3 0 0 0 0 0 A .3 .3 0 0 1 .3 .3 V .5 A .3 .3 0 0 1 -.3 .5 V .42", "#FBE6D9", 0.2)
            + "</g>",
        ],
    },
    # A peak with a launch flame under it.
    "Astro": {
        "base": "#565C93",
        "surface": [
            fill("M 0 -.72 L .5 .42 C .2 .28 -.2 .28 -.5 .42 Z", CREAM),
            fill("M -.2 .48 C -.06 .42 .06 .42 .2 .48 C .2 .7 .06 .74 0 .94 C -.06 .74 -.2 .7 -.2 .48 Z", "#FF7A45"),
        ],
    },
    # There is less of this one: a bite is missing.
    "Less": {
        "base": "#5F7FB8",
        "surface": [
            stroke("M -1 .1 C -.5 .3 0 .25 .5 .6", "#42609A", 0.16),
            stroke("M -.9 -.4 C -.6 -.3 -.3 -.35 -.1 -.45", "#42609A", 0.14),
            f'<circle cx=".68" cy="-.58" r=".62" fill="{INK}"/>',
        ],
    },
    # The M and down arrow of Markdown.
    "MDX": {
        "base": "#C3C8D2",
        "surface": [stroke("M -.62 .32 V -.32 L -.32 .04 L -.02 -.32 V .32 M .42 -.32 V .3 M .2 .1 L .42 .32 L .64 .1", "#333B4D", 0.14)],
    },
    # The folded K.
    "Kotlin": {
        "base": "#7F6BD0",
        "surface": [
            fill("M -1 -1 H .95 L -1 .95 Z", "#E08A5B"),
            fill("M -1 -1 H 0 L -1 .05 Z", "#C561A8"),
            fill("M 0 0 L 1 1 H -1 Z", "#5D49AE"),
        ],
    },
    # A swift in a dive.
    "Swift": {
        "base": "#E58A4E",
        "surface": [
            fill("M -.66 -.36 C -.35 -.08 -.1 .1 .12 .22 C -.12 -.02 -.32 -.28 -.44 -.46 C -.14 -.2 .14 .02 .34 .14 C .4 -.1 .32 -.36 .14 -.58 C .52 -.34 .7 .02 .62 .3 C .76 .48 .76 .62 .7 .7 C .6 .56 .48 .54 .34 .6 C -.04 .74 -.5 .58 -.76 .2 C -.46 .4 -.16 .44 .04 .34 C -.24 .14 -.5 -.12 -.66 -.36 Z", "#FFF3E8"),
        ],
    },
    # Two plus signs.
    "C++": {
        "base": "#5C86BC",
        "surface": [stroke("M -.68 0 H -.12 M -.4 -.28 V .28 M .12 0 H .68 M .4 -.28 V .28", "#E3EEFB", 0.17)],
    },
    # A single C-shaped crater.
    "C": {
        "base": "#8FA6C4",
        "surface": [stroke("M .36 -.36 A .51 .51 0 1 0 .36 .36", "#33476A", 0.22)],
    },
    # Gopher eyes.
    "Go": {
        "base": "#6FC3D8",
        "surface": [
            '<circle cx="-.38" cy="-.2" r=".32" fill="#F7F5EF"/><circle cx=".38" cy="-.2" r=".32" fill="#F7F5EF"/>'
            f'<circle cx="-.28" cy="-.18" r=".13" fill="{INK}"/><circle cx=".48" cy="-.18" r=".13" fill="{INK}"/>'
            f'<ellipse cx=".05" cy=".2" rx=".15" ry=".1" fill="{INK}"/>',
            fill("M -.1 .3 H .2 V .5 H -.1 Z", "#F7F5EF"),
        ],
    },
    # An iron gear.
    "Rust": {
        "base": "#B4674A",
        "surface": [
            '<circle r=".62" fill="none" stroke="#3B1D14" stroke-width=".2" pathLength="24" stroke-dasharray="1 1"/>'
            '<circle r=".48" fill="none" stroke="#3B1D14" stroke-width=".16"/><circle r=".15" fill="#3B1D14"/>',
        ],
    },
    # A cut gem.
    "Ruby": {
        "base": "#8E2F3C",
        "surface": [
            fill("M -.42 -.5 H .42 L .74 -.12 L 0 .68 L -.74 -.12 Z", "#D9606A"),
            fill("M -.42 -.5 H .42 L .26 -.12 H -.26 Z", "#F3B3B5"),
            fill("M -.26 -.12 H .26 L 0 .68 Z", "#E88A90"),
        ],
    },
    # The percent sign that wraps its variables.
    "Batch": {
        "base": "#7E9488",
        "surface": [
            stroke("M .38 -.5 L -.38 .5", "#1E2B25", 0.16),
            '<circle cx="-.36" cy="-.3" r=".17" fill="none" stroke="#1E2B25" stroke-width=".14"/>'
            '<circle cx=".36" cy=".3" r=".17" fill="none" stroke="#1E2B25" stroke-width=".14"/>',
        ],
    },
}

# For a language added to LANGUAGES before it gets a planet here.
MOON = {
    "base": CREAM,
    "surface": [crater(-0.3, -0.28, 0.17), crater(0.28, 0.12, 0.23), crater(-0.12, 0.46, 0.12)],
}


def reach(name):
    return PLANETS.get(name, MOON).get("reach", 1)


def rise(name):
    return PLANETS.get(name, MOON).get("rise", 2)


def draw(name, x, y, r):
    if name == "Other":
        return [
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1:.1f}" fill="none" stroke="#FF7A45" '
            'stroke-width="2" stroke-dasharray="5 6" stroke-linecap="round"/>'
        ]
    planet = PLANETS.get(name, MOON)
    return [
        f'<g transform="translate({x:.1f} {y:.1f}) scale({r:.2f})">',
        *(f"  {part}" for part in planet.get("back", [])),
        '  <g clip-path="url(#body)">',
        f'    <circle r="1" fill="{planet["base"]}"/>',
        *(f"    {part}" for part in planet["surface"]),
        '    <circle r="1" fill="url(#shade)"/>',
        "  </g>",
        *(f"  {part}" for part in planet.get("front", [])),
        "</g>",
    ]
