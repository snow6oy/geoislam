import unittest
import pprint
from shapely.geometry import LinearRing, MultiLineString
from share.isogrid import Isogrid
from share import SvgModel
from six import SixStar

class Test(unittest.TestCase):

  pp      = pprint.PrettyPrinter(indent=2)
  VERBOSE = False

  def setUp(self):
    filename     = self.id().split('.')
    self.svgfile = f'{filename[1]}_{filename[3]}'
    self.cases   = [
      ((50, 50), 5), ((297, 210), 12), ((420, 594), 60), ((297, 210), 36)
    ]

  def test_a(self):
    ''' check values from Isogrid.toIso match expected
    '''
    expected = ((0, 3), (0, 9), (0, 3), (0, 9))
    ig = Isogrid()
    for i, coord in enumerate(((2, 2), (8, 8))):
      x, y = coord
      ic = ig.toIso(x=x, y=y, z=1.0)
      self.assertEqual(ic, expected[i])

  def test_b(self):
    ''' isometric grid, centred in iso projection with default inputs
    '''
    ig    = Isogrid()
    svg   = SvgModel(8, hw=(8, 8), stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines)
    svg.write(self.svgfile)

  def test_c(self):
    ''' one cell
    '''
    ig    = Isogrid(midpoint=(4, 4))
    svg   = SvgModel(8, stroke_width=.2)
    #lines = self.ig.isometricGrid()
    lines = ig.gridLines()
    svg.render(lines)
    cell  = ig.hexagon(col=6, row=4)
    svg.render([cell], stroke='#f00')
    cell  = ig.hexagon(col=4, row=6)
    svg.render([cell], stroke='#00f')
    svg.write(self.svgfile)

  def test_d(self):
    ''' all diamonds on grid
    '''
    ig    = Isogrid(midpoint=(4, 4))
    svg   = SvgModel(8, stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines)
    cells = ig.diamonds()
    svg.render(cells, stroke='#fc0')
    svg.write(self.svgfile)

  def test_e(self, paper_size=(8, 8), step=1.0):
    ''' for the isogrid to centred in the viewbox
        use sizing
    '''
    expected = {
      't.isogrid.Test.test_e': [5, 4, (4.0, 4.0)],
      't.isogrid.Test.test_f': [7, 7, (74.0, 105.0)],
      't.isogrid.Test.test_g': [4, 4, (210, 297.0)],
      't.isogrid.Test.test_h': [19, 19, (150.0, 150.0)]
    }
    ig = Isogrid()
    img, cols, rows = ig.sizing(step, paper_size)
    midpoint        = (img.centroid.x, img.centroid.y)

    e = expected[self.id()]
    '''
    print(self.id())
    print(f'{cols=} {rows=} {midpoint=}')
    print(f'{e[0]} {e[1]} {e[2]}')
    '''
    self.assertEqual(e[0], cols)
    self.assertEqual(e[1], rows)
    self.assertAlmostEqual(e[2][0], midpoint[0])
    self.assertAlmostEqual(e[2][1], midpoint[1])

  def test_f(self): self.test_e(step=12, paper_size=(148, 210)) # A5
  def test_g(self): self.test_e(step=60, paper_size=(420, 594)) # A2
  def test_h(self): self.test_e(step=9,  paper_size=(300, 300))

  def test_i(self):
    ''' projections
    '''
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

  def test_j(self):
    ''' walk all the tests hexagons made by Isogrid

      cols and rows that hexagons walk 8,8,1 sizing
      (0, 0),                         # 0
      (0, 3), (1, 2), (2, 1), (3, 0), # 3
      (4, 2), (3, 3), (2, 4),         # 6
      (3, 6), (4, 5), (5, 4), (6, 3), # 9
      (6, 6)                          # 12
    '''
    paper_size       = (50, 50)
    midpoint         = (25.0, 25.0)

    ig    = Isogrid(cols=6, rows=5, step=5, midpoint=(25.0, 25.0))
    svg   = SvgModel(None, hw=paper_size, stroke_width=.2)
    lines = ig.gridLines()
    svg.render(lines, stroke='#0cf')
    cells = ig.hexagonAll()
    svg.render(cells, stroke='#f00')
    svg.write(self.svgfile)

  def test_k(self,  case=0):
    ''' walk the cases
    '''
    ig = Isogrid()
    paper_size, step = self.cases[case]
    ''' get sizing output then generate an isogrid
    '''
    img, cols, rows = ig.sizing(step, paper_size)
    midpoint        = (img.centroid.x, img.centroid.y)
    #print(img.geom_type, cols, rows, step, p)
    # avoid circular dependency of Isogrid.sizing
    ig    = Isogrid(cols, rows, step, midpoint=midpoint)
    svg   = SvgModel(None, hw=paper_size, stroke_width=.5)
    svg.render([img])
    gl    = ig.gridLines()
    svg.render(gl, stroke='#0cf')
    hexagon = ig.hexagon()
    #self.pp.pprint(list(hexagon.coords))
    cells = ig.walk(hexagon)
    svg.render(cells, stroke='#f00')
    svg.write(self.svgfile)

  def test_l(self): self.test_k(case=1)
  def test_m(self): self.test_k(case=2)
  def test_n(self): self.test_k(case=3)

  def test_o(self):
    ''' tests to verify that grids made by Isogrid
        fit in the cartesian space defined by viewbox
        written with help from copilot

    '''
    ig = Isogrid()
    paper_size, step = self.cases[0]
    img, cols, rows  = ig.sizing(step, paper_size=paper_size)
    midpoint         = (img.centroid.x, img.centroid.y)
    #print(img.geom_type, cols, rows, step, midpoint)
    ig    = Isogrid(cols=cols, rows=rows, step=step, midpoint=midpoint)
    lines = ig.gridLines()

    ix0, iy0, ix1, iy1 = img.bounds
    gx0, gy0, gx1, gy1 = MultiLineString(lines).bounds
    
    self.assertAlmostEqual((gx0 + gx1) / 2, (ix0 + ix1) / 2)
    self.assertAlmostEqual((gy0 + gy1) / 2, (iy0 + iy1) / 2)
    self.assertGreaterEqual(gx0, ix0)
    self.assertGreaterEqual(gy0, iy0)
    self.assertLessEqual(gx1, ix1)
    self.assertLessEqual(gy1, iy1)

  def test_z(self):
    ''' dev paused until walk is ready
    '''
    hw      = 36
    star6   = SixStar(hw)
    triangl = star6.fromCircle(facing='N')
    t1, t2  = star6.twoTriangles(triangl)
    hxp     = star6.hexagonPoints(t1, t2, pos='outer')
    hexagon = star6.hexagon(hxp, pos='outer', facing='N')
    # TODO pass hexagon to walk()
'''
the
end
'''
