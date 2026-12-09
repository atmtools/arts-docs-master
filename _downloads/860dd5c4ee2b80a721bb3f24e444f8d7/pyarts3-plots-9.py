import pyarts3 as pyarts

camera = pyarts.arts.sensors.CameraAntenna.thin_lens(8, 12, 0.024, 0.036, 0.05, 1e3)

pyarts.plots.CameraAntenna.plot(camera)