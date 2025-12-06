EARTH_ACCELERATION_OF_GRAVITY = 9.80665    # m/s^2
WATER_DENSITY = 998.2                      # kg/m^3
WATER_DYNAMIC_VISCOSITY = 0.0010016        # Pa·s (N·s/m^2)
KPA_TO_PSI = 0.145038                      # conversion factor


def water_column_height(tower_height, tank_height):
    """
    Calculate the effective water column height from the top of the tower
    plus 3/4 of the tank wall height.
    h = tower_height + 3/4 * tank_height
    """
    return tower_height + 3 * tank_height / 4.0


def pressure_gain_from_water_height(height):
    """
    Pressure gain from height (in kilopascals).
    P = (rho * g * h) / 1000
    """
    return (WATER_DENSITY * EARTH_ACCELERATION_OF_GRAVITY * height) / 1000.0


def pressure_loss_from_pipe(pipe_diameter, pipe_length, friction_factor, fluid_velocity):
    """
    Pressure loss from pipe friction (kPa).
    P = - f * L * rho * v^2 / (2000 * d)
    """
    if pipe_diameter == 0:
        return 0.0
    return - (friction_factor * pipe_length * WATER_DENSITY * fluid_velocity ** 2) / (2000.0 * pipe_diameter)


def pressure_loss_from_fittings(fluid_velocity, quantity_fittings):
    """
    Pressure loss from fittings (kPa).
    P = -0.04 * rho * v^2 * n / 2000
    """
    return - (0.04 * WATER_DENSITY * fluid_velocity ** 2 * quantity_fittings) / 2000.0


def reynolds_number(hydraulic_diameter, fluid_velocity):
    """
    Reynolds number.
    R = rho * d * v / mu
    Return as an integer (rounded).
    """
    R = (WATER_DENSITY * hydraulic_diameter * fluid_velocity) / WATER_DYNAMIC_VISCOSITY
    return int(round(R))


def pressure_loss_from_pipe_reduction(larger_diameter, fluid_velocity, reynolds_number_val, smaller_diameter):
    """
    Pressure loss when the flow goes from a larger pipe to a smaller pipe.
    The function uses the empirical k-factor formula described in the assignment.

    We compute the velocity in the smaller pipe using continuity:
      v_small = fluid_velocity * (larger_diameter / smaller_diameter)**2
    Then:
      k = 0.1 + (50 / R) * ((smaller_diameter / larger_diameter)**4 - 1)
      P = - k * rho * v_small^2 / 2000
    """
    
    if smaller_diameter == 0:
        return 0.0

    # velocity in smaller pipe by conservation of area (A ∝ d^2)
    v_small = fluid_velocity * (larger_diameter / smaller_diameter) ** 2

    # empirical k-factor per assignment formatting
    k = 0.1 + (50.0 / reynolds_number_val) * ((smaller_diameter / larger_diameter) ** 4 - 1.0)

    return - k * WATER_DENSITY * v_small ** 2 / 2000.0



def convert_kpa_to_psi(kpa):
    """Convert pressure from kPa to psi."""
    return kpa * KPA_TO_PSI



def main():
    tower_height = float(input("Height of water tower (meters): "))
    tank_height = float(input("Height of water tank walls (meters): "))
    length_supply = float(input("Length of supply pipe from tank to lot (meters): "))
    quantity_angles = int(input("Number of 90° angles in supply pipe: "))
    length_to_house = float(input("Length of pipe from supply to house (meters): "))

   
    PVC_SCHED80_INNER_DIAMETER = 0.048692   
    PVC_SCHED80_FRICTION_FACTOR = 0.018     
    SUPPLY_INNER_DIAMETER = 0.28687         
    SUPPLY_VELOCITY = 1.65                 

    # Compute water height and pressure gain
    water_height = water_column_height(tower_height, tank_height)
    pressure = pressure_gain_from_water_height(water_height)

    # Friction losses along supply pipe
    loss = pressure_loss_from_pipe(SUPPLY_INNER_DIAMETER, length_supply, 0.013, SUPPLY_VELOCITY)
    pressure += loss

    # Losses from fittings (90 degree angles)
    loss = pressure_loss_from_fittings(SUPPLY_VELOCITY, quantity_angles)
    pressure += loss

    # Loss from reduction into service pipe
    reynolds = reynolds_number(PVC_SCHED80_INNER_DIAMETER, SUPPLY_VELOCITY)
    loss = pressure_loss_from_pipe_reduction(SUPPLY_INNER_DIAMETER, SUPPLY_VELOCITY, reynolds, PVC_SCHED80_INNER_DIAMETER)
    pressure += loss

    # Loss along service pipe to house
    loss = pressure_loss_from_pipe(PVC_SCHED80_INNER_DIAMETER, length_to_house, PVC_SCHED80_FRICTION_FACTOR, SUPPLY_VELOCITY)
    pressure += loss

    # Final pressure (kPa)
    print(f"Pressure at house: {pressure:.1f} kilopascals")

    # Also print psi for US customary convenience (extra credit)
    pressure_psi = convert_kpa_to_psi(pressure)
    print(f"Pressure at house: {pressure_psi:.1f} psi")


# Only run main if executed directly
if _name_ == "_main_":
    main()