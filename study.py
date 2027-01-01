import sys, csv, math


def speeds(rows):
    previous = {}
    for row in rows:
        i = int(row["id"])
        t, x, y = [float(row[k]) for k in ("seconds", "x", "y")]
        if not all(map(math.isfinite, [t, x, y])) or t < 0:
            raise ValueError("Invalid position")
        old = previous.get(i)
        speed = ""
        if old:
            dt = t - old[0]
            if dt <= 0:
                raise ValueError("Time must increase per track")
            if dt <= 1:
                speed = round(math.hypot(x - old[1], y - old[2]) / dt, 4)
        previous[i] = (t, x, y)
        yield i, t, x, y, speed


if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "sample.csv") as f:
        print("id,seconds,x,y,pixels_per_second")
        for row in speeds(csv.DictReader(f)):
            print(*row, sep=",")
