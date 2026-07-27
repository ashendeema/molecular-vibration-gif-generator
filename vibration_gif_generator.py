===============================================================================
Molecular Vibration GIF Generator

Author:
Ashen Deemantha Liyanage

Affiliation:
Zayak's Lab
Department of Physics and Astronomy
Bowling Green State University

GitHub:
https://github.com/ashendeema

Description:
Automatically generates high-quality animated 3D GIFs of molecular vibrational
modes from XYZ files.

Features
--------
• Reads one or multiple XYZ vibration files
• Automatically detects chemical bonds
• Renders atoms as smooth shaded spheres
• Draws bonds as cylinders
• Displays vibration vectors
• Creates smooth sinusoidal animations
• Produces infinite looping GIFs
• Supports multiple lighting models
• Adjustable camera rotation
• Publication-quality rendering


# ==============================================================================
# Libraries
# ==============================================================================
import glob
import numpy as np
import pyvista as pv
import imageio


# ==============================================================================
# ============================== CONFIGURATION ================================
# ==============================================================================

# Background color options: "white", "black", "transparent"
BACKGROUND = "white"

# Rendering resolution (higher = better quality)
WINDOW_SIZE = (1200, 1200)

# Vibration motion parameters
FRAMES_PER_HALF = 40             # frames for half oscillation
VIBRATION_SCALE = 0.5            # displacement scale

# Camera rotation settings — FULL CONTROL HERE
ROTATE_CAMERA = True             # turn rotation ON/OFF
ROTATION_TOTAL_DEG = 60         # full rotation per vibration cycle

# Atom labels and text
SHOW_ATOM_LABELS = False
MODE_TEXT_FROM_FILENAME = False

# Geometry sizes
ATOM_RADIUS = 0.23
BOND_RADIUS = 0.09
ARROW_SHAFT_RADIUS = 0.04
ARROW_TIP_RADIUS = 0.07
ARROW_TIP_LENGTH = 0.22
ARROW_OPACITY = 0.6

# LIGHTING MODEL OPTIONS:
#   "phong", "blinn_phong", "metallic", "soft", "flat"
LIGHTING_MODEL = "metallic"



# ==============================================================================
# ============================= LIGHTING PROFILES =============================
# ==============================================================================

def apply_lighting(mesh_kwargs, model):
    """Apply lighting parameters based on selected model."""

    if model == "phong":
        mesh_kwargs.update(dict(
            smooth_shading=True,
            ambient=0.25,
            diffuse=0.65,
            specular=0.35,
            specular_power=20
        ))

    elif model == "blinn_phong":
        mesh_kwargs.update(dict(
            smooth_shading=True,
            ambient=0.20,
            diffuse=0.70,
            specular=0.55,
            specular_power=35
        ))

    elif model == "metallic":
        mesh_kwargs.update(dict(
            smooth_shading=True,
            ambient=0.15,
            diffuse=0.50,
            specular=0.85,
            specular_power=60
        ))

    elif model == "soft":
        mesh_kwargs.update(dict(
            smooth_shading=True,
            ambient=0.40,
            diffuse=0.50,
            specular=0.10,
            specular_power=8
        ))

    elif model == "flat":
        mesh_kwargs.update(dict(
            smooth_shading=False,
            ambient=0.50,
            diffuse=0.50,
            specular=0.0,
            specular_power=1
        ))

    else:  # default fallback
        mesh_kwargs.update(dict(
            smooth_shading=True,
            ambient=0.25,
            diffuse=0.65,
            specular=0.35,
            specular_power=20
        ))

    return mesh_kwargs



# ==============================================================================
# =============================== COLORS & RADII ===============================
# ==============================================================================

def get_element_color(symbol):
    """Return color for each element."""
    colors = {
        "H": "white",
        "C": "dimgray",
        "N": "blue",
        "O": "red",
        "F": "green",
        "Cl": "green",
        "Br": "saddlebrown",
        "I": "purple",
        "S": "yellow",
        "Cu": "orange",
    }
    return colors.get(symbol.capitalize(), "lightgray")


def get_covalent_radius(symbol):
    """Approximate covalent radius (Å)."""
    radii = {
        "H": 0.31, "C": 0.76, "N": 0.71, "O": 0.66, "F": 0.57,
        "Cl": 0.99, "Br": 1.14, "I": 1.33, "S": 1.05, "P": 1.07
    }
    return radii.get(symbol.capitalize(), 0.75)



# ==============================================================================
# ================================ READ XYZ FILE ===============================
# ==============================================================================

def read_xyz_forces(filename):
    """Read XYZ file with positions and optional force vectors."""
    symbols, pos, frc = [], [], []

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("!"):
                continue

            parts = line.split()
            if len(parts) < 4:
                continue

            elem = parts[0]
            x, y, z = map(float, parts[1:4])

            symbols.append(elem)
            pos.append([x, y, z])

            if len(parts) >= 7:
                fx, fy, fz = map(float, parts[4:7])
                frc.append([fx, fy, fz])
            else:
                frc.append([0.0, 0.0, 0.0])

    return symbols, np.array(pos), np.array(frc)



