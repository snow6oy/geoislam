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

  def test_a(self):
    ''' check values from to_iso match expected
    '''
    expected = ((0, 3), (0, 9), (0, 3), (0, 9))
    ig = Isogrid()
    for i, coord in enumerate(((2, 2), (8, 8))):
      x, y = coord
      ic = ig.toIso(x=x, y=y, z=1.0)
      self.assertEqual(ic, expected[i])

  def test_b(self):
    ''' isometric grid, centred in iso project with default inputs
    '''
    ig    = Isogrid()
    svg   = SvgModel(8, hw=(8, 8), stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines)
    svg.write(self.svgfile)

  # TODO fix offset once grid is centred
  def test_c(self):
    ''' one cell
    '''
    ig    = Isogrid(midpoint=(4, 4))
    svg   = SvgModel(8, stroke_width=.2)
    #lines = self.ig.isometricGrid()
    lines = ig.gridLines()
    svg.render(lines)
    cell  = ig.oneCell(col=6, row=4)
    svg.render(cell, stroke='#f00')
    cell  = ig.oneCell(col=4, row=6)
    svg.render(cell, stroke='#00f')
    svg.write(self.svgfile)

  def test_d(self):
    ''' all cells
    '''
    ig    = Isogrid(midpoint=(4, 4))
    svg   = SvgModel(8, stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines)
    cells = ig.allCells()
    svg.render(cells, stroke='#fc0')
    svg.write(self.svgfile)

  ''' tests for the project isogrid to centred in the viewbox
  '''
  def test_e(self, cols=8, rows=8, step=1.0, midpoint=(0, 0)):
    ''' same inputs as test_c but to a grid centred in cartesian plane
    '''
    ig  = Isogrid(cols=cols, rows=rows, step=step, midpoint=midpoint)
    hwc = cols * step
    hwr = rows * step
    svg = SvgModel(hwc, hw=(hwc, hwr), stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines)
    svg.write(self.svgfile)

  def test_f(self): self.test_e(cols=12, midpoint=(6, 4))
  def test_g(self): self.test_e(cols=12, step=5.0)
  def test_h(self): self.test_e(midpoint=(4, 4))

  def test_i(self):
    ig = Isogrid()
    points = [
      ig.project(col=i, row=0)
      for i in range(8)
    ]
    [ self.assertAlmostEqual(points[j][1], y) 
      for j, y in enumerate([
        -4, -3.5, -3.0, -2.5, -2, -1.5, -1, -0.5
      ])
    ]

'''
the
end
'''
