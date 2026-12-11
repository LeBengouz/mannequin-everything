# Scene format

Use ordinary JSON. The world axes are X right, Y up, Z toward the front viewer. Each part requires a unique name, shape, center and full size [width, height, depth] along its local axes. All parts use the same arbitrary unit. Optional rotation [x,y,z] is in degrees about the center, applied in X, then Y, then Z order. Parts are placed in world coordinates. To connect two pieces, match the positions of their end faces after rotation.

List of supported shapes. 

| Shape | Local construction |
|---|---|
| box | Six flat faces |
| beveled-box | Broad rectangular planes with four clipped corners around the local Y axis |
| wedge | Triangular prism spanning X. The top slopes down from the back (-Z) to the front (+Z). |
| block-frustum | Rectangular base at -Y and smaller or larger cap at +Y |
| cylinder | Faceted elliptical section perpendicular to Y |
| cone-frustum | Cylinder with a scaled top ring |
| ellipsoid | Rounded ball or egg, with five latitude rings by default |
| loomis-head | Human head facing +Z with +Y up, clipped temple disks, brow axis, facial centerline and integrated jaw |

Use equal ellipsoid dimensions for a joint ball. Start a Loomis head at proportions near [1.6,2.5,2] and scale to the subject. Its size spans temple to temple, crown to chin, and back to front. The construction guides rotate with the head and are visible with Edges enabled. For a rib cage barrel, rotate a cylinder so its local Y axis runs along the spine.

For either frustum, optional positive `top` scales the cap relative to the base (default 0.65). Cylinders, cone-frusta and ellipsoids accept integer `sides` from 3 to 16. The default is 12 for ellipsoids and 6 for the others. Ellipsoids below 10 sides use two rings for a coarser study. For a wheel whose axle runs along X, rotate a short cylinder 90 degrees about Z.

The optional view [yaw, elevation] gives camera angles in degrees. Front is [0,0], right is [90,0], and above is [0,90]. Orthographic projection is the default. Set `"perspective":true` for pronounced foreshortening. Optional `note` appears in the viewer and can identify inferred geometry.

For example, a two-mass doorstop with a raised grip:

```json
{
  "title": "Doorstop",
  "view": [28, 16],
  "parts": [
    {"name":"Sloping body","shape":"wedge","center":[0,0,0],"size":[1,0.6,2]},
    {"name":"Rear grip","shape":"box","center":[0,0.32,-0.85],"size":[0.7,0.16,0.22]}
  ]
}
```
