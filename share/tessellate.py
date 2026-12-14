''' repeat a single block across a surface

    Tessellate (pronounced TESS-uh-layt) means to cover a surface 
    with repeating shapes that fit together with no gaps or overlaps
'''
from math import cos, radians, sin
from shapely.geometry import LinearRing, Point, LineString
from shapely import transform

class Tessellate:

  def sizing(
    self, hw: int, paper_size: tuple[int, int]=(297, 210)
  ) -> LinearRing: 
    ''' default to A4
    '''
    x, y  = 0, 0
    X, Y  = paper_size
    paper = LinearRing(((x, y), (X, y), (X, Y), (x, Y)))
    ''' use n-1 to define the number of cells on xy axis
    '''
    cnumx = round(paper_size[0] / hw) - 1
    cnumy = round(paper_size[1] / hw) - 1
    ''' calculate the image size
    '''
    h = cnumy * hw
    w = cnumx * hw
    ''' offsets to centre image on paper
        rounded because walk cannot use floats
    '''
    osy = round((paper_size[1] - h) / 2)
    osx = round((paper_size[0] - w) / 2)
    #print(f'{cnumx=} {w=} {osx=} {cnumy=} {h=} {osy=}')
    x1, y1, X1, Y1 = osx, osy, osx + w, osy + h
    img = LinearRing(((x1, y1), (X1, y1), (X1, Y1), (x1, Y1)))
    #print(list(img.coords))
    return img


  def sizingIso(
    self, step: int, paper_size: tuple[int, int]=(297, 210)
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

  def walk(self, hw, block, img):
    ''' block s a collection of shapely things
        img has page dimensions :x y maxX maxY offset by margin
    '''
    cells        = list()
    a, b, A, B   = [int(i) for i in img.bounds] # cannot ue float in for
    #print(f'{a=} {b=} {A=} {B=}')
    for y in range(b, B, hw):
      for x in range(a, A, hw):
        for p in block:  # loop the polygons
          clone     = transform(p, lambda xy: xy + [x, y])
          X, Y, *zz = clone.bounds     # check if we went over the edge
          cells.append(clone)
          #print(f"{X:2.0f} {Y:2.0f}, ", end='', flush=True)
      #print()
    return cells

  ''' work in progress
  '''
  def cropper(cell, img):
    ''' get a Multipoint and make a smaller box
    '''
    w, n, e, s = img.bounds
    x, y, X, Y = cell.bounds
    print(f'{w=} {n=} {e=} {s=}')
    N = LineString(((w, n), (e, n)))
    W = LineString(((w, n), (w, s)))
    p1 = cell.intersection(N, grid_size=None)
    p2 = cell.intersection(W, grid_size=None)

    if p1.geom_type == 'Point' and p2.geom_type == 'Point':
      r = LinearRing((Point(w, n), p1, Point(X, Y), p2))
    else: 
      raise NotImplementedError(f'cannot crop {p1} {p2}')
    return r

  ''' will be replaced with isogrid.py
  '''
  def walkIso(self, hw, block, img):
    ''' block s a collection of shapely things
        img has page dimensions :x y maxX maxY offset by margin
    '''
    cells        = list()
    a, b, A, B   = [int(i) for i in img.bounds] # cannot ue float in for
    ha2          = int(a + hw / 2)
    hb2          = int(b + hw / 2)
    A2           = int(A - ha2)
    h2           = int(hw + hw / 2)
    print(f'{hw=} {ha2=} {hb2=} {a=} {b=} {A=} {B=}')
    for y in range(b, B, h2):
      for x in range(a, A, hw):
        for lr in block:  
          clone     = transform(lr, lambda xy: xy + [x, y])
          X, Y, *zz = clone.bounds
          cells.append(clone)
          print(f"{X:3.0f} {Y:3.0f}", end='|', flush=True)
      print()
      ''' iso needs a half step
      '''
      for x2 in range(ha2, A2, hw):
        y2 = int(y + hb2)
        if y2 >= B: continue
        for lr in block:  
          clone     = transform(lr, lambda xy: xy + [x2, y2])
          X, Y, *zz = clone.bounds
          cells.append(clone)
          print(f"{X:3.0f} {Y:3.0f}", end='|', flush=True)
        #print(f'{x2:3.0f} {y2:3.0f}', end='|', flush=True)
      print()
      print('-'*80)
    return cells

'''
the
end
'''
