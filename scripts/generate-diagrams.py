"""Generate docs/diagrams/architecture.drawio (9 pages) for the S2 theme repo.
Export: draw.io -x -f png -p <page, from 1> -o docs/diagrams/<n>.png docs/diagrams/architecture.drawio
"""
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]

# One color meaning across all pages
SHOP = "#008060"    # Shopify platform
GH = "#24292F"      # GitHub / CI
GOOG = "#1A73E8"    # Google
CUSTOM = "#D9480F"  # code written in this repo
GREY = "#6B7280"


class Page:
    def __init__(self, name, w=1400, h=900):
        self.name, self.w, self.h = name, w, h
        self.cells = []
        self.n = 1

    def id(self):
        self.n += 1
        return f"p{self.name.split()[0]}_{self.n}"

    def add(self, style, value="", x=0, y=0, w=120, h=60, parent="1", edge=False, src=None, tgt=None, points=None):
        cid = self.id()
        attrs = f'id="{cid}" value="{escape(value, {chr(34): "&quot;"})}" style="{style}" parent="{parent}"'
        if edge:
            attrs += ' edge="1"'
            if src:
                attrs += f' source="{src}"'
            if tgt:
                attrs += f' target="{tgt}"'
            pts = ""
            if points:
                pts = "<Array as=\"points\">" + "".join(f'<mxPoint x="{px}" y="{py}"/>' for px, py in points) + "</Array>"
            geo = f'<mxGeometry relative="1" as="geometry">{pts}</mxGeometry>'
        else:
            attrs += ' vertex="1"'
            geo = f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/>'
        self.cells.append(f"<mxCell {attrs}>{geo}</mxCell>")
        return cid

    def icon(self, shape, label, x, y, color, w=56, h=56):
        style = (f"shape=mxgraph.azure.{shape};html=1;fillColor={color};strokeColor=none;"
                 "verticalLabelPosition=bottom;verticalAlign=top;align=center;fontSize=12;whiteSpace=nowrap;")
        return self.add(style, label, x, y, w, h)

    def group(self, label, x, y, w, h, color):
        style = (f"rounded=1;arcSize=4;html=1;fillColor=none;dashed=1;strokeColor={color};strokeWidth=2;"
                 f"verticalAlign=top;align=left;spacingLeft=10;spacingTop=6;fontStyle=1;fontColor={color};fontSize=13;")
        return self.add(style, label, x, y, w, h)

    def box(self, label, x, y, w, h, color, fill="#FFFFFF", bold=False):
        style = (f"rounded=1;arcSize=8;html=1;whiteSpace=wrap;fillColor={fill};strokeColor={color};strokeWidth=1.5;"
                 f"fontSize=12;{'fontStyle=1;' if bold else ''}")
        return self.add(style, label, x, y, w, h)

    def arrow(self, src, tgt, label="", color=GREY, dashed=False, points=None):
        style = (f"edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;endFill=1;strokeColor={color};"
                 f"strokeWidth=1.5;fontSize=11;labelBackgroundColor=#FFFFFF;{'dashed=1;' if dashed else ''}")
        return self.add(style, label, edge=True, src=src, tgt=tgt, points=points)

    def text(self, label, x, y, w=300, h=30, size=12, bold=False, color="#111827"):
        style = f"text;html=1;align=left;verticalAlign=middle;fontSize={size};fontColor={color};{'fontStyle=1;' if bold else ''}"
        return self.add(style, label, x, y, w, h)

    def legend(self, x, y):
        self.text("Legend", x, y, 120, 20, 12, True)
        for i, (c, t) in enumerate([(SHOP, "Shopify platform"), (GH, "GitHub / CI"), (GOOG, "Google"), (CUSTOM, "Built in this repo")]):
            self.add(f"rounded=1;html=1;fillColor={c};strokeColor=none;", "", x, y + 26 + i * 24, 16, 16)
            self.text(t, x + 24, y + 22 + i * 24, 160, 24, 11)

    def xml(self):
        body = '<mxCell id="0"/><mxCell id="1" parent="0"/>' + "".join(self.cells)
        return (f'<diagram id="page{self.name.split()[0]}" name="{escape(self.name)}">'
                f'<mxGraphModel dx="{self.w}" dy="{self.h}" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" '
                f'arrows="1" fold="1" page="1" pageScale="1" pageWidth="{self.w}" pageHeight="{self.h}" math="0" shadow="0">'
                f"<root>{body}</root></mxGraphModel></diagram>")


