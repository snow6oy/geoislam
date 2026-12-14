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
      d = dict(zip(['cols', 'rows', 'step'], entry))
      self.cases.append(d)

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
    svg = SvgModel(hw, hw=(case['cols'], case['rows']))
    t       = Tessellate()
    svgdata = list()
    block   = list()
    img     = t.sizing(hw)
    x, y, X, Y = 0, 0, hw, hw
    w = X - x
    h = Y - y
    r = LinearRing(((x, y), (x, w), (w, h), (h, y)))
    block.append(r)
    cells = t.walk(hw, block, img)
    #self.pp.pprint(cells)
    svgdata.extend(cells)
    svg.render(svgdata)
    svg.write(self.svgfile)

  def test_c(self):
    ''' work paused as  walkIso is broken ...
    '''
    hw = 12
    star6   = SixStar(hw)
    triangl = star6.fromCircle(facing='N')
    t1, t2  = star6.twoTriangles(triangl)
    hxp     = star6.hexagonPoints(t1, t2, pos='outer')
    hexagon = star6.hexagon(hxp, pos='outer', facing='N')
    #self.pp.pprint(hexagon)
    # TODO send hexagon to Tessellate

  def test_d(self):
    ''' sizing output generates an isogrid
    '''
    t       = Tessellate()

    step = 5
    cols, rows = 10, 10
    psz  = cols * step, rows * step
    img  = t.sizing(step, paper_size=psz)   # override A4 default
    p    = img.centroid

    ig   = Isogrid(
      cols=cols, rows=rows, step=step, midpoint=tuple([p.x, p.y])
    )
    svg  = SvgModel(None, hw=psz, stroke_width=.1)
    lines = ig.gridLines()
    svg.render(lines, stroke='#3495eb')
    svg.write(self.svgfile)

  def test_e(self):
    ''' tests to verify that grids made by Isogrid
        fit in the cartesian space defined by viewbox
        written by copilot
    '''
    t          = Tessellate()
    step       = 5
    cols, rows = 5, 5
    psz        = (50, 50) 
    img        = t.sizing(step, paper_size=psz)
    midpoint   = (img.centroid.x, img.centroid.y)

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

    svg  = SvgModel(None, hw=psz, stroke_width=.1)
    svg.render(lines, stroke='#3495eb')
    svg.write(self.svgfile)

  ''' take a range of outputs from Tessellate.sizingIso()
      and pass them as cols, rows for isogrid
      visually check the cells fit inside the sizing recentangle
  '''
  def test_f(self):
    t = Tessellate()
    for casenum, case in enumerate(self.cases):
      xmm, ymm, step  = case.values()
      img, cols, rows = t.sizingIso(step, paper_size=(xmm, ymm))
      svg             = SvgModel(None, hw=(xmm, ymm))
      midpoint        = (xmm / 2, ymm / 2)
      ig              = Isogrid(cols, rows, step, midpoint)
      gl              = ig.gridLines()
      svg.render(gl)
      svg.render([img], stroke='#0cf')
      svg.write(f'{self.svgfile}_{casenum}')
      #print(f'{ig.cols=} {ig.rows=} {ig.step=}')

'''
the
end
'''
