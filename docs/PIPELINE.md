# Reconstruction pipeline

## Single image
Evaluate an image-to-3D model such as TRELLIS.2 as a candidate. Verify current license, VRAM needs, deployment constraints and mesh quality before committing. A single image cannot recover hidden surfaces or exact dimensions.

## Multiple views
COLMAP / structure-from-motion can estimate camera poses and reconstruct geometry from overlapping photos. Use varied viewpoints, sharp images and sufficient overlap. Architectural scenes benefit from constraints for vertical lines, repeated window spacing, roof edges and known plan dimensions.

## Architectural refinement
For the first benchmark (Plzeň prison complex), preserve the radial arrangement of wings around the central domed hub, repeated windows, roof structures, perimeter wall and courtyard. Compare the model against aerial and ground-level references. Mark inferred areas as inferred.

## Printable mesh validation
- watertight/manifold check
- consistent normals
- remove isolated floating components
- minimum wall and feature thickness for nozzle/material
- stable flat underside and optional plinth
- split large model into printable modules if required
- export STL in millimetres; retain GLB/OBJ for visual review
