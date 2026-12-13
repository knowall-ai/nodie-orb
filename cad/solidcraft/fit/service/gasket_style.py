"""The six flat gaskets share one colour in CAD, sections and product views."""

GASKETS = (
    "Face gasket",
    "Edge seal",
    "MEMS seal",
    "Driver gasket",
    "Chamber gasket",
    "Duct seal",
)
# Linear RGB for Blender. CAD and diagrams take sRGB. The pad and wire seal are separate parts.
GASKET_RGB = (0.83, 0.009, 0.025)


def srgb():
    return tuple(1.055 * v ** (1 / 2.4) - 0.055 for v in GASKET_RGB)


if __name__ == "__main__":
    # SolidCraft 0.61 imports the STEP bodies without per-body appearances.
    import json

    colour = "#" + "".join(f"{round(c * 255):02x}" for c in srgb())
    appearance = {
        "bodies": GASKETS,
        "color": colour,
        "pbr": {"metallic": 0, "roughness": 0.72, "dielectric_ior": 1.45},
    }
    print(
        json.dumps(
            {"commands": [{"command": "appearance.assign", "params": appearance}]}
        )
    )
