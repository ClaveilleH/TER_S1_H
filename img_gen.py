from PIL import Image, ImageDraw

def draw_maze_pillow(adj, cell_size=20, margin=20, line_width=2, out="maze.png"):
    # calc bounds
    xs = [p[0] for p in adj.keys()]
    ys = [p[1] for p in adj.keys()]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    w = (maxx - minx + 1) * cell_size + 2*margin
    h = (maxy - miny + 1) * cell_size + 2*margin

    img = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(img)

    drawn = set()
    for (x, y), neighs in adj.items():
        for (nx, ny) in neighs:
            edge = tuple(sorted(((x,y),(nx,ny))))
            if edge in drawn: continue
            drawn.add(edge)
            x1 = (x - minx) * cell_size + margin
            y1 = (y - miny) * cell_size + margin
            x2 = (nx - minx) * cell_size + margin
            y2 = (ny - miny) * cell_size + margin
            draw.line((x1, y1, x2, y2), fill="black", width=line_width)

    # draw border
    draw.rectangle((margin-line_width//2, margin-line_width//2, w-margin+line_width//2, h-margin+line_width//2), outline="black", width=line_width)
    img.save(out)
    print("Saved", out)


if __name__ == "__main__":
    import jade
    mase = jade.create_maze(20, 20)
    draw_maze_pillow(mase, out="maze.png")
    import visualiser
    visualiser.visualize_maze_from_dict(mase, 20, 20)