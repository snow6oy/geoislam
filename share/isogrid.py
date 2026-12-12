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
    self, cols: int = 8, rows: int = 8, step: float = 1.0, midpoint: tuple = ()
  ) -> list[LineString]:
    lines = list()
    x_mp, y_mp   = midpoint
    x_min, x_max = x_mp + (-cols * step / 2), x_mp + (cols * step / 2)
    y_min, y_max = y_mp + (-rows * step / 2), y_mp + (rows * step / 2)

    for i in range(cols + 1):
      x = x_mp + (i - cols / 2 * step)
      print(f'{x=} {x_mp=} {x_min=} {x_max=}')
      lines.append(LineString([self.toIso(x, y_min), self.toIso(x, y_max)]))

    print()
    for j in range(rows + 1):
      y = y_mp + (j - rows / 2 * step)
      print(f'{y=} {y_mp=} {y_min=} {y_max=}')
      lines.append(LineString([self.toIso(x_min, y), self.toIso(x_max, y)]))

    return lines

  def isometricGrid2(
    self, cols: int = 8, rows: int = 8, step: float = 1.0, midpoint: tuple = ()
  ) -> list[LineString]:
    ''' align grid with page centre
    '''
    lines = list()
    x_min, x_max = -cols * step / 2, cols * step / 2
    y_min, y_max = -rows * step / 2, rows * step / 2
    #print(f'{x_min=} {x_max=} {y_min=} {y_max=}')

    for i in range(cols + 1):
      x = (i - cols / 2) * step
      lines.append(LineString([self.toIso(x, y_min), self.toIso(x, y_max)]))

    for j in range(rows + 1):
      y = (j - rows / 2) * step
      lines.append(LineString([self.toIso(x_min, y), self.toIso(x_max, y)]))

    return lines

  # TODO remove this version on e fully tested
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
