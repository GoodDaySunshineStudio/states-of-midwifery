"""Shared brand pieces: the solid Ohio Star mark and the fine-line quilt block."""
PLUM = "#3E1D3A"; PLUM_DEEP = "#2B1328"; GOLD = "#E9CD8F"; CREAM = "#FBF4EA"
# 8 star-point triangles + center square, on a 300 x 300 grid
STAR_D = ("M100 0L150 50L100 100ZM200 0L150 50L200 100ZM100 200L150 250L100 300ZM200 200L150 250L200 300Z"
          "M0 100L50 150L100 100ZM0 200L50 150L100 200ZM200 100L250 150L300 100ZM200 200L250 150L300 200Z"
          "M100 100H200V200H100Z")
# 4-point star with a center square (16 px favicon only), on a 16 x 16 grid
STAR4_D = "M6 6H10V10H6ZM6 6L8 1.6L10 6ZM10 6L14.4 8L10 10ZM10 10L8 14.4L6 10ZM6 10L1.6 8L6 6Z"

def star_svg(cls="", color="currentColor", label=None):
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true" focusable="false"'
    return f'<svg class="{cls}" viewBox="0 0 300 300" {a}><path d="{STAR_D}" fill="{color}"/></svg>'

def quilt_block_svg(color=GOLD, stitch=True):
    pts = STAR_D.rsplit("M100 100H200V200H100Z", 1)[0]
    diag = "M100 0L200 100M200 0L100 100M100 200L200 300M200 200L100 300M0 100L100 200M0 200L100 100M200 100L300 200M200 200L300 100"
    corners = "".join(f"M{x} {y-22}L{x+22} {y}L{x} {y+22}L{x-22} {y}Z" for x, y in [(50,50),(250,50),(50,250),(250,250)])
    st = f'<rect x="-14" y="-14" width="328" height="328" fill="none" stroke="{color}" stroke-dasharray="5 6" opacity=".6" vector-effect="non-scaling-stroke"/>' if stitch else ""
    return (f'<svg viewBox="-20 -20 340 340" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="{color}" stroke-width="1.6" vector-effect="non-scaling-stroke" stroke-linejoin="round">'
            f'<path d="{pts}" fill="{color}" fill-opacity=".16" stroke="none"/><rect width="300" height="300" vector-effect="non-scaling-stroke"/>'
            f'<path d="M100 0V300M200 0V300M0 100H300M0 200H300" vector-effect="non-scaling-stroke"/><path d="{diag}" vector-effect="non-scaling-stroke"/>'
            f'<path d="M150 100L200 150L150 200L100 150Z" vector-effect="non-scaling-stroke"/><path d="M150 122L178 150L150 178L122 150Z" fill="{color}" fill-opacity=".22" vector-effect="non-scaling-stroke"/>'
            f'<path d="{corners}" vector-effect="non-scaling-stroke"/></g><circle cx="150" cy="150" r="7" fill="{color}"/>{st}</svg>')
