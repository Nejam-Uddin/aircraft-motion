"""How far does a tracked aircraft move across a video frame?"""

from math import hypot, isfinite
import argparse


def observe(history, track, frame, x, y, fps):
    if not all(map(isfinite, [x, y, fps])) or fps <= 0:
        raise ValueError("Invalid sample")
    prev = history.get(track)
    if prev and frame <= prev[0]:
        raise ValueError("Out of order")
    history[track] = (frame, x, y)
    if prev and frame - prev[0] <= fps:
        return hypot(x - prev[1], y - prev[2]) * fps / (frame - prev[0])


def video(path, weights):
    import cv2
    from ultralytics import YOLO

    model = YOLO(weights)
    cap = cv2.VideoCapture(path)
    try:
        fps = cap.get(cv2.CAP_PROP_FPS)
        if not cap.isOpened() or not isfinite(fps) or fps <= 0:
            raise ValueError("Unreadable video or FPS")
        idx = 0
        while True:
            ok, img = cap.read()
            if not ok:
                break
            boxes = model.track(
                img, persist=True, tracker="botsort.yaml", verbose=False
            )[0].boxes
            if boxes.id is not None:
                for ident, box in zip(boxes.id.tolist(), boxes.xywh.tolist()):
                    yield idx, int(ident), *box[:2], fps
            idx += 1
    finally:
        cap.release()


def demo():
    p = argparse.ArgumentParser()
    p.add_argument("--video")
    p.add_argument("--weights")
    a = p.parse_args()
    if bool(a.video) != bool(a.weights):
        p.error("Specify video and weights together")
    rows = (
        video(a.video, a.weights)
        if a.video
        else [
            (0, 7, 20, 20, 30),
            (1, 7, 23, 24, 30),
            (3, 7, 29, 32, 30),
            (4, 7, 32, 32, 30),
        ]
    )
    h = {}
    print("frame,id,x,y,pixels_per_second")
    for f, i, x, y, fps in rows:
        v = observe(h, i, f, x, y, fps)
        print(f, i, x, y, "" if v is None else round(v, 2), sep=",")


if __name__ == "__main__":
    demo()