# ==============================================================================
# ================================ BOND DETECTION ==============================
# ==============================================================================

def create_bonds(symbols, positions, scale=1.2):
    """Detect bonds using covalent radii."""
    bonds = []
    N = len(symbols)
    radii = np.array([get_covalent_radius(s) for s in symbols])

    for i in range(N):
        for j in range(i + 1, N):
            cutoff = scale * (radii[i] + radii[j])
            dist = np.linalg.norm(positions[i] - positions[j])
            if dist <= cutoff:
                bonds.append((i, j))

    return bonds



# ==============================================================================
# ================================ GIF GENERATOR ===============================
# ==============================================================================

def make_vibration_gif(symbols, positions, forces, outfile, mode_text=None):
    """Generate high-quality vibration + slow rotation GIF."""

    # Normalize force vectors
    norms = np.linalg.norm(forces, axis=1)
    maxn = norms.max() if norms.max() != 0 else 1.0
    norm_forces = forces / maxn

    # Bond detection
    bonds = create_bonds(symbols, positions)

    # Create plotter (off-screen)
    plot = pv.Plotter(off_screen=True, window_size=WINDOW_SIZE)

    # Background
    transparent = (BACKGROUND == "transparent")
    if transparent:
        plot.set_background("white")
    else:
        plot.set_background(BACKGROUND)

    frames = []
    camera_initialized = False
    N = FRAMES_PER_HALF  # forward frames count

    # --------------------------
    # MAIN ANIMATION LOOP
    # --------------------------
    for frame_idx in range(N):

        plot.clear()

        # Compute displacement for vibration
        phase = np.sin(2 * np.pi * frame_idx / N)
        displaced = positions + VIBRATION_SCALE * phase * norm_forces

        # ======== ATOMS ========
        for symbol, pos in zip(symbols, displaced):
            sphere = pv.Sphere(radius=ATOM_RADIUS, center=pos, theta_resolution=32, phi_resolution=32)
            lighting = apply_lighting({}, LIGHTING_MODEL)
            plot.add_mesh(sphere, color=get_element_color(symbol), **lighting)

        # ======== BONDS ========
        for i1, i2 in bonds:
            p1, p2 = displaced[i1], displaced[i2]
            direction = p2 - p1
            length = np.linalg.norm(direction)
            cylinder = pv.Cylinder(center=(p1 + p2) / 2, direction=direction,
                                   height=length, radius=BOND_RADIUS, resolution=40)
            lighting = apply_lighting({}, LIGHTING_MODEL)
            plot.add_mesh(cylinder, color="darkgray", **lighting)

        # ======== ARROWS ========
        for pos, vec in zip(displaced, norm_forces):
            if np.linalg.norm(vec) == 0:
                continue
            arrow = pv.Arrow(start=pos, direction=vec,
                             tip_length=ARROW_TIP_LENGTH,
                             tip_radius=ARROW_TIP_RADIUS,
                             shaft_radius=ARROW_SHAFT_RADIUS)
            lighting = apply_lighting({}, LIGHTING_MODEL)
            plot.add_mesh(arrow, color="red", opacity=ARROW_OPACITY, **lighting)

        # ======== LABELS ========
        if SHOW_ATOM_LABELS:
            labels = [f"{s}{i+1}" for i,s in enumerate(symbols)]
            plot.add_point_labels(displaced, labels, font_size=18, text_color="black")

        if mode_text:
            plot.add_text(mode_text, font_size=22, position="upper_left")

        # ======== CAMERA SETUP ========
        if not camera_initialized:
            plot.camera_position = "iso"
            camera_initialized = True

        # ======== SLOW CAMERA ROTATION ========
#        if ROTATE_CAMERA:
#            plot.camera.azimuth += ROTATION_TOTAL_DEG / N

        # ======== RENDER FRAME ========
        img = plot.screenshot(transparent_background=transparent, return_img=True)
        frames.append(img)

    # Smooth loop (forward + reverse)
    frames += frames[::-1][1:-1]

    # Save GIF
    imageio.mimsave(outfile, frames, duration=0.07, loop=0)

    print(f"[OK] Saved GIF: {outfile}")



# ==============================================================================
# ==================================== MAIN ===================================
# ==============================================================================

if __name__ == "__main__":

    xyz_files = sorted(glob.glob("*.xyz"))

    if not xyz_files:
        print("No .xyz files found.")
    else:
        for xyz in xyz_files:

            symbols, positions, forces = read_xyz_forces(xyz)
            mode_text = xyz if MODE_TEXT_FROM_FILENAME else None

            gifname = xyz.replace(".xyz", "_vibration.gif")
            make_vibration_gif(symbols, positions, forces, gifname, mode_text)


