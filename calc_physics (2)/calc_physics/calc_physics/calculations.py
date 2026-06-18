def pressure(force: float, area: float) -> float:
    return force / area


def buoyancy(density: float, volume: float, gravity: float) -> float:
    return density * volume * gravity


def kinetic_energy(mass: float, velocity: float) -> float:
    return 0.5 * mass * (velocity ** 2)