# ---------- Page 1: deployment and data flow ----------
p1 = Page("3 Deployment", 1500, 820)
p1.text("Deployment and data flow", 40, 20, 600, 30, 18, True)

dev = p1.icon("laptop", "Developer", 60, 140, GREY)
p1.group("GitHub", 190, 80, 440, 200, GH)
repo = p1.icon("github_code", "1. PR to<br>theme repo", 230, 140, GH)
ci = p1.icon("automation", "2. Actions:<br>Theme Check", 370, 140, GH)
lh = p1.icon("health_monitoring", "3. Lighthouse CI<br>perf 85+, a11y 95+", 520, 140, GH)

p1.group("Shopify (dev store)", 680, 80, 580, 600, SHOP)
integ = p1.icon("git_repository", "4. GitHub integration<br>sync on merge", 720, 140, SHOP)
themeA = p1.box("Theme A (live)<br>bundle below description", 880, 110, 180, 56, SHOP)
themeB = p1.box("Theme B (variant)<br>bundle under buy buttons", 880, 200, 180, 56, SHOP)
roll = p1.icon("load_balancer_generic", "5. Rollouts<br>50/50 split", 1130, 150, SHOP)
cdn = p1.icon("content_delivery_network", "6. Liquid render<br>+ CDN", 1130, 320, SHOP)
api = p1.icon("code_file", "Admin<br>GraphQL API", 720, 470, SHOP)
admin = p1.icon("sql_database", "Metaobjects<br>+ metafields", 900, 470, SHOP)
pixel = p1.box("Customer events sandbox<br>(custom pixel)", 1060, 470, 180, 56, CUSTOM)

shopper = p1.icon("user", "Shopper", 1380, 320, GREY)
ga4 = p1.icon("sql_reporting", "7. GA4 funnel", 1380, 600, GOOG)
setup = p1.box("scripts/setup-store.mjs<br>(idempotent)", 470, 473, 170, 50, CUSTOM)

p1.arrow(dev, repo, "push")
p1.arrow(repo, ci, "on PR", GH)
p1.arrow(ci, lh, "pass", GH)
p1.arrow(repo, integ, "merge to main", GH, points=[(258, 50), (748, 50)])
p1.arrow(integ, themeA, "", SHOP)
p1.arrow(integ, themeB, "", SHOP)
p1.arrow(themeA, roll, "", SHOP)
p1.arrow(themeB, roll, "", SHOP)
p1.arrow(roll, cdn, "", SHOP)
p1.arrow(cdn, shopper, "HTML", SHOP)
p1.arrow(admin, cdn, "metaobject data", SHOP, dashed=True, points=[(928, 348)])
p1.arrow(setup, api, "create definitions", CUSTOM)
p1.arrow(api, admin, "", SHOP)
p1.arrow(shopper, pixel, "events", GREY, dashed=True, points=[(1408, 498)])
p1.arrow(pixel, ga4, "gtag", GOOG, points=[(1150, 628)])
p1.legend(60, 560)

# ---------- Page 2: product page block structure ----------
p2 = Page("7 Modules: product page blocks", 1300, 760)
p2.text("Product page: section and theme blocks", 40, 20, 600, 30, 18, True)
sec = p2.box("section: product-information", 480, 80, 300, 44, SHOP, "#E3F1EC", True)
gal = p2.box("_product-media-gallery (static)", 140, 180, 260, 40, SHOP)
det = p2.box("_product-details (static)", 760, 180, 260, 40, SHOP)
p2.arrow(sec, gal, "", SHOP)
p2.arrow(sec, det, "", SHOP)
rows = [
    ("group: title + price", SHOP), ("variant-picker", SHOP), ("buy-buttons", SHOP),
    ("trust-badges", CUSTOM), ("bundle-offer  +  assets/bundle-offer.js", CUSTOM), ("text: description", SHOP),
    ("coffee-profile", CUSTOM), ("guide-dialog", CUSTOM), ("product-faq  +  FAQPage JSON-LD", CUSTOM),
]
prev = det
for i, (label, color) in enumerate(rows):
    fill = "#FFF4E6" if color == CUSTOM else "#FFFFFF"
    b = p2.box(f"{i + 1}. {label}", 800, 250 + i * 50, 300, 36, color, fill)
    p2.arrow(det, b, "", GREY, points=[(780, 268 + i * 50)])
