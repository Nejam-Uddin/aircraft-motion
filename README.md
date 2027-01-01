# Aircraft motion in video

How far does a tracked aircraft move across a video frame?

![Hand-defined image coordinates and apparent speed for three intervals, including the gap at frame 2.](preview.jpg)

Hand-defined image coordinates and apparent speed for three intervals, including the gap at frame 2. [Reproduce the plot](plot.py) with Matplotlib and NumPy using `python plot.py`.

The track moves 10 pixels between frames 1 and 3. At 30 frames/s that gives 150 px/s after accounting for the missing frame.

### Experiment

**Irregular timestamps.** Feed [timestamped track centres](sample.csv) to the CSV processor as a positional file argument. It computes speed per ID from elapsed seconds and restarts after a gap longer than one second. Blank values mean unavailable. These are illustrative positions. Run `python study.py` to reproduce [the recorded output](study.csv).

### Example output

~~~text
frame,id,x,y,pixels_per_second
0,7,20,20,
1,7,23,24,150.0
3,7,29,32,150.0
4,7,32,32,90.0
~~~

### How it works

The notebook trained YOLOv8n and used BoT-SORT track IDs. This revision measures centre displacement over elapsed frames. Optional video mode reads local weights and a constant-rate clip, then writes observations to standard output. The example below uses hand-defined centres with a skipped frame.

### Run locally

Use Python 3.12 in a fresh virtual environment.

~~~sh
python main.py
python -m unittest -v
~~~

For local inference install ultralytics and opencv-python in a separate environment. Run `python main.py --video clip.mp4 --weights best.pt` with trusted files. Use the same dataset classes as training.

### Verification and limits

The [test suite](test_main.py) passed 5 checks locally. The [example](example.txt) comes from [main.py](main.py) with its default inputs.

Image motion includes camera movement. A fixed multiplier cannot establish airspeed. The demo tests the geometry only. Model weights, training data and videos are excluded.

_Adapted from Nejam’s aircraft tracking Colab · AI-assisted revision._
