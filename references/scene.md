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