p2.text("Order = block_order in templates/product.json. Custom blocks hide when their metafield is empty.", 140, 260, 560, 40, 12)
p2.legend(140, 330)

# ---------- Page 3: data model ----------
p3 = Page("8 Data model", 1300, 760)
p3.text("Data model: product metafields and metaobjects", 40, 20, 700, 30, 18, True)


def table(page, title, fields, x, y, color, w=240):
    row_h = 26
    h = 30 + row_h * len(fields)
    style = (f"shape=table;startSize=30;container=1;collapsible=0;childLayout=tableLayout;fixedRows=1;rowLines=1;"
             f"fontStyle=1;align=center;resizeLast=1;html=1;strokeColor={color};fillColor={color};fontColor=#FFFFFF;")
    tid = page.add(style, title, x, y, w, h)
    for i, (k, t) in enumerate(fields):
        rid = page.add("shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=#FFFFFF;"
                       "collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;top=0;left=0;right=0;bottom=0;html=1;",
                       "", 0, 30 + i * row_h, w, row_h, parent=tid)
        page.add("shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;spacingLeft=6;html=1;fontSize=11;",
                 k, 0, 0, w * 0.5, row_h, parent=rid)
        page.add("shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;right=0;align=left;spacingLeft=6;html=1;fontSize=11;fontColor=#6B7280;",
                 t, w * 0.5, 0, w * 0.5, row_h, parent=rid)
    return tid


prod = table(p3, "Product", [("id", "ID"), ("title", "text"), ("custom.coffee_profile", "ref, 0..1"),
                             ("custom.guide", "ref, 0..1"), ("custom.faqs", "list ref, 0..n"),
                             ("custom.bundle_products", "list product, 0..3")], 80, 220, SHOP, 300)
cp = table(p3, "coffee_profile (metaobject)", [("origin", "text"), ("process", "text"), ("altitude_m", "integer"),
                                               ("roast_level", "integer 1-5"), ("tasting_notes", "list text"),
                                               ("brew_methods", "list text")], 560, 70, CUSTOM)
gd = table(p3, "guide (metaobject)", [("title", "text"), ("table", "JSON headers + rows"), ("note", "multi-line text")], 560, 330, CUSTOM)
fq = table(p3, "faq (metaobject)", [("question", "text"), ("answer", "rich text")], 560, 500, CUSTOM)
bp = p3.box("Product (bundle item)", 130, 520, 200, 50, SHOP)

er = "edgeStyle=entityRelationEdgeStyle;html=1;strokeColor=#6B7280;strokeWidth=1.5;fontSize=11;"
p3.add(er + "endArrow=ERzeroToOne;startArrow=ERmandOne;", "", edge=True, src=prod, tgt=cp)
p3.add(er + "endArrow=ERzeroToOne;startArrow=ERmandOne;", "", edge=True, src=prod, tgt=gd)
p3.add(er + "endArrow=ERzeroToMany;startArrow=ERmandOne;", "", edge=True, src=prod, tgt=fq)
p3.add("edgeStyle=orthogonalEdgeStyle;html=1;strokeColor=#6B7280;strokeWidth=1.5;endArrow=ERzeroToMany;startArrow=ERmandOne;",
       "bundle_products", edge=True, src=prod, tgt=bp)
p3.text("Definitions created by scripts/setup-store.mjs. Storefront access: PUBLIC_READ.", 80, 640, 700, 30, 12)

# ---------- Page 4: bundle add-to-cart sequence ----------
p4 = Page("5 Bundle add-to-cart sequence", 1400, 900)
p4.text("Sequence: add bundle to cart (with failure path)", 40, 20, 700, 30, 18, True)
names = [("Shopper", GREY), ("bundle-offer element", CUSTOM), ("Horizon event bus", SHOP),
         ("Cart AJAX API", SHOP), ("Cart drawer", SHOP)]
