import alphashape

alpha = 1.1
data = viewer.layers[0].data
coords = np.argwhere(data)
shape = alphashape.alphashape(coords, alpha)
vertices = shape.vertices
faces = shape.faces
values = np.linspace(255, 255, len(vertices))
surface = (vertices, faces, values)
viewer.add_surface(surface)
