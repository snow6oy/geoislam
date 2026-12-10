import unittest
import pprint
from shapely.geometry import LinearRing, LineString, MultiLineString
from share import SvgModel
#, Line, CompassPoints, LineHacker
from eight import EightStar

class Test(unittest.TestCase):

  VERBOSE = False
  pp = pprint.PrettyPrinter(indent=2)

  def setUp(self):
    filename     = self.id().split('.')
    self.svgfile = f'{filename[1]}_{filename[3]}'

  def test_a(self):
    ''' octagon for visual test of SvgModel.render
    '''
    ring1  = list()
    coords = tuple((
      (30, 10), (50, 10), (50, 10), (70, 30), (70, 30), 
      (70, 50), (70, 50), (50, 70), (50, 70), (30, 70), 
      (30, 70), (10, 50), (10, 50), (10, 30), (10, 30)
    ))
    ring1.append(LinearRing(coords))
    ring2  = list()
    coords = tuple((
      (35, 15), (55, 15), (55, 15), (75, 35), (75, 35), 
      (75, 55), (75, 55), (55, 75), (55, 75), (35, 75), 
      (35, 75), (15, 55), (15, 55), (15, 35), (15, 35)
    ))
    ring2.append(LinearRing(coords))
    svg    = SvgModel(100)
    svg.render(ring1, stroke='#f00')
    svg.render(ring2, stroke='#fc0')
    svg.write(self.svgfile)

'''
the
end
'''