lifel = []
for i, (n, c) in enumerate(names):
    style = (f"shape=umlLifeline;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;collapsible=0;"
             f"recursiveResize=0;outlineConnect=0;size=40;strokeColor={c};fontStyle=1;fontSize=12;")
    if n == "Shopper":
        style = "shape=umlLifeline;participant=umlActor;perimeter=lifelinePerimeter;whiteSpace=wrap;html=1;container=1;collapsible=0;recursiveResize=0;verticalAlign=top;spacingTop=36;outlineConnect=0;size=40;fontStyle=1;"
    x, w = (140, 40) if n == "Shopper" else (80 + i * 250, 160)
    lifel.append(p4.add(style, n, x, 70, w, 700))

msg = "html=1;verticalAlign=bottom;endArrow=block;endFill=1;fontSize=11;strokeWidth=1.2;"
ret = "html=1;verticalAlign=bottom;endArrow=open;dashed=1;fontSize=11;strokeColor=#6B7280;"


def m(page, a, b, y, label, style=msg):
    xa = 160 + a * 250
    xb = 160 + b * 250
    cid = page.id()
    page.cells.append(
        f'<mxCell id="{cid}" value="{escape(label)}" style="{style}" edge="1" parent="1">'
        f'<mxGeometry relative="1" as="geometry"><mxPoint x="{xa}" y="{y}" as="sourcePoint"/>'
        f'<mxPoint x="{xb}" y="{y}" as="targetPoint"/></mxGeometry></mxCell>')


m(p4, 0, 1, 160, "1. click Add bundle")
m(p4, 1, 1, 190, "2. read selected variant from product form")
m(p4, 1, 2, 230, "3. CartLinesUpdateEvent(lines, promise)")
m(p4, 2, 4, 260, "4. drawer shows loading")
m(p4, 1, 3, 300, "5. POST /cart/add.js {items[], sections}")
p4.add(f"shape=umlFrame;whiteSpace=wrap;html=1;width=60;height=26;strokeColor={GREY};fontStyle=1;", "alt", 120, 330, 1140, 360)
p4.text("[200 OK]", 130, 360, 120, 20, 11, True)
m(p4, 3, 1, 380, "6. items + rendered sections", ret)
m(p4, 1, 3, 410, "7. GET /cart.json")
m(p4, 3, 1, 440, "8. cart", ret)
m(p4, 1, 2, 470, "9. resolve promise (didError: false, sections)")
m(p4, 2, 4, 500, "10. morph drawer HTML, open drawer")
p4.add(f"endArrow=none;dashed=1;html=1;strokeColor={GREY};", "", edge=True, points=None)
p4.text("[422 sold out / network error]", 130, 560, 260, 20, 11, True)
m(p4, 3, 1, 590, "6b. error description", ret)
m(p4, 1, 2, 620, "7b. CartErrorEvent + resolve (didError: true)")
m(p4, 1, 0, 660, "8b. inline error, role=alert, button re-enabled", ret)
p4.add(f"line;strokeWidth=1;dashed=1;html=1;strokeColor={GREY};", "", 120, 545, 1140, 10)


C4P = "shape=mxgraph.c4.person2;whiteSpace=wrap;html=1;align=center;metaEdit=1;points=[[0.5,0,0],[1,0.5,0],[1,0.75,0],[0.75,1,0],[0.5,1,0],[0.25,1,0],[0,0.75,0],[0,0.5,0]];resizable=0;fontSize=11;fontColor=#FFFFFF;strokeColor=none;"


def c4(page, kind, name, desc, x, y, color, w=220, h=110):
    return page.box(f"<b>{name}</b><br><font style='font-size:10px'>[{kind}]</font><br><br>{desc}", x, y, w, h, color,
                    "#FFFFFF")


def person(page, name, desc, x, y, color=GREY):
    return page.add(C4P + f"fillColor={color};", f"<b>{name}</b><br><font style='font-size:10px'>{desc}</font>", x, y,
                    200, 180)


# ---------- Page 1: system context ----------
c1 = Page("1 System context", 1300, 760)
c1.text("System context (C4 level 1)", 40, 20, 600, 30, 18, True)
shopper1 = person(c1, "Shopper", "browses, compares, buys", 80, 120)
merch1 = person(c1, "Merchant / developer", "edits content, ships theme", 80, 440, CUSTOM)
store1 = c1.box("<b>Coffee store theme</b><br>[Software system]<br><br>Horizon theme + custom blocks, structured data, bundle, A/B variant",
                480, 280, 300, 140, CUSTOM, "#FFF4E6", False)
