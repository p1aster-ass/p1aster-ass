import math
from html import escape

W, H = 44, 24
FRAMES = 36
DEPTH = 0.16
CHARS = " .:-=+*#%@"

# 2D lightning bolt vertices (clockwise)
V = [
    (0.20,  1.00),  # 0: top
    (-0.45, 0.05),  # 1: mid-left
    (-0.05, 0.05),  # 2: inner-left
    (-0.25, -1.00), # 3: bottom
    (0.45, -0.05),  # 4: mid-right
    (0.05, -0.05),  # 5: inner-right
]
TRIS_2D = [(0, 1, 2), (0, 2, 5), (2, 3, 5), (5, 3, 4)]

def build_mesh():
    tris = []
    # Front & back faces
    for a, b, c in TRIS_2D:
        tris.append(((V[a][0], V[a][1], DEPTH), (V[b][0], V[b][1], DEPTH), (V[c][0], V[c][1], DEPTH), (0, 0, 1)))
        tris.append(((V[a][0], V[a][1], -DEPTH), (V[c][0], V[c][1], -DEPTH), (V[b][0], V[b][1], -DEPTH), (0, 0, -1)))
    # Extruded side walls
    n = len(V)
    for i in range(n):
        x1, y1 = V[i]
        x2, y2 = V[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        length = math.hypot(dx, dy)
        nx, ny = -dy / length, dx / length
        p1, p2 = (x1, y1, DEPTH), (x2, y2, DEPTH)
        p3, p4 = (x2, y2, -DEPTH), (x1, y1, -DEPTH)
        tris.append((p1, p2, p3, (nx, ny, 0)))
        tris.append((p1, p3, p4, (nx, ny, 0)))
    return tris

def rotate(p, ay, ax=0.22):
    x, y, z = p
    # Rotate Y
    cy, sy = math.cos(ay), math.sin(ay)
    x, z = x * cy + z * sy, -x * sy + z * cy
    # Slight tilt X for 3D depth
    cx, sx = math.cos(ax), math.sin(ax)
    y, z = y * cx - z * sx, y * sx + z * cx
    return (x, y, z)

def render_frame(mesh, angle):
    buf = [[" "] * W for _ in range(H)]
    zbuf = [[-1e9] * W for _ in range(H)]
    light = (0.4, 0.5, 0.75)
    l_len = math.sqrt(sum(c * c for c in light))
    light = tuple(c / l_len for c in light)

    for p0, p1, p2, norm in mesh:
        r0, r1, r2 = rotate(p0, angle), rotate(p1, angle), rotate(p2, angle)
        rn = rotate(norm, angle)
        lum = max(0.18, sum(rn[i] * light[i] for i in range(3)))
        ch = CHARS[min(len(CHARS) - 1, int(lum * (len(CHARS) - 1)))]

        steps = 26
        for i in range(steps + 1):
            u = i / steps
            for j in range(steps + 1 - i):
                v = j / steps
                w = 1.0 - u - v
                x = r0[0] * u + r1[0] * v + r2[0] * w
                y = r0[1] * u + r1[1] * v + r2[1] * w
                z = r0[2] * u + r1[2] * v + r2[2] * w

                persp = 3.2 / (3.2 - z)
                sx = int(W / 2 + x * persp * 17)
                sy = int(H / 2 - y * persp * 9.5)
                if 0 <= sx < W and 0 <= sy < H and z > zbuf[sy][sx]:
                    zbuf[sy][sx] = z
                    buf[sy][sx] = ch

    return ["".join(row) for row in buf]

def build_svg():
    mesh = build_mesh()
    duration = 3.6
    step_pct = 100.0 / FRAMES

    css = [
        "text { font-family: 'JetBrains Mono', 'Fira Code', monospace; font-size: 13px; fill: #38bdf8; white-space: pre; }",
        ".f { opacity: 0; animation: spin %.2fs steps(1, end) infinite; }" % duration,
        f"@keyframes spin {{ 0% {{ opacity: 1; }} {step_pct:.3f}%, 100% {{ opacity: 0; }} }}"
    ]

    groups = []
    for i in range(FRAMES):
        angle = 2 * math.pi * i / FRAMES
        lines = render_frame(mesh, angle)
        delay = -(duration * (FRAMES - i) / FRAMES)
        tspans = "".join(
            f'<tspan x="14" dy="{15 if idx else 0}">{escape(line)}</tspan>'
            for idx, line in enumerate(lines)
        )
        groups.append(f'<g class="f" style="animation-delay: {delay:.3f}s"><text y="22">{tspans}</text></g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 380" width="380" height="380">
  <rect width="100%" height="100%" rx="12" fill="#0d1117"/>
  <style>{" ".join(css)}</style>
  {"".join(groups)}
</svg>'''

    with open("lightning_3d.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    print("Created lightning_3d.svg")

if __name__ == "__main__":
    build_svg()