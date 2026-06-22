import numpy as np
from skimage.measure import regionprops
from skimage.morphology import dilation
from skimage.morphology import erosion
from skimage.morphology.footprints import footprint_rectangle
DIAMETER = 7
LABELS_CHANNEL = 3
GFP_CHANNEL = 1
DSRED_CHANNEL = 2
PIXEL_SIZE = 0.1031746

layer = viewer.layers[LABELS_CHANNEL]
labels = viewer.layers[LABELS_CHANNEL].data
gfp = viewer.layers[GFP_CHANNEL].data
dsred = viewer.layers[DSRED_CHANNEL].data
image = viewer.layers[0].get_source_str()

def main():
    listOfLabels = np.unique(labels)[1:]
    results = {'image': [], 'label': [], 'c_mean_gfp': [], 'c_mean_gfp_std': [], 'm_mean_gfp': [],       'm_mean_gfp_std': [], 'c_mean_dsred': [], 'c_mean_dsred_std': [], 'm_mean_dsred': [], 'm_mean_dsred_std': [],     'c_area': [], 'm_area': [], 'm_diameter': []}
    innerLabels = np.zeros_like(labels)
    membraneLabels = np.zeros_like(labels)
    for label in listOfLabels:
        mask = np.where(labels == label, 255, 0).astype(np.uint8)
        dilated = dilation(mask, footprint=footprint_rectangle((DIAMETER, DIAMETER)))
        eroded = erosion(mask, footprint=footprint_rectangle((DIAMETER, DIAMETER)))
        innerMask =  erosion(eroded, footprint=footprint_rectangle((DIAMETER, DIAMETER)))
        innerLabels = innerLabels + ((innerMask / 255) * label).astype(np.uint8)
        membraneMask = dilated - eroded
        membraneLabels =  membraneLabels + ((membraneMask / 255) * label).astype(np.uint8)
        innerRegionGFP = regionprops(innerMask, intensity_image=gfp, spacing=(PIXEL_SIZE, PIXEL_SIZE))[0]
        membraneRegionGFP = regionprops(membraneMask, intensity_image=gfp, spacing=(PIXEL_SIZE, PIXEL_SIZE))[0]
        innerRegionDSRED = regionprops(innerMask, intensity_image=dsred, spacing=(PIXEL_SIZE, PIXEL_SIZE))[0]
        membraneRegionDSRED = regionprops(membraneMask, intensity_image=dsred, spacing=(PIXEL_SIZE, PIXEL_SIZE))[0]
        report(results, image, label, membraneRegionGFP, innerRegionGFP, membraneRegionDSRED, innerRegionDSRED)
    layer.properties = results
    viewer.add_labels(innerLabels)
    viewer.add_labels(membraneLabels)
    viewer.layers.selection.select_only(layer)
    viewer.window.add_plugin_dock_widget('napari', 'Features table widget')

def report(results, image, label, membraneRegionGFP, innerRegionGFP, membraneRegionDSRED, innerRegionDSRED):
    results['image'].append(image)
    results['label'].append(label)
    results['m_mean_gfp'].append(membraneRegionGFP.intensity_mean)
    results['m_mean_gfp_std'].append(membraneRegionGFP.intensity_std)
    results['c_mean_gfp'].append(innerRegionGFP.intensity_mean)
    results['c_mean_gfp_std'].append(innerRegionGFP.intensity_std)
    results['m_mean_dsred'].append(membraneRegionDSRED.intensity_mean)
    results['m_mean_dsred_std'].append(membraneRegionDSRED.intensity_std)
    results['c_mean_dsred'].append(innerRegionDSRED.intensity_mean)
    results['c_mean_dsred_std'].append(innerRegionDSRED.intensity_std)
    results['c_area'].append(innerRegionGFP.area)
    results['m_area'].append(membraneRegionGFP.area)
    results['m_diameter'].append(DIAMETER)

main()