shop1 = c1.box("<b>Shopify</b><br>[External system]<br>hosting, Liquid render, cart, checkout, Rollouts", 900, 110, 260, 110, SHOP)
gh1 = c1.box("<b>GitHub</b><br>[External system]<br>repo, Actions: Theme Check, Lighthouse CI", 900, 300, 260, 110, GH)
ga1 = c1.box("<b>Google Analytics 4</b><br>[External system]<br>view_item to purchase funnel", 900, 490, 260, 110, GOOG)
c1.arrow(shopper1, store1, "views pages, adds bundle", GREY, points=[(400, 320)])
c1.arrow(merch1, store1, "pushes code, fills metaobjects", CUSTOM)
c1.arrow(store1, shop1, "runs on", SHOP, points=[(830, 300), (830, 165)])
c1.arrow(store1, gh1, "lives in", GH)
c1.arrow(store1, ga1, "sends events", GOOG, points=[(830, 400), (830, 545)])

# ---------- Page 2: containers ----------
c2 = Page("2 Containers", 1400, 820)
c2.text("Containers (C4 level 2)", 40, 20, 600, 30, 18, True)
shopper2 = person(c2, "Shopper", "mobile first", 60, 300)
c2.group("Shopify store", 320, 70, 720, 660, SHOP)
liquid = c4(c2, "Liquid templates", "Theme sections + blocks", "Horizon base, 5 custom blocks, JSON-LD snippets", 360, 120, CUSTOM)
js = c4(c2, "Web Component, 6 KB", "bundle-offer.js", "live total, one-call add, Horizon cart events", 360, 300, CUSTOM)
pixel2 = c4(c2, "Custom pixel", "GA4 pixel", "Customer events sandbox, off main thread", 760, 480, CUSTOM)
meta = c4(c2, "Shopify data", "Metaobjects + metafields", "coffee_profile, guide, faq, bundle_products", 760, 120, SHOP)
cart = c4(c2, "Shopify API", "Cart AJAX API", "/cart/add.js, /cart.json, section rendering", 760, 300, SHOP)
roll2 = c4(c2, "Shopify feature", "Rollouts", "Theme A vs Theme B, 50/50", 360, 480, SHOP)
setup2 = c4(c2, "Node script", "setup-store.mjs", "creates definitions via Admin GraphQL, idempotent", 1100, 120, CUSTOM, 240)
ci2 = c4(c2, "GitHub Actions", "CI", "Theme Check, Lighthouse CI budget", 1100, 300, GH, 240)
ga2 = c4(c2, "SaaS", "GA4", "funnel reports", 1100, 480, GOOG, 240)
c2.arrow(shopper2, liquid, "HTTPS", GREY, points=[(160, 175)])
c2.arrow(liquid, meta, "reads", SHOP, dashed=True)
c2.arrow(js, cart, "fetch", SHOP)
c2.arrow(pixel2, ga2, "gtag", GOOG)
c2.arrow(setup2, meta, "Admin GraphQL", CUSTOM)
c2.arrow(roll2, liquid, "picks theme", SHOP, points=[(340, 535), (340, 200)])
c2.legend(60, 600)

# ---------- Page 4: data flow ----------
d4 = Page("4 Data flow: content and analytics", 1500, 700)
d4.text("Data flow: content in, events out", 40, 20, 700, 30, 18, True)
steps = [("Merchant fills<br>metaobjects", CUSTOM), ("Metafields on<br>product", SHOP), ("Liquid blocks<br>render HTML + JSON-LD", CUSTOM),
         ("CDN to shopper", SHOP), ("Shopper events:<br>view, add, checkout", GREY), ("Custom pixel<br>(sandbox)", CUSTOM),
         ("GA4 funnel<br>view_item to purchase", GOOG)]
prev = None
for i, (label, color) in enumerate(steps):
    x = 40 + i * 205
    b = d4.box(label, x, 200, 170, 80, color, "#FFF4E6" if color == CUSTOM else "#FFFFFF")
    if prev:
        d4.arrow(prev, b, "", color)
    prev = b
