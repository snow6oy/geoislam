import pprint
import unittest
from shapely.geometry import Point
from share import CompassPoints, LineHacker
from eb200db import conf

class Test(unittest.TestCase):

  pp = pprint.PrettyPrinter(indent=2)

  def setUp(self):
    self.lh  = LineHacker()
    self.cp  = CompassPoints()

  def test_a(self):
    ''' longer
    '''
    n, e, s, w, ne, se, nw, sw, mid = self.cp.points(20, 1)[2:]
    before = Point((10, 10))
    self.lh.longer('MNW', 'SWSE', Point(mid), Point(nw), Point(sw), Point(se))
    after = self.lh.svgdata()[0]
    self.assertNotEqual(before, after)

  def test_b(self):
    ''' shorter
    '''
    n, e, s, w, ne, se, nw, sw, mid = self.cp.points(20, 1)[2:]
    self.lh.shorter('NWSE', 'SWNE', Point(nw), Point(se), Point(sw), Point(ne))
    # TODO test what happen

  def test_c(self):
    ''' explode 
    '''
    K = 'A'
    inner = list('abdfhgec')
    for k in inner:
      K = k.upper()
      print(K, end=' ', flush=True)
      a, A, c1, c2 = self.lh.explode(K, inner)
      ''' lookup table - very handy. can pipe to /tmp/
      '''
      [print(f'{z}:{y}', end=(' '), flush=True) for y, z in enumerate(a)]
      print() 

''' 
the
end
'''
