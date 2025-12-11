# drawplot
This script creates a  whiteboard for handwriting linear equations . After drawing and clicking "Done", it captures the canvas, uses EasyOCR to recognize text, parses the equation with SymPy, and plots it using Matplotlib.


### Running
- Draw your equation (e.g. write "y = 2x")
- Press the "Done" button
- Wait 3–8 seconds for OCR
- a matplotlib plot pops up!

### requirements
- numpy
- matplotlib
- sympy
- pillow
- EasyOCR (will download ~100 MB of models the first time you run it)


