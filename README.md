# geoislam
Islamic geometry for pen plotters

## Motivation
Recurrink (see other repository) generates SVG for plotters based on config.
Instead of extending recurrink, geoislam is a clean break. New code to plot islamic geometry. The main difference is that designs are scripted rather than configured. The scope is:

1. generate circles and polygons
2. decompose into smaller shapes wherever they intersect
3. meander each shape
4. compose shapes into an SVG block

Once imported into Inkscape
1. add color and tesselate 

## Software design

![](images/diagram.svg)

## Inkscape tricks

### Group and colorise
> Plotter needs one layer per colour  

- Right click selected object
- Choose `Select Same` > `Stroke Colour`
- Move selected objects to the Layer for that colour

### Crop
> Tesselated isometric grids overhang border

- Overlay a rectangle to divide what is to be kept and discarded
- Select both the object to be cropped and the rectangle
- Choose `Path` > `Intersection`  
Only vectors inside the rectangle remain

### Stroke Width
> Stroke widths are set a .5 or 1mm but Inkscape renders them
without any gaps, making it impossible to see the meander lines.

`SixStar.__init__` will set gap at .1mm less than stroke width.
 but sometimes Inkscape will ignore us :sob:.
To overcome this manually set stroke width to an even lower value, e.g. 1mm becomes .7mm.

## Runtime
Neither sesenta or this project have successful shapely installs.
Instead, start the `code/recurrink virtual env` and `cd ../geoislam`

## HOWTO

### Meander with different pen widths
Meander has a default two axis method for drawing petals. Six and Eight shapes also have three and four axis methods. Pen widths can be either fineliner (0.5mm) or standard (1mm).Only the two axis method supports fineliners. 

![](images/sixstar.svg)  
__Six Star Petals__

![](images/octagon_grid.svg)  
__Eight Star Octagon__


All tests run with 60mm Height and Width.

The scale hack in SvgModel has been disabled.

### Generate inner or outer shape
Both stars are constructed from hex/oct shapes. Use the pos arg to control which position is generated. For example
```
star8.octagonPoints(polygn, pos='outer')
```
![](images/io.svg)


### Build SVG files with make
Each SVG file is a target. There is one target per option, e.g. `sixpf2.svg`. The are no dependencies, all the SVGs are re-built. Filter as follows:
```
make sixpf2   # petals filled using 2 axis meander
make six      # all SVGs derived from six point star
make all      # everything  
```
The make commands call the PY files with the options to make the target. Global vars are height width (hw) and stroke width (swd). These need to be set in the Makefile.

### Create a composite block
To avoid repetitive work in Inkscape, write a custom script to compose a repeatable block. 

![](images/ericBroug203a.png)
![](images/ericBroug203b.png)
![](images/ericBroug203.jpg)
_custom script should create a block like above_

The script uses the shapes defined in the Python classes.
Shapes can be created either by the Makefile recipes, or with custom code.
Inputs to `.fromCircle()` include a centre point so shapes can be offset
With shapely.intersect shapes that overhang the cell boundary can be cropped.

### Replicate a star petal
Instead of duplicating code use an algorithm with a template to generate a star petal. Check the star classes (six and eight) for their `explode` function.

### Add border to a meandered shape

White borders like this need gaps between filled shapes. 

![](images/alhambra.jpg)

Meander accepts `gap` and `stroke width` inputs to control how a linear ring is filled.
Border is a new function that uses shapely scale to add padding.
```
linear_ring = Line.border(linear_ring, factor=.80)
```

## TODO

1. write unit tests and release share/tesselate v1 (cartesian only)
2. refactor SVG to improve render for Groups and Styles
3. develop isogrid.py into share/tesselate v2

### Size, crop and walk

__Sizing__ takes the height, width of a block and the paper size as inputs.
It calculates the margin, ensuring that the image is centred and reduces the need for cropping. As sizing works on the bounding box, irregular polygons will still need to be cropped.

__Cropping__ compares the shape boundary and image edge, once tesselated. It uses shapely intersection to remove any area that overhangs the edge.
Shapes are cropped to avoid overhanging the intermediate edges.  
OPTONS
1. crop entire block
2. crop shape in block, e.g. petal
3. crop linestring in meandered shape
4. crop linearring BEFORE meander and then meander cropped ring

__Walking__ receives all the objects that compose a bounding box as a template. It copies the template to all the positions permitted by the image size, cropping as necessary. Walking can position objects against either isometric and normal grids.  
OPTIONS
1. start from top left (x=0 y=0) and tesselates until bottom right (max_x, max_y). 
2. start from centre and rotate clockwise from 12 position.
Stop when boundary is within tesselated shapes collection

### Isometric grids
Geomislam needs to use isometric grids. For example. eb202 has a block that is hexagonal. 
1. Sizing a grid for walk with cols and rows. 
How to determine the cols/rows from paper size. E.g. how many cols/rows for A4 ?
2. Cropping. The ISO grid is a diamond, but IMG from Sizing is a rectangle. 
Use transform to re-position the diamon so it surrounds IMG?
Inkscape does this with RESIZE TO IMAGE feature.
2. Walking with cols/rows?

### Refactor SVG
Currently render() accepts a Python list of geometries.
Geometries can be either a LinearRing or LineString.

Proposals 
OPTION ONE
keeps list for LinearRings only. Always black.
Add another function for MultiLineStrings. e.g. renderMany(mls)
Each MLS has a group of linestrings, e.g. petals with same colour.
For each group, create an SVG group and increment the colour.
OPTION TWO
refactor so that init accepts styles that will be used by default
render accepts shapes and optonal style. A new group is made
This option requires svgHeader and write() functions to be decoupled.
Also need to maintain state of ID between calls to render(l1) render(l2) ..



### Merge shapes that wrap around 
to simpliy how shapes are filled, any that touch the border should be merged with its mirror before filling.

If a line touches touches South or West border then it should be aligned with North or East border using shapely.tranform. 

```
            /\
  +-\/-+  +-\/-+
  |    |  |    |
  | /\ |  |    |
  +-  -+  +----+

  before  after
```

## Add these shapes
Some nice things to do .. later :grin:

![](images/zellige.jpg)

