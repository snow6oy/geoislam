import unittest
import pprint
from shapely.geometry import LinearRing
from share import SvgModel
from share.isogrid import Isogrid
from six import SixStar

class Test(unittest.TestCase):

  pp      = pprint.PrettyPrinter(indent=2)
  VERBOSE = False

  def setUp(self):
    filename     = self.id().split('.')
    self.svgfile = f'{filename[1]}_{filename[3]}'
    self.ig      = Isogrid()

  def test_a(self):
    ''' check values from to_iso match expected
    '''
    expected = ((0, 3), (0, 9), (0, 3), (0, 9))
    ig = Isogrid()
    for i, coord in enumerate(((2, 2), (8, 8))):
      x, y = coord
      ic = ig.to_iso(x=x, y=y, z=1.0)
      self.assertEqual(ic, expected[i])

  def test_b(self, cols=8, rows=8, step=1.0):
    ''' isometric grid with even cols and rows
    '''
    hwc = cols * step
    hwr = rows * step
    svg = SvgModel(hwc, hw=(hwc, hwr), stroke_width=.2)
    #print(f'{hw=} {h2=} {s=}')
    grid = self.ig.isometricGrid(cols=cols, rows=rows, step=step)
    lines = [ls for ls in grid.geoms] # unpack the MultiLineString
    #print(f'{hw=} {h2=} lines={len(lines)}')
    svg.render(lines)
    svg.write(self.svgfile)

  def test_c(self): self.test_b(cols=12)

  def test_d(self):
    ''' same inputs as test_c but to a grid centred in cartesian plane
    '''
    svg   = SvgModel(12, hw=(12, 8), stroke_width=.2)
    grid  = self.ig.isometricGrid2(cols=12)
    lines = [ls for ls in grid.geoms] # unpack the MultiLineString
    svg.render(lines)
    svg.write(self.svgfile)

  def test_e(self):
    svg  = SvgModel(8, stroke_width=.2)
    grid = self.ig.isometricGrid()
    lines = [ls for ls in grid.geoms] # unpack the MultiLineString
    svg.render(lines)
    cell = self.ig.oneCell(cols=6, rows=4)
    svg.render(cell, stroke='#f00')
    svg.write(self.svgfile)

  def test_f(self):
    svg   = SvgModel(8, stroke_width=.2)
    grid  = self.ig.isometricGrid()
    lines = [ls for ls in grid.geoms] # unpack the MultiLineString
    svg.render(lines)
    cells = self.ig.allCells()
    svg.render(cells, stroke='#fc0')
    svg.write(self.svgfile)

  def test_g(self):
    ''' same inputs as test_c but to a grid centred in cartesian plane
    '''
    svg   = SvgModel(12, hw=(12, 8), stroke_width=.2)
    lines = self.ig.isometricGrid3(cols=12)
    svg.render(lines)
    svg.write(self.svgfile)
'''
the
end
'''

