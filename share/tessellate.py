from shapely.geometry import LinearRing, Point, LineString
from shapely import transform

class Tessellate:
  ''' repeat a single block across a surface

    Tessellate (pronounced TESS-uh-layt) means to cover a surface 
    with repeating shapes that fit together with no gaps or overlaps
  '''
  def sizing(
    self, hw: int, paper_size: tuple[int, int]=(297, 210)
  ) -> LinearRing: 
    ''' default to A4
        use n-1 to define the number of cells on xy axis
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
    x, y, X, Y = osx, osy, osx + w, osy + h
    img = LinearRing(((x, y), (X, y), (X, Y), (x, Y)))
    #print(list(img.coords))
    return img

  def walk(self, step, block, img):
    ''' block s a collection of shapely things
        img has page dimensions :x y maxX maxY offset by margin
        used as a sizing rectangle. must not go over the edge!
    '''
    cells        = list()
    a, b, A, B   = [int(i) for i in img.bounds] # cannot use float in for
    #print(f'{a=} {b=} {A=} {B=}')
    for y in range(b, B, step):
      for x in range(a, A, step):
        for geom in block:  # linear rings and line strings
          clone     = transform(geom, lambda xy: xy + [x, y])
          X, Y, *zz = clone.bounds     
          cells.append(clone)
          #print(f"{X:2.0f} {Y:2.0f}, ", end='', flush=True)
      #print()
    return cells
'''
the
end
'''
