# gridsplit

Split a single image into a grid of N equal tiles.

## Requirements

- Python 3.8+
- [Pillow](https://python-pillow.org/)

```
pip install -r requirements.txt
```

## Usage

```
python split_image.py <image_path> <N>
```

`N` must be `4`, `9`, or `16`, corresponding to a 2×2, 3×3, or 4×4 grid.

## Output

A directory named `<original_stem>_<N>` is created next to the source image.  
Each tile is saved as `<col>_<row><ext>` (zero-indexed, left-to-right, top-to-bottom).

## Example

```
python split_image.py photo.jpg 9
```

Creates `photo_9/` containing:

```
0_0.jpg  1_0.jpg  2_0.jpg
0_1.jpg  1_1.jpg  2_1.jpg
0_2.jpg  1_2.jpg  2_2.jpg
```

> Note: if the image dimensions are not evenly divisible by the grid size, the rightmost column and bottom row may be trimmed by a few pixels.
