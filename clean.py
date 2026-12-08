import csv
import exoplanet

INPUT_FILE_PATH = 'in/exoplanets.csv'
OUTPUT_FILE_PATH = 'out/exoplanets.csv'

def read_exoplanet_from_row(row):
    return exoplanet.Exoplanet(row['name'], 
                               row['distance'], 
                               row['stellar_magnitude'], 
                               row['planet_type'],
                               row['discovery_year'],
                               row['mass_multiplier'],
                               row['mass_wrt'],
                               row['radius_multiplier'],
                               row['radius_wrt'],
                               row['orbital_radius'],
                               row['orbital_period'],
                               row['eccentricity'],
                               row['detection_method'])



with open(INPUT_FILE_PATH, newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    row_count = 1
    for row in reader:
        try:
            planet = read_exoplanet_from_row(row)
            print(f"Name=\"{planet.name}\", Mass(10e24kg)={planet.mass}, Radius(km)={planet.radius}")
        except:
            print("\nMISSING ATTRIBUTES\n")
        row_count += 1
