import math
from shapely.geometry import LineString, MultiLineString, Polygon, LinearRing
from share import SvgModel

class Isogrid:
  ''' an isometric grid is made of equilateral triangle
      with three sets of parallel lines 
      angles are 30°, 90°, and 150°
  '''
  COS30 = math.cos(math.radians(30))  # ~0.8660254
  SIN30 = math.sin(math.radians(30))  # 0.5

  def toIso(self, x: float, y: float, z: float = 0.0) -> tuple[float, float]:
    return ((x - y) * self.COS30, (x + y) * self.SIN30 + z)

  def isometricGrid3(
    self, cols: int = 8, rows: int = 8, step: float = 1.0
  ) -> list[LineString]:
    ''' align grid with page centre
    '''
    lines = list()
    x_min, x_max = -cols * step / 2, cols * step / 2
    y_min, y_max = -rows * step / 2, rows * step / 2
    print(f'{x_min=} {x_max=} {y_min=} {y_max=}')

    for i in range(cols + 1):
      x = (i - cols / 2) * step
      lines.append(LineString([self.toIso(x, y_min), self.toIso(x, y_max)]))

    for j in range(rows + 1):
      y = (j - rows / 2) * step
      lines.append(LineString([self.toIso(x_min, y), self.toIso(x_max, y)]))

    return lines

  def isometricGrid2(
    self, cols: int = 8, rows: int = 8, step: float = 1.0
  ) -> MultiLineString:
    ''' align grid with page centre
    '''
    lines     = []
    rows_step = rows * step
    half_rows = int(rows_step / 2) 
    x_start   = half_rows - rows_step 
    # Grid lines parallel to the y-axis (advancing along x)
    for i in range(half_rows, cols + half_rows):
      x  = i * step
      p1 = self.toIso(x, x_start)
      p2 = self.toIso(x, half_rows)
      lines.append(LineString([p1, p2]))

    cols_step = cols * step            #  6 * 1 =  6
    half_cols = int(cols_step / 2)     #  6 / 2 =  3
    y_start   = half_cols + cols_step  #  3 + 6 =  9
    j_start   = int(half_cols - cols_step)  #  3 - 6 = -3
    #print(f'{rows_step=} {half_rows=} {x_start=}')
    #print(f'{cols_step=} {half_cols=} {y_start=} {j_start=}')
    # Grid lines parallel to the x-axis (advancing along y)
    for j in range(j_start, half_cols):
      y  = j * step
      p1 = self.toIso(y_start, y)
      p2 = self.toIso(half_cols, y)
      lines.append(LineString([p1, p2]))
      #print(f'{y=} p2 {p2[0]:2.2f} {p2[1]:2.2f}')
      #print(f'{y=} {to_iso(cols * step, y)}')
    return MultiLineString(lines)

  def oneCell(
    self, cols: int = 0, rows: int = 0, step: float = 1.0
  ) -> list[Polygon]:
    ''' one Diamond cell at given position
    '''
    cell = []
    i, j = cols, rows
    one  = LinearRing([   # changed from Polygon for SvgModel
            self.toIso(i * step, j * step),
            self.toIso((i + 1) * step, j * step),
            self.toIso((i + 1) * step, (j + 1) * step),
            self.toIso(i * step, (j + 1) * step),
        ])
    cell.append(one)
    return cell

  def isometricGrid(
    self, cols: int=8, rows: int=8, step: float=1.0
  )-> MultiLineString:
    lines     = []
    for i in range(cols + 1):
      x  = i * step
      lines.append(LineString([self.toIso(x, 0.0), self.toIso(x, rows * step)]))
  
    for j in range(rows + 1):
      y  = j * step
      lines.append(LineString([self.toIso(0.0, y), self.toIso(cols * step, y)]))

    return MultiLineString(lines)

  def allCells(
    self, cols: int=8, rows: int=8, step: float=1.0
  ) -> list[Polygon]:
    # Diamond cells useful for hit-testing, shading, or polygon operations
    cells = [
      LinearRing([   # changed from Polygon for SvgModel
          self.toIso(i * step, j * step),
          self.toIso((i + 1) * step, j * step),
          self.toIso((i + 1) * step, (j + 1) * step),
          self.toIso(i * step, (j + 1) * step),
      ])
      for i in range(cols)
      for j in range(rows)
    ]

    return cells
'''
the
end
'''
