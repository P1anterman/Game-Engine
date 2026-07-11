# Python 3D Game Engine

A custom 3D rendering engine built from scratch in Python using Pygame and NumPy.

The goal of this project is to understand the mathematics and architecture behind traditional 3D graphics engines by implementing core systems such as transformations, perspective projection, and rendering pipelines.

The rendering system uses vector and matrix mathematics to transform objects through different coordinate spaces, applying perspective projection to convert 3D environments into a 2D display.

The long-term goal is to expand this engine into a framework that allows users to create, share, and interact with custom 3D environments.


---

## Features

### 3D Rendering Pipeline
- Custom vertex transformation pipeline
- Object space → World space → Camera space → Screen space transformations
- Perspective projection using a calculated focal length and field of view
- Manual vertex processing without external 3D engines

### Object Transformations
- Position-based object movement
- Object rotation around the X and Y axes
- Rotation around object origin
- Camera-relative transformations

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

## Current Progress

The renderer currently supports rendering and controlling 3D objects with custom-built mathematical systems.

Future improvements:
- Near-plane clipping
- Z-buffer depth testing
- Custom triangle rasterization
- Lighting calculations using surface normals
- Matrix-based transformations
- Multiple object rendering

![Early Wireframe Engine Demo](Files/Progress-Check_1.png)

![3D Engine Demo 2](Files/Progress-Check_2.mp4)