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

  def isometricGrid2(
    self,
    cols: int = 8,
    rows: int = 8,
    step: float = 1.0,
    midpoint: tuple[float, float] = (0.0, 0.0),
) -> list[LineString]:
    mid_x, mid_y = midpoint

    print(f'{mid_x} {mid_y}')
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

  # TODO remove this version once the cell methods align with centred ver
  def isometricGrid(
    self, cols: int=8, rows: int=8, step: float=1.0
  )-> list[LineString]:
    lines     = []
    for i in range(cols + 1):
      x  = i * step
      lines.append(LineString([self.toIso(x, 0.0), self.toIso(x, rows * step)]))
  
    for j in range(rows + 1):
      y  = j * step
      lines.append(LineString([self.toIso(0.0, y), self.toIso(cols * step, y)]))

    return lines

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
