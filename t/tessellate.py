import unittest
import pprint
from shapely.geometry import LinearRing
from share import SvgModel, Tessellate
from six import SixStar
from share.isogrid import Isogrid

class Test(unittest.TestCase):

  pp      = pprint.PrettyPrinter(indent=2)
  VERBOSE = False

  def setUp(self):
    filename     = self.id().split('.')
    self.svgfile = f'{filename[1]}_{filename[3]}'

  def test_a(self):
    ''' testing sizing output
    '''
    t       = Tessellate()
    img     = t.sizing(12)   # using A4 default
    self.assertEqual((4, 3), list(img.coords)[0])

  def test_b(self):
    ''' visual test that makes a 4x3 grid
    '''
    hw  = 60
    svg = SvgModel(hw, hw=(297, 210))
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
    ig      = Isogrid()

    step = 5
    cols, rows = 10, 10
    psz  = cols * step, rows * step
    img  = t.sizing(step, paper_size=psz)   # override A4 default
    p    = img.centroid
    svg  = SvgModel(None, hw=psz, stroke_width=.1)
    lines = ig.isometricGrid2(
      cols=cols, rows=rows, step=step, midpoint=tuple([p.x, p.y])
    )
    svg.render(lines, stroke='#3495eb')
    svg.write(self.svgfile)

'''
the
end
'''
