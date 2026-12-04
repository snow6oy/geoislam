import pprint
import unittest
from shapely.geometry import Point
from share import CompassPoints, LineHacker
#from eb200db import conf

class Test(unittest.TestCase):

  pp = pprint.PrettyPrinter(indent=2)

  def test_a(self):
    ''' shorter
        need to run this test first because test_b impacts outcome
    '''
    cp  = CompassPoints()
    n, e, s, w, ne, se, nw, sw, mid = cp.points(20, 1)[2:]
    lhk = LineHacker('NWSE', c1=(Point(nw), Point(se)))
    self.assertEqual('NWSE', lhk.target)
    len_before = lhk.svgdata()[0].length
    lhk.shorten('SWNE', c2=(Point(sw), Point(ne)))
    len_after = lhk.svgdata()[0].length
    self.assertTrue(len_before > len_after)


  def test_b(self):
    ''' make a line longer
    '''
    cp  = CompassPoints()
    n, e, s, w, ne, se, nw, sw, mid = cp.points(20, 1)[2:]
    lhk = LineHacker('MNW', c1=(Point(mid), Point(nw)))
    before = Point((10, 10))
    lhk.lengthen('SWSE', c2=(Point(sw), Point(se)))
    after = lhk.points['MNW'][1]
    #print(before, after)
    self.assertNotEqual(before, after)

  def test_c(self):
    ''' parse inputs return points and linestring
    '''
    cp  = CompassPoints()
    lhk = LineHacker('ab', c1=(Point([12, 5]), Point([38, 5])))
    #self.pp.pprint(lhk.points)
    n, e, s, w, ne, se, nw, sw, mid = cp.points(20, 1)[2:]
    l1, l2, p1, p2, p3, p4 = lhk.linestrings('swse', c2=(Point(sw), Point(ne)))
    self.assertTrue(l1.is_valid)
    self.assertTrue(l2.is_valid)
    self.assertEqual(12, p1.x)
    self.assertEqual(38, p2.x)
    self.assertEqual(1,  p3.x)
    self.assertEqual(19, p4.x)
    self.assertTrue('ab' in lhk.points)

  def test_d(self):
    coord_a = (Point(0, 0), Point(6, 6))
    coord_b = (Point(0, 6), Point(6, 0))
    lhk = LineHacker('A', c1=coord_a)
    lhk.points['B'] = coord_b
    ins = lhk.locate(('A', 'B'))
    self.assertEqual(3, ins.x)
    self.assertEqual(3, ins.y)
''' 
the
end
'''
