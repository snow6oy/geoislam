import math
from math import cos, radians, sin # for sizing
from shapely.geometry import LineString, MultiLineString, Polygon, LinearRing
from shapely import transform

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

  def walk(self, block):
    ''' block s a collection of shapely things
    '''
    cells = list()

    #source_anchor = self.project(0, 0)
    #print(f'{self.cols=} {self.rows=} {self.step=} {self.midpoint=}')
    for geom in block: 
      src_x, src_y = list(geom.coords)[0]
      #print(geom.centroid)
      source_anchor = (src_x, src_y) # block.coords[0]
      #source_anchor = (geom.centroid.x, geom.centroid.y) # block.coords[0]
      for x in range(self.cols):
        for y in range(self.rows):
          if (x + y) % 3 != 0: continue
          #print(x, y, end=' ', flush=True)
          target_anchor = self.project(x, y)
          offset = (
            target_anchor[0] - source_anchor[0],
            target_anchor[1] - source_anchor[1],
          )
          clone = transform(geom, lambda xy: xy + offset)
          cells.append(clone)
        #print()
    return cells

  @staticmethod
  def sizing(
    step: int, paper_size: tuple[int, int]=(297, 210)
  ) -> tuple[LinearRing, int, int]: 
    ''' search for the parameters needed to make an isogrid
    '''
    paper_w, paper_h = paper_size
    c30, s30 = cos(radians(30)), sin(radians(30))

    candidates = []
    for cols in range(4, 51):
      for rows in range(4, 51):
        width = c30 * (cols + rows) * step
        height = s30 * (cols + rows) * step
        if width <= paper_w and height <= paper_h:
          candidates.append((cols, rows, width, height))

    if not candidates:
      raise ValueError("No grid with cols and rows between 4 and 50 fits")

    cols, rows, width, height = max(
      candidates,
      key=lambda item: (item[0] * item[1], item[0])
    )

    x0 = (paper_w - width) / 2
    y0 = (paper_h - height) / 2
    img = LinearRing([
      (x0, y0), (x0 + width, y0),
      (x0 + width, y0 + height), (x0, y0 + height)
    ])
    return img, cols, rows

  ''' useful for testing
  '''
  def diamonds(self) -> list[LinearRing]:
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

  def hexagon(self, col: int=0, row: int=0) -> LinearRing:
    ''' one hexagon at given position
    '''
    #print(col, row, self.cols, self.rows, self.step, self.project(col, row))
    hxgn = LinearRing([
      self.project(col, row,       ),
      self.project(col + 1, row,   ),
      self.project(col + 2, row + 1),
      self.project(col + 2, row + 2),
      self.project(col + 1, row + 2),
      self.project(col, row + 1)
    ])
    return hxgn

  def hexagonAll(self):
    ''' walk the grids with hexagons made here
    '''
    cells = list()
    #print(f'{self.cols=} {self.rows=} {self.step=} {self.midpoint}')
    for x in range(self.cols):
      for y in range(self.rows):
        if (x + y) % 3: continue
        #print(x, y, end=' ', flush=True)
        cells.append(self.hexagon(col=x, row=y))
      #print()
    return cells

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
