from .calculations import pressure, buoyancy, kinetic_energy
from .plugin import PhysicsPlugin

__version__ = "1.0.0"

PLUGIN = PhysicsPlugin()

# Legacy support during migration
PLUGIN_META = {
    "pressure": {
        "description": "Pressure",
        "function": pressure,
        "output_type": "float"
    },
    "buoyancy": {
        "description": "Buoyancy",
        "function": buoyancy,
        "output_type": "float"
    },
    "kinetic_energy": {
        "description": "Kinetic energy",
        "function": kinetic_energy,
        "output_type": "float"
    }
}