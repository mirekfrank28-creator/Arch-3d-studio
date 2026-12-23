# Reconstruction pipeline and zero-cost constraint

## Non-negotiable project constraint
The user operates the product from an iPhone in Safari and will not use paid services. Do not configure paid GPU instances, paid APIs, subscriptions, usage-based inference or paid storage. Never start a billable resource or ask for payment details.

## What is realistically free
- The static mobile web app can be hosted on GitHub Pages at no charge within GitHub's published limits.
- Open-source reconstruction software is free to use, but its compute still has to run somewhere.
- Free hosted CPU/GPU environments may have queues, session limits, sleeping, quotas or terms that make them unsuitable as a reliable always-on production backend. A free software license does not mean free compute.
- Do not claim that GitHub Pages runs Python, AI inference or long-running jobs. It serves static files only.
- Before integrating any hosted inference provider, verify that it has a genuinely usable free tier for this workflow and does not require a paid upgrade. If no such option exists, keep the feature disabled and explain the limitation.

## Multi-view reconstruction
COLMAP is a free, open-source Structure-from-Motion and Multi-View Stereo pipeline. It can estimate camera poses and reconstruct geometry from overlapping photos. AliceVision / Meshroom is another open-source photogrammetry framework. These are candidate engines, not turnkey mobile cloud services. Validate compute availability and output quality before integration.

## Single-image reconstruction
A single photo cannot reveal hidden sides or exact dimensions. Any single-view model must mark unseen geometry as inferred. Evaluate candidate open-source image-to-3D models only after checking license, inference requirements, and a real no-cost way to run them.

## Universal object support
The core pipeline must accept arbitrary object categories, not only buildings: household objects, products, vehicles, figurines, animals, machinery and architecture. Use category-specific refinement only as optional tools after generic shape reconstruction. Test on varied silhouettes and materials.

## Architectural refinement benchmark
The Plzeň prison complex is one demanding benchmark, not the product's only target. Preserve its radial wings, central domed hub, repeated windows, roof structures, perimeter wall and courtyard. Distinguish measured geometry from inferred geometry.

## Printable mesh validation
- watertight/manifold check
- consistent normals
- remove isolated floating components
- minimum wall and feature thickness for nozzle/material
- stable flat underside and optional plinth
- split large model into printable modules if required
- export STL in millimetres; retain GLB/OBJ for visual review

## Product rule
The iPhone/Safari interface is the only user-facing control surface. All compute infrastructure, if ever available at zero cost, stays behind the web app. Never ask the user to install desktop software or provide a computer/GPU.


## Verified hosted image-to-3D candidates (2026-12-23)

### TRELLIS Community Space
- Public Space: https://huggingface.co/spaces/trellis-community/TRELLIS
- The Space is currently listed as running on ZeroGPU and its current app source exposes both single-image and multi-image generation paths, including GLB extraction.
- The TRELLIS model family is MIT licensed. The Space is a community deployment, not a guaranteed production API or an SLA-backed service.
- The documented GPU generation/extraction call can consume up to 120 seconds. Hugging Face ZeroGPU's published daily quota is 2 minutes for unauthenticated use and 5 minutes for a free account. Queue priority and availability are limited.
- Conclusion: suitable for a manual proof-of-concept test from Safari, not a reliable unlimited backend for Arch3D Studio.

### TRELLIS.2 Space
- Public Space: https://huggingface.co/spaces/microsoft/TRELLIS.2
- The Space is currently listed as running on ZeroGPU. The upstream model repository describes a 4B-parameter image-to-3D model and requires at least 24 GB GPU memory for local deployment; the official Space adapts it to ZeroGPU hardware.
- The upstream repository is MIT licensed. Treat the public demo's availability and quotas as external dependencies, not a permanent service guarantee.
- Conclusion: promising high-detail single-image candidate, but not a dependable no-cost backend under the strict 0 Kč requirement.

### ZeroGPU quota and integration decision
- Hugging Face currently documents 2 minutes/day for unauthenticated ZeroGPU usage and 5 minutes/day for a free account; paid tiers have higher quotas.
- Public Spaces can be tried without creating our own paid compute service, but rate limits, queues, quota exhaustion and upstream changes prevent promising unlimited use.
- Do not silently route customer uploads through a third-party demo or expose a user token in browser code. Any integration must be explicit, tested, and must fail safely when quota or the Space is unavailable.
- Current decision: keep Arch3D Studio's own generation button disabled until a stable, genuinely free execution path is verified. Link out to the public demos only as optional external experiments; do not describe them as the app's integrated engine.