d4.text("Empty metafield: block renders nothing (no broken layout).", 40, 330, 700, 24, 12)
d4.text("Per-variant results come from Rollouts; the pixel sends no theme id.", 40, 360, 700, 24, 12)
d4.text("Pixel sends product, price, quantity and order id only: no customer contact data.", 40, 390, 700, 24, 12)
d4.legend(40, 450)

# ---------- Page 6: use cases ----------
u6 = Page("6 Use cases", 1300, 800)
u6.text("Use cases", 40, 20, 600, 30, 18, True)
actor = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fontSize=12;"
sh6 = u6.add(actor, "Shopper", 80, 345, 40, 80)
me6 = u6.add(actor, "Merchant", 1160, 345, 40, 80)
u6.group("Coffee store theme", 260, 70, 780, 660, CUSTOM)
uc = "ellipse;whiteSpace=wrap;html=1;fontSize=12;strokeColor=%s;fillColor=#FFFFFF;"
cases_s = ["Read coffee profile", "Open brew / size guide", "Read FAQ", "Add bundle in one click", "See bundle error, retry"]
cases_m = ["Fill product metaobjects", "Run store setup script", "Start A/B test (Rollouts)", "Compare variants (Rollouts report)", "Ship theme via PR"]
for i, t in enumerate(cases_s):
    e = u6.add(uc % CUSTOM, t, 300 + (2 - abs(i - 2)) * 60, 110 + i * 120, 220, 70)
    u6.add("endArrow=none;html=1;strokeColor=#6B7280;strokeWidth=1.5;", "", edge=True, src=sh6, tgt=e)
for i, t in enumerate(cases_m):
    e = u6.add(uc % SHOP, t, 780 - (2 - abs(i - 2)) * 60, 110 + i * 120, 220, 70)
    u6.add("endArrow=none;html=1;strokeColor=#6B7280;strokeWidth=1.5;", "", edge=True, src=me6, tgt=e)

# ---------- Page 9: state machines ----------
s9 = Page("9 State machines", 1400, 820)
s9.text("State machines: bundle button and A/B test", 40, 20, 700, 30, 18, True)
st = "rounded=1;arcSize=40;whiteSpace=wrap;html=1;fontSize=12;strokeColor=%s;fillColor=#FFFFFF;"
start = "ellipse;html=1;fillColor=#111827;strokeColor=none;"
s9.text("Bundle add button", 40, 100, 160, 24, 14, True)
i0 = s9.add(start, "", 60, 168, 24, 24)
idle = s9.add(st % CUSTOM, "Idle<br>total shown", 140, 150, 150, 60)
load = s9.add(st % CUSTOM, "Adding<br>button disabled", 380, 150, 150, 60)
ok = s9.add(st % SHOP, "Added<br>drawer open", 640, 100, 150, 60)
err = s9.add(st % "#B91C1C", "Error<br>role=alert", 640, 220, 150, 60)
s9.arrow(i0, idle)
s9.arrow(idle, load, "click")
s9.arrow(load, ok, "200 OK")
s9.arrow(load, err, "422 / network")
s9.arrow(err, idle, "button re-enabled", points=[(715, 320), (215, 320)])
s9.arrow(ok, idle, "variant change", points=[(715, 75), (215, 75)])
s9.text("A/B test (Shopify Rollouts)", 40, 360, 300, 24, 14, True)
a0 = s9.add(start, "", 60, 430, 24, 24)
draft = s9.add(st % SHOP, "Draft<br>Theme B ready", 140, 410, 150, 60)
run = s9.add(st % SHOP, "Running<br>50/50 split", 380, 410, 150, 60)
win = s9.add(st % SHOP, "Winner published", 640, 360, 170, 60)
stop = s9.add(st % GREY, "Stopped<br>Theme A kept", 640, 480, 170, 60)
s9.arrow(a0, draft)
s9.arrow(draft, run, "start")
s9.arrow(run, win, "planned sample reached:<br>add-to-cart up, guard held", points=[(455, 390)])
s9.arrow(run, stop, "no lift, or checkout<br>conversion drops", points=[(455, 510)])

xml = '<mxfile host="drawio" type="device">' + "".join(p.xml() for p in (c1, c2, p1, d4, p4, u6, p2, p3, s9)) + "</mxfile>"
open(OUT, "w", encoding="utf-8").write(xml)
print("wrote", OUT)
