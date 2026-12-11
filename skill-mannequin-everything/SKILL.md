---
name: mannequin-everything
description: Turn a reference image of a person, animal, or object into a rotatable low-poly HTML drawing mannequin for studying construction, forms, perspective, and proportions.
---

# mannequin_everything

Return a self-contained HTML document serving as a drawing reference. Examine the provided image. If no image is present, or if you are unable to read it, request the image. If multiple subjects appear in the image, select the one specified by the user, or ask for clarification regarding which subject should be modeled.

## Read the construction

First, find the line of action or the longest strucural axis of the figure. Then locate the outer extremes, identify the points of support, and important gaps. Read visible top and side planes, overlaps, and foreshortening to infer depth. Keep the exact pose, tilt, and unequal spacing that make this particular subject recognizable.

Choose and define each mass by the gesture that would be used to draw it. The goal is to capture the general shape of each mass. A barrel has a long axis and two end ellipses, a wedge has a slope, a ball marks a pivot, and a beveled block gives a broad front and two turning planes. Start with the characteristic masses. Let each primitive span a whole structural region. If you observe several tapered segments along a continuous flank, replace them with a single cylinder (barrel). Spend the polygon budget on a readable cross-section before adding another part.

- For a figure or animal, follow [the articulated construction guide](references/articulation.md) to select mass, joint placement and checking pose.
- For every human head represented, including portraits or multiple peaple in a scene, use one `loomis-head` part. Make sure to align the head axis, nod and sideways tilt of the image. Take in account brow axis, temple disk and chin together to set the pose.
- For manufactured subjects, establish the chassis or casing, align repeated parts to their shared axis, then add only silhouette-defining attachments.

Check if removing a part or reducing a curved section by two sides changes an important silhouette, a plane, joint or a gap.  If it is still readable, keep the simpler version. Infer unseen thickness with caution. Mention any assumption meaningfully affecting the rotated view.

## Build and check the reference

Write a JSON file of a temporary scene using [the scene format](references/scene.md). Order parts as an artist would logically draw them. The starting camera angle should match the photo. Then, run `python "skill-mannequin-everything/scripts/build_viewer.py" scene.json "<subject>-mannequin.html"` in order to transform the JSON mannequin description to an interactive HTML 3D model. The build validates the scene and mbeds the geometry and viewer. Deliver the HTML with a descriptive link.

When rendering available, open the result. Compare the output view with the reference image. Pay particular attention to the outermost contours, points of contact, and the most significant negative spaces. Then make orbit a quarter turn to check thickness, attachements and accidental intersections. Adjust the existing masses first. Describe accurately the extent of verification of the geometry.