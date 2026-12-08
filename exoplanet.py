"""
    Units are 10e24 kilograms (kg)
"""
MASS_OF_JUPITER = 1898.13

"""
    Units are kilometers (km)
    (Using Volumetric mean radius)
"""
RADIUS_OF_JUPITER = 69911.0


"""
   Units are 10e24 kilograms (kg)
"""
MASS_OF_EARTH = 5.9722

"""
    Units are kilometers (km)
    (Using Volumetric mean radius)
"""
RADIUS_OF_EARTH = 6371.0


class Exoplanet:
    def __init__(self, 
                 name, 
                 distance, 
                 stellar_magnitude, 
                 planet_type, 
                 discovery_year,
                 mass_multiplier, 
                 mass_wrt,
                 radius_multiplier, 
                 radius_wrt, 
                 orbital_radius,
                 orbital_period, 
                 eccentricity, 
                 detection_method):
        self.name = name
        self.distance = distance
        self.stellar_magnitude = stellar_magnitude
        self.planet_type = planet_type
        self.discovery_year = discovery_year
        self.orbital_radius = orbital_radius
        self.orbital_period = orbital_period
        self.eccentricity = eccentricity
        self.detection_method = detection_method

        mass_multiplier = float(mass_multiplier)
        
        match mass_wrt:
            case "Jupiter":
                self.mass = mass_multiplier * MASS_OF_JUPITER
            case "Earth":
                self.mass = mass_multiplier * MASS_OF_EARTH

        radius_multiplier = float(radius_multiplier)
        
        match radius_wrt:
            case "Jupiter":
                self.radius = radius_multiplier * RADIUS_OF_JUPITER
            case "Earth":
                self.radius = radius_multiplier * RADIUS_OF_EARTH
        
    def toCSVEntry(self):
        pass
    


    