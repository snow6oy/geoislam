import unittest
import pprint
from shapely.geometry import LinearRing, MultiLineString
from share import SvgModel, Tessellate, Args, Isogrid
from six import SixStar
from eight import EightStar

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

  def test_g(self, render=None, shape=None, facing=None, numax=None):
    ''' walking eight star
    '''
    papsz, hw = self.cases[3]
    swd       = .5
    args      = [None, None, hw, swd]
    args.extend([a for a in [render, shape, facing, numax] if a is not None])
    #print(args)
    t        = Tessellate()
    star8    = EightStar(hw)
    svg      = SvgModel(None, hw=papsz, stroke_width=swd)
    eight    = Args(args) # apply defaults for missing args
    spn      = star8.draw(eight)
    img      = t.sizing(hw, paper_size=papsz)
    cells    = t.walk(hw, spn, img)
    svg.render(cells)
    svg.write(self.svgfile)

  def test_h(self): self.test_g(render='stroke')
  def test_i(self): self.test_g(render='fill', shape='octagon')
  def test_j(self): self.test_g(render='stroke', shape='octagon', facing='E')

  def test_k(self, render=None, shape=None, facing=None, io=None):
    ''' walking six star
    '''
    papsz, hw = self.cases[3]
    swd       = .5
    args      = [None, None, hw, swd]
    args.extend([a for a in [render, shape, facing, io] if a is not None])
    '''
    2 * step is needed because the isogrid hexagon spans two lattice intervals. 
    the double conversion is needed wherever the star 
    is intended to be placed on the grid
   
    star = SixStar(hw=2 * step)
    '''
    star6    = SixStar(hw * 2)
    svg      = SvgModel(None, hw=papsz, stroke_width=swd)
    six      = Args(args) # apply defaults for missing args
    block    = star6.draw(six)

    hxargs   = Args([None, None, hw, swd, 'stroke', 'hexagon', 'N', 'outer'])
    hexagon  = star6.draw(hxargs)
    #svg.render(hexagon, stroke='#f00')
    source_anchor = tuple(hexagon[0].coords[0])

    img, cols, rows = Isogrid.sizing(hw) # A4 default
    ig = Isogrid(cols, rows, hw, midpoint=(img.centroid.x, img.centroid.y))
    #print(cols, rows, hw, (img.centroid.x, img.centroid.y))
    gl = ig.gridLines()
    svg.render(gl, stroke='#0cf')
    cells = ig.walk(block, source_anchor)
    svg.render(cells)
    svg.write(self.svgfile)

  def test_l(self): self.test_k(render='stroke')
  def test_m(self): self.test_k(render='fill', shape='hexagon')
  def test_n(self): self.test_k(
    render='stroke', shape='hexagon', facing='N', io='outer'
  )

'''
the
end
'''
