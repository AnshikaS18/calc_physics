# from engine.plugin_contract import BasePlugin, CalculationDefinition
from calc_engine_sdk import BasePlugin, CalculationDefinition
from .calculations import pressure, buoyancy, kinetic_energy


class PhysicsPlugin(BasePlugin):
    plugin_id = "calc_physics"
    plugin_name = "Physics Plugin Pack"
    plugin_version = "1.0.0"
    engine_api_version = "1.0"
    description = "Physics calculations plugin package"

    def get_calculations(self) -> list[CalculationDefinition]:
        return [
            CalculationDefinition(
                id="pressure",
                name="pressure",
                description="Pressure",
                function=pressure,
                input_schema={
                    "force": "float",
                    "area": "float",
                },
                output_type="float",
                category="physics",
                tags=["physics", "mechanics"],
            ),
            CalculationDefinition(
                id="buoyancy",
                name="buoyancy",
                description="Buoyancy",
                function=buoyancy,
                input_schema={
                    "density": "float",
                    "volume": "float",
                    "gravity": "float",
                },
                output_type="float",
                category="physics",
                tags=["physics", "fluids"],
            ),
            CalculationDefinition(
                id="kinetic_energy",
                name="kinetic_energy",
                description="Kinetic energy",
                function=kinetic_energy,
                input_schema={
                    "mass": "float",
                    "velocity": "float",
                },
                output_type="float",
                category="physics",
                tags=["physics", "energy"],
            ),
        ]