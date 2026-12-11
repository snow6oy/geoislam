''' an isometric grid is made of equilateral triangle
    with three sets of parallel lines 
    angles are 30°, 90°, and 150°
'''
import math
from shapely.geometry import LineString, MultiLineString, Polygon, LinearRing
from share import SvgModel

COS30 = math.cos(math.radians(30))  # ~0.8660254
SIN30 = math.sin(math.radians(30))  # 0.5

def to_iso(x: float, y: float, z: float = 0.0) -> tuple[float, float]:
  return ((x - y) * COS30, (x + y) * SIN30 + z)


def isometricGrid(
    cols: int = 8, rows: int = 8, step: float = 1.0
) -> MultiLineString:
  lines     = []
  ''' align with page centre
  '''
  rows_step = rows * step
  half_rows = int(rows_step / 2) 
  x_start   = half_rows - rows_step 

  '''
  #for i in range(cols + 1):
    p1 = to_iso(x, 0.0)
    p2 = to_iso(x, rows * step)
  '''
  # Grid lines parallel to the y-axis (advancing along x)
  for i in range(half_rows, cols + half_rows):
    x  = i * step
    p1 = to_iso(x, x_start)
    p2 = to_iso(x, half_rows)
    lines.append(LineString([p1, p2]))

  cols_step = cols * step            #  6 * 1 =  6
  half_cols = int(cols_step / 2)     #  6 / 2 =  3
  y_start   = half_cols + cols_step  #  3 + 6 =  9
  j_start   = int(half_cols - cols_step)  #  3 - 6 = -3
  print(f'{rows_step=} {half_rows=} {x_start=}')
  print(f'{cols_step=} {half_cols=} {y_start=} {j_start=}')

  # Grid lines parallel to the x-axis (advancing along y)
  '''
    lines.append(LineString([to_iso(0.0, y), to_iso(cols * step, y)]))
  for j in range(rows + 1):
  '''
  for j in range(j_start, half_cols):
    y  = j * step
    p1 = to_iso(y_start, y)
    p2 = to_iso(half_cols, y)
    lines.append(LineString([p1, p2]))
    print(f'{y=} p2 {p2[0]:2.2f} {p2[1]:2.2f}')
    #print(f'{y=} {to_iso(cols * step, y)}')
  return MultiLineString(lines)

def isometricCells(
    cols: int = 0, rows: int = 0, step: float = 1.0
) -> list[Polygon]:
  # Diamond cells useful for hit-testing, shading, or polygon operations
  cells = []
  i, j  = cols, rows
  #print(f'{i} {j} {cols} {rows}')
  #print(cell)
  cell  = LinearRing([   # changed from Polygon for SvgModel
          to_iso(i * step, j * step),
          to_iso((i + 1) * step, j * step),
          to_iso((i + 1) * step, (j + 1) * step),
          to_iso(i * step, (j + 1) * step),
      ])
  '''
      for i in range(cols)
      for j in range(rows)
  '''
  cells.append(cell)
  return cells

def make_isometric_grid(
    cols: int = 8, rows: int = 8, step: float = 1.0
) -> tuple[MultiLineString, list[Polygon]]:
  lines     = []
  for i in range(cols + 1):
    x  = i * step
    lines.append(LineString([to_iso(x, 0.0), to_iso(x, rows * step)]))

  for j in range(rows + 1):
    y  = j * step
    lines.append(LineString([to_iso(0.0, y), to_iso(cols * step, y)]))

  # Diamond cells useful for hit-testing, shading, or polygon operations
  cells = [
      LinearRing([   # changed from Polygon for SvgModel
          to_iso(i * step, j * step),
          to_iso((i + 1) * step, j * step),
          to_iso((i + 1) * step, (j + 1) * step),
          to_iso(i * step, (j + 1) * step),
      ])
      for i in range(cols)
      for j in range(rows)
  ]

  return MultiLineString(lines), cells

hw          = 30
s           = 5.0
h2          = int(hw / 2) # fake attempt at sizing froma to iso
svg         = SvgModel(hw * s, hw=(hw * s, h2 * s), stroke_width=.2)
#grid, cells = isometricGrid(cols=h2, rows=hw, step=s)
grid, _ = make_isometric_grid(cols=hw, rows=h2, step=s)
cells   = isometricCells(cols=16, rows=5, step=s)
lines   = [ls for ls in grid.geoms] # unpack the MultiLineString
print()
print(f'{hw=} {h2=} lines={len(lines)}')
lines.extend(cells)
svg.render('isogrid', lines)
