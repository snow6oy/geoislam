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

  def __init__(
    self,
    cols: int = 8,
    rows: int = 8,
    step: float = 1.0,
    midpoint: tuple[float, float] = (0.0, 0.0)
  ):
    self.cols = cols
    self.rows = rows
    self.step = step
    self.midpoint = midpoint

  def gridLines(self) -> list[LineString]:
    ''' generate lines to draw an isometric grid
    '''
    lines = []

    [lines.append(LineString([self.project(i, 0), self.project(i, self.rows)]))
      for i in range(self.cols + 1)
    ]

    [lines.append(LineString([self.project(0, j), self.project(self.cols, j)]))
      for j in range(self.rows + 1)
    ]
    return lines

  def allCells(self) -> list[LinearRing]:
    #c, r, s, mp = self.cols, self.rows, self.step, self.midpoint
    # Diamond cells useful for testing
    cells = [
      LinearRing([
        self.project(i, j,       ),
        self.project(i + 1, j,   ),
        self.project(i + 1, j + 1),
        self.project(i, j + 1,   )
      ])
      for i in range(self.cols)
      for j in range(self.rows)
    ]
    return cells

  def oneCell(self, col: int=0, row: int=0) -> list[LinearRing]:
    ''' one Diamond cell at given position
    '''
    cell = []
    one  = LinearRing([
      self.project(col, row,       ),
      self.project(col + 1, row,   ),
      self.project(col + 1, row + 1),
      self.project(col, row + 1,   )
    ])
    cell.append(one)
    return cell

  ''' private methods
  '''
  def project(self, col, row):
    x = (col - self.cols / 2) * self.step 
    y = (row - self.rows / 2) * self.step
    iso_x, iso_y = self.toIso(x, y)
    return iso_x + self.midpoint[0], iso_y + self.midpoint[1]

  def toIso(self, x: float, y: float, z: float = 0.0) -> tuple[float, float]:
    return ((x - y) * self.COS30, (x + y) * self.SIN30 + z)

'''
the
end
'''
