# geoislam
Islamic geometry for pen plotters

## Motivation
Recurrink (see other repository) generates SVG for plotters based on config.
Instead of extending recurrink, geoislam is a clean break. New code to plot islamic geometry. The main difference is that designs are scripted rather than configured. The scope is:

1. generate circles and polygons
2. decompose into smaller shapes wherever they intersect
3. meander each shape
4. compose shapes into an SVG block
1. add color and tesselate 

Then import into Inkscape and fire at a pen plotter :grin:

## Software design

![](images/diagram.svg)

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

The thing to note is that in SvgModel the stroke width must be less than the meander gap. When equal or greater, the graphic is rendered as a solid colour.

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
Each design is implemented with a custom script. The script depends on the core star modules and the help classes in `shared`. The scope of a custom script is to compose a repeatable block. 

![](images/ericBroug203a.png)
![](images/ericBroug203b.png)
![](images/ericBroug203.jpg)
_custom script should create a block like above_

### Replicate a star petal
Elements such as petals are repeated in a block. 
Instead of duplicating code for reach petal, use an algorithm with a template to generate the petals. 
The algorithm iterates over the hexagon or octagon points

Check the star classes (six and eight) for their `explode` methods. 

### Add border to a meandered shape

White borders like this need gaps between filled shapes. 

![](images/alhambra.jpg)

Meander accepts `gap` and `stroke width` inputs to control how a linear ring is filled.
Border is a new function that uses shapely scale to add padding.
```
linear_ring = Line.border(linear_ring, factor=.80)
```

### Size, crop and walk

__Sizing__ takes the height, width of a block and the paper size as inputs.
It calculates the margin, and the number of columns and rows that are needed to tessellate the block. 

__Cropping__ could apply at various levels.

1. crop entire block
2. crop shape in block, e.g. petal
3. crop linestring in meandered shape
4. crop linearring BEFORE meander and then meander cropped ring

Currently only the first level is supported. 
This is done through sizing, as the image size is a multiple of the block size. 
Although sizing can avoid overhanging the edge, irregular blocks such as hexagons cannot align with a sizing recentangle. A future version of __geoislam__ may use shapely intersection to remove areas that overhangs the edge.

__Walking__ receives all the objects that compose a bounding box as a template. It copies the template to all the positions permitted by the image size, cropping as necessary. Walking positions objects against isometric and normal grids differently.

Walking stops when the boundary defined by sizing is reached.

### Isometric grids
Geoislam uses isometric grids to represent hexagonal blocks. For example.

![tessellate_test_l](images/tessellate_test_l.svg)

To use Isogrid the star should use a double step.

```
    star = SixStar(hw=2 * step)
```
2 * step is needed because the isogrid hexagon spans two lattice intervals.

### Add colour to SVG outputs

The method `SvgModel.render()` accepts a shapely list of geometries.
Geometries can be either a LinearRing or LineString. 
For each list that render recieves a new SVG group is made. To add colour to that group add a stroke argument, e.g. `render(gridlines, stroke='#0cf')`.

## Inkscape tricks
Some things I keep forgetting how to do in Inkscape.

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

