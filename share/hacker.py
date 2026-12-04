import pprint
from itertools import combinations
from shapely.geometry import Point, LineString, LinearRing
from shapely.affinity import rotate

class LineHacker:
  ''' line string store and transformer

      INPUTS
      inner and outer points from shape
      box coords from share.compass

      TRANSFORMER
      make a line longer() or shorter() or locate() an intersection
      required args: target, control
      optional args: start/end line points for above
      if no points given, then transform self 
      use target and control references to self to fetch points
      when points are given, use them to create/update self entries

      self points is a dict of coordinates k: p1, p2
      points are stored in shapely format

      OUPUT
      svgdata()
      ouput format is a list of entries as shapely linestrings
  '''
  pp  = pprint.PrettyPrinter(indent=2)
  points = dict()

  def __init__(self, target, c1=None):
    self.target                = target
    if c1: self.points[target] = c1

  # inputs example: target, control, p1, p2, p3, p4
  def lengthen(self, control, **kwargs):
    ''' given four points double the length of target line
        and find where it touches control line
        create a new line that fills the gap

                * p3
                |
        *---*===* p5
        p2  p1  |
                * p4

    print(f'{len(args)=} {args}')
    print(f'{ln1} {ln2}')
    '''
    ln1, ln2, p1, p2, p3, p4 = self.linestrings(control, **kwargs)
    ln1r = rotate(ln1, 180, origin=p1)
    p5   = ln1r.intersection(ln2)
    if p2.is_empty or p5.is_empty:
      raise ValueError(f'''no intersect: 
origin {p1}
{self.target} {ln1r=} 
{control} {ln2=}''')
    else:
      target = self.target
      self.points[target] = (p2, p5)

  #def shorter(self, p1, p2, reverse=False):
  def shorten(self, control, **kwargs):
    ''' split a line where it intersects the other
    '''
    l1, l2, *points = self.linestrings(control, **kwargs)
    #self.pp.pprint(l2)
    p2 = l1.intersection(l2, grid_size=1)
    if p2.is_empty:
      raise ValueError(f'''no intersect: 
{l1=} 
{l2=}''')
    else:
      target = self.target
      coord  = list(l1.coords)[1]
      p1     = Point(coord)
      self.points[target] = (p1, p2)

  # TODO refactor for re-use 
  def locate(self, k1, k2):
    ''' locate points from two key refs (k1, k2)
        generate linestrings and find where they intersect
        return the intersecting point
    '''
    l1 = LineString(self.points[k1])
    l2 = LineString(self.points[k2])
    p  = l1.intersection(l2, grid_size=1)
    return p

  def svgdata(self):
    ''' package object content for SvgModel.render()
    '''
    svgdata = list()
    for p in self.points:
      svgdata.append(LineString((self.points[p]))) 
      #self.pp.pprint(f'{p} {self.points[p]}')
    return svgdata

  def linestrings(self, control, target=None, c1=None, c2=None):
    ''' create linestrings from input or self
    '''
    if target is None: target = self.target
    if c2:
      p1, p2 = self.points[target]
      p3, p4 = c2
    elif c1 and c2:
      p1, p2 = c1
      p3, p4 = c2
      #print(p1, p2, p3, p4)
    elif target in self.points and control in self.points:
      p1, p2 = self.points[target]
      p3, p4 = self.points[control]
    elif target in self.points: 
      raise TypeError(f'{target} ok {control} not found')
    elif control in self.points: 
      raise TypeError(f'{control} ok {target} not found')
    else:
      raise TypeError(f'no {target} or {control} found')
    ln1 = LineString((p1, p2))
    ln2 = LineString((p3, p4))
    return ln1, ln2, p1, p2, p3, p4
'''
the
end
'''
