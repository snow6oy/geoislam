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
    self.cases   = [
      ((50, 50), 5), ((297, 210), 12), ((420, 594), 60), ((297, 210), 36),
      ((130, 145), 50)
    ]

  # TODO expand to cover test cases
  def test_b(self, case=0):
    ''' testing sizing output
    '''
    expected = {
      't.tessellate.Test.test_b': (4, 2),
      't.tessellate.Test.test_c': (4, 3),
      't.tessellate.Test.test_d': (28, 15),
      't.tessellate.Test.test_e': (22, 15)
    }
    paper_size, step = self.cases[case]
    t       = Tessellate()
    img     = t.sizing(step)   # 12 using A4 default
    #print(self.id(), list(img.coords[0]))
    self.assertEqual(expected[self.id()], list(img.coords)[0])

  def test_c(self): self.test_b(case=1)
  def test_d(self): self.test_b(case=2)
  def test_e(self): self.test_b(case=3)

  def test_a(self, case=3):
    ''' visual test that makes a 4x3 grid
    '''
    paper_size, step = self.cases[case]
    svg = SvgModel(None, hw=paper_size)
    t   = Tessellate()
    svgdata = list()
    img     = t.sizing(hw=step, paper_size=paper_size)
    print(img)
    x, y, X, Y = 0, 0, step, step
    w = X - x
    h = Y - y
    block = [
      LinearRing(((x, y), (x, w), (w, h), (h, y)))
    ]
    cells = t.walk(step, block, img)
    #self.pp.pprint(cells)
    svgdata.extend(cells)
    svg.render(svgdata)
    svg.write(self.svgfile)

  def test_f(self): self.test_a(case=4)

'''
the
end
'''
