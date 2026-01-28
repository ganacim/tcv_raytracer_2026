import argparse
import importlib
from itertools import product

import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt

def main(args):

    # load scene from file args.scene
    scene = importlib.import_module(args.scene).Scene()
    camera = scene.camera
    img_width = camera.img_width
    img_height = camera.img_height
    image = np.zeros((img_height, img_width, 3)) # create tensor for image: RGB

    # for each pixel, determine if it is inside any primitive in the scene
    # use cartesian product for efficiency
    for i, j in tqdm(product(range(img_height), range(img_width)), total=img_height*img_width):
    # for i, j in tqdm(product([300], [400]), total=img_height*img_width):
        # middle of pixel coordinates
        x = j + 0.5
        y = i + 0.5
        # set background color
        image[i, j] = list(scene.background.as_list())
        # ray from camera
        ray = camera.ray(x, y)
        # hit ray with scene
        hit_rec = scene.hit(ray)
        # test if hit something
        if hit_rec.hit:
            # Simple shading: use the red channel as intensity
            material = hit_rec.material
            shaded_color = material.shade(hit_rec, scene)
            shaded_color.clamp(0.0, 1.0)
            image[i, j] = shaded_color.as_list()

    # invert lines for correct orientation
    image = np.flipud(image)
    # save image as png using matplotlib
    plt.imsave("output.png", image, vmin=0, vmax=1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Raster module main function")
    parser.add_argument('-s', '--scene', type=str, help='Scene name', default='ball_scene')
    args = parser.parse_args()

    main(args)