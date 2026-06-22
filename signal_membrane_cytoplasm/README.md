# Measure signal in mebranes and in the cytoplasm

The script measures the signal in 2 channels in the membrane and in the cytoplasm. It expects the segmentation of the cells in the form of a label image in the 4th layer and the two signals gfp and dsred to be measured in the 2nd and 3rd layer. The first layer contains the nuclei. It is not used by the script. When run in napari the script will output a table with the measurements and two control images, showing the labels of the measured zones.

<img width="1563" height="1066" alt="image" src="https://github.com/user-attachments/assets/63f0afb4-89a9-4765-925f-9473fb0de7bd" />


## Installation

### git

[Install git](https://git-scm.com/install/windows) on your system. This will allow you to install python software from github later.

### Conda and napari

If do not already have napari installed follow these steps:

1. If you do not have conda (anaconda on windows) installed, [install miniconda](https://www.anaconda.com/docs/getting-started/miniconda/install/overview) on your machine
1. Open a terminal (anaconda-terminal on windows), create an environment containing python 3.10 and install napari:
  ```sh
  conda create -n "cellpose-napari" python=3.10
  conda activate cellpose-napari
  pip install napari[all]
  ```

## Cellpose and cellpose-napari

1. Install cellpose and cellpose napari
  ```sh
  pip install cellpose
  pip install git+https://github.com/MontpellierRessourcesImagerie/cellpose-napari.git
  ```

## A script editor in napari

1. To make it easier to run the script in napari, install the yanse script editor.
  ```sh
  pip install git+https://github.com/ctrueden/yanse.git
  ```

# Usage

1. Open a shell (anaconda-shell on windows). Activate the environment and run napari.
  ```sh  
  conda activate cellpose-napari
  napari
  ```
1. Open your 2D image. Use ``Plugins>Calibration Tool>Scale Tool`` to set the correct axes order (CYX) and then run ``Plugins>Calibration Tool>Split Channels`` to obtain the channels in the form of layers.
1. Open the cellpose inference widget from the menu ``Plugins>Cellpose Napari``. Select the channel(s) to work on and the ``median diameter``. Apply cellpose.
1. Open the script editor from ``Plugins>Script Editor``. Open the script [measure_membrane_signal.py](https://raw.githubusercontent.com/MontpellierRessourcesImagerie/napari_scripts/refs/heads/main/signal_membrane_cytoplasm/measure_membrane_signal.py) in the script editor (copy/paste or ``load file``). If necessary, you can modify the parameter at the top of the script. Press the ``Run Script``-button. Wait for the script to finish.

## Parameters

<dl>
  <dt>DIAMETER</dt>
  <dd>The diameter of the membrane in pixel</dd>
  <dt>LABELS_CHANNEL</dt>
  <dd>The channel contining the labels of the cells, i.e. the result of cellpose</dd>
  <dt>GFP_CHANNEL</dt>
  <dd>The channel containig the first signal to be measured</dd>
  <dt>DSRED_CHANNEL</dt>
  <dd>The channel containig the second signal to be measured</dd>
  <dt>PIXEL_SIZE</dt>
  <dd>The pixel size is used in the measurements</dd>
</dl>

## Results

<dd>
  <dt>image</dt>
  <dd>The name of the image</dd>*
  <dt>label</dt>
  <dd>The label of the celle</dd>
  <dt>c_mean_gfp</dt>
  <dd>The mean intensity in the inner cell in the gfp-channel</dd>
  <dt>c_mean_gfp_std</dt>
  <dd>The standard deviation of the mean intensity in the inner cell in the gfp-channel</dd>
  <dt>m_mean_gfp</dt>
  <dd>The mean intensity in the membrane of the cell in the gfp-channel</dd>
  <dt>m_mean_gfp_std</dt>
  <dd>The standard deviation of the mean intensity in the membrane of the cell in the gfp-channel</dd>
  <dt>c_mean_dsred</dt>
  <dd>The mean intensity in the inner cell in the dsred-channel</dd>
  <dt>c_mean_dsred_std</dt>
  <dd>The standard deviation of the mean intensity in the inner cell in the dsred-channel</dd>
  <dt>m_mean_dsred</dt>
  <dd>The mean intensity in the membrane of the cell in the dsred-channel</dd>
  <dt>m_mean_dsred_std</dt>
  <dd>The standard deviation of the mean intensity in the membrane of the cell in the dsred-channel</dd>
  <dt>c_area</dt><dd>The area of the inner cell</dd>
  <dt>m_area</dt><dd>The area of the membrane of the cell</dd>
  <dt>diameter</dt><dd>The diameter of the membrane in pixel</dd>
</dd>
