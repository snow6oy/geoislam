import unittest
import pprint
from shapely.geometry import LinearRing, MultiLineString
from share import SvgModel, Tessellate
from six import SixStar
from share.isogrid import Isogrid

class Test(unittest.TestCase):

  pp      = pprint.PrettyPrinter(indent=2)
  VERBOSE = False

  def setUp(self):
    filename     = self.id().split('.')
    self.svgfile = f'{filename[1]}_{filename[3]}'
    self.cases   = list() # to share between cartesian and iso grids
    for entry in [(50, 50, 5), (297, 210, 12), (420, 594, 60), (297, 210, 36)]:
      d = dict(zip(['xmm', 'ymm', 'step'], entry))
      self.cases.append(d)

  # TODO expand to cover test cases
  def test_a(self):
    ''' testing sizing output
    '''
    t       = Tessellate()
    img     = t.sizing(12)   # using A4 default
    self.assertEqual((4, 3), list(img.coords)[0])

  def test_b(self):
    ''' visual test that makes a 4x3 grid
    '''
    case = self.cases[3]
    hw   = case['step']
    svg = SvgModel(hw, hw=(case['xmm'], case['ymm']))
    t       = Tessellate()
    svgdata = list()
    img     = t.sizing(hw)
    x, y, X, Y = 0, 0, hw, hw
    w = X - x
    h = Y - y
    block = [
      LinearRing(((x, y), (x, w), (w, h), (h, y)))
    ]
    cells = t.walk(hw, block, img)
    #self.pp.pprint(cells)
    svgdata.extend(cells)
    svg.render(svgdata)
    svg.write(self.svgfile)

'''
the
end
'''
