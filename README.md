# Molecular Vibration GIF Generator

Generate **high-quality animated 3D GIFs** of molecular vibrational modes directly from XYZ files using Python and PyVista.

Developed by **Ashen Deemantha Liyanage**  
**Zayak's Lab**  
Department of Physics and Astronomy  
Bowling Green State University

---

## Overview

During my PhD research, I routinely analyze **hundreds of molecular vibrational modes** obtained from Density Functional Theory (DFT) calculations. Although several molecular visualization programs can animate individual vibration modes, generating publication-quality animations for hundreds of modes manually is repetitive and time-consuming.

This project automates that workflow.

Simply place one or more vibration `.xyz` files into a folder, run the Python script once, and the program automatically generates smooth, high-quality looping GIF animations for every vibrational mode.

The resulting animations are suitable for:

- Journal articles
- Conference presentations
- Teaching materials
- Research reports
- Scientific visualization

---

## Features

- Automatically detects all `.xyz` files in the current folder
- Generates a GIF for every vibration mode
- Automatic bond detection using covalent radii
- High-quality shaded 3D atoms
- Cylindrical chemical bonds
- Vibration displacement vectors
- Smooth sinusoidal atomic motion
- Infinite looping GIFs
- Adjustable camera rotation
- Multiple lighting models
- Transparent, white, or black backgrounds
- Publication-quality rendering

---

## Example

### CO₂ Symmetric Stretch

![CO₂ Vibration](images/co2_vibration.gif)

---

## Installation

Clone the repository

```bash
git clone https://github.com/ashendeema/molecular-vibration-gif-generator.git
```

Move into the project

```bash
cd molecular-vibration-gif-generator
```

Install the required libraries

```bash
pip install -r requirements.txt
```

---

## Required Python Packages

- numpy
- pyvista
- imageio

or install manually

```bash
pip install numpy pyvista imageio
```

---

## Input File Format

Each XYZ file should contain

```
Element   x   y   z   fx   fy   fz
```

Example

```
C   0.000   0.000   0.000   0.000   0.000   0.000
O   1.160   0.000   0.000   0.012   0.000   0.000
O  -1.160   0.000   0.000  -0.012   0.000   0.000
```

The last three columns are the displacement vectors for the vibrational mode.

---

## Running the Program

Simply execute

```bash
python vibration_gif_generator.py
```

Every XYZ file inside the folder will automatically produce

```
mode001.xyz
↓

mode001_vibration.gif
```

---

## Adjustable Parameters

The script has a dedicated configuration section where users can customize:

- Background color
- Image resolution
- Vibration amplitude
- Number of animation frames
- Camera rotation angle
- Atom radius
- Bond radius
- Arrow opacity
- Arrow size
- Lighting model
- Atom labels
- Filename display
- Animation speed

No changes to the main code are required.

---

## Output

For every

```
mode001.xyz
```

the program generates

```
mode001_vibration.gif
```

with infinite looping suitable for presentations and publications.

---

## Applications

This tool is useful for researchers working in

- Computational Chemistry
- Density Functional Theory (DFT)
- Molecular Spectroscopy
- Raman Spectroscopy
- Infrared Spectroscopy
- Materials Science
- Computational Physics

---

## Repository Structure

```
molecular-vibration-gif-generator
│
├── examples/
├── images/
├── vibration_gif_generator.py
├── README.md
├── LICENSE
├── requirements.txt
```

---

## Citation

If you find this project useful in your research, please consider citing the GitHub repository.

---

## License

This project is released under the MIT License.

---

## Author

**Ashen Deemantha Liyanage**

PhD Student

Zayak's Lab

Department of Physics and Astronomy

Bowling Green State University

GitHub:
https://github.com/ashendeema

# molecular-vibration-gif-generator
Generate high-quality animated 3D GIFs of molecular vibrational modes from XYZ files using Python and PyVista.
