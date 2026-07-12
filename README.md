# Python 3D Software Renderer

![Demo](Assets/Progress-Check_2.gif)

A custom 3D software renderer built from scratch in Python using Pygame and NumPy.

The goal of this project is to understand the mathematics and architecture behind traditional 3D graphics engines by implementing core systems such as transformations, perspective projection, and rendering pipelines.

The rendering system uses vector mathematics and transformation equations to move objects through different coordinate spaces, applying perspective projection to convert 3D environments into a 2D display.

The long-term goal is to expand this renderer with additional systems such as lighting, physics, model loading, and scene management.


---


## Features

### 3D Rendering Pipeline
- Custom vertex transformation pipeline
- Object Space → World Space → Camera Space → Screen Space transformations
- Perspective projection using calculated focal length and field of view
- Manual vertex processing without external 3D engines

### Object Transformations
- Position-based object movement
- Object rotation around the X and Y axes
- Rotation around object origin
- Camera-relative transformations
- Local-to-world coordinate transformations
- World-to-camera transformations

### Rendering
- Wireframe rendering
- Polygon face rendering
- Triangle-based face construction
- Back-face culling using surface normals and dot products
- Basic depth sorting using the Painter's Algorithm


## Technologies

- Python
- Pygame
- NumPy

## Graphics Concepts

This project implements fundamental concepts used in 3D graphics:

- Coordinate space transformations
- Vector mathematics
- Rotation transformations
- Perspective projection
- Surface normals
- Dot and cross products
- Back-face culling
- Depth sorting

## Current Progress

The renderer currently supports rendering and controlling 3D objects with custom-built mathematical systems.

## Roadmap

- [x] Perspective projection
- [x] Camera rotation and movement
- [x] Face rendering
- [x] Back-face culling
- [x] Painter's Algorithm depth sorting
- [x] Near-plane clipping
- [x] Z-buffer depth testing

- [ ] Z-buffer finalized and refined
- [ ] Custom triangle rasterizer
- [ ] Lighting system
- [ ] Texture mapping
- [ ] Model loading
- [ ] Creation system
- [ ] Optimized rendering

![Early Wireframe Engine Demo](Assets/Progress-Check_1.png)