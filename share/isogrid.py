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

  def gridLines(
    self,
    cols: int = 8,
    rows: int = 8,
    step: float = 1.0,
    midpoint: tuple[float, float] = (0.0, 0.0),
) -> list[LineString]:
    mid_x, mid_y = midpoint

    def project(x: float, y: float) -> tuple[float, float]:
      iso_x, iso_y = self.toIso(x, y)
      return iso_x + mid_x, iso_y + mid_y

    x_min, x_max = -cols * step / 2, cols * step / 2
    y_min, y_max = -rows * step / 2, rows * step / 2
    lines = []

    for i in range(cols + 1):
        x = x_min + i * step
        lines.append(LineString([project(x, y_min), project(x, y_max)]))

    for j in range(rows + 1):
        y = y_min + j * step
        lines.append(LineString([project(x_min, y), project(x_max, y)]))

    return lines

  def allCells(
    self, cols: int=8, rows: int=8, step: float=1.0,
    midpoint: tuple[float, float] = (0.0, 0.0)
  ) -> list[Polygon]:
    # Diamond cells useful for testing
    cells = [LinearRing([
      self.project(i * step, j * step, cols, rows, step, midpoint),
      self.project((i + 1) * step, j * step, cols, rows, step, midpoint),
      self.project((i + 1) * step, (j + 1) * step, cols, rows, step, midpoint),
      self.project(i * step, (j + 1) * step, cols, rows, step, midpoint),
      ])
      for i in range(cols)
      for j in range(rows)
    ]

    return cells

  def oneCell(
    self, 
    col: int=0, 
    row: int=0, 
    cols: int=8,
    rows: int=8,
    step: float = 1.0,
    midpoint: tuple[float, float] = (0.0, 0.0)
  ) -> list[Polygon]:
    ''' one Diamond cell at given position
    '''
    cell = []
    cs, rs, c1, r1 = col * step, row * step, col + 1, row + 1
    one  = LinearRing([
      self.project(cs, rs, cols, rows, step, midpoint),
      self.project(c1 * step, rs, cols, rows, step, midpoint),
      self.project(c1 * step, r1 * step, cols, rows, step, midpoint),
      self.project(cs, r1 * step, cols, rows, step, midpoint)
    ])
    cell.append(one)
    return cell

  ''' private methods
  '''
  def project(self, col, row, cols, rows, step, midpoint):
    x = (col - cols / 2) * step 
    y = (row - rows / 2) * step
    iso_x, iso_y = self.toIso(x, y)
    return iso_x + midpoint[0], iso_y + midpoint[1]

  def toIso(self, x: float, y: float, z: float = 0.0) -> tuple[float, float]:
    return ((x - y) * self.COS30, (x + y) * self.SIN30 + z)

'''
the
end
'''
