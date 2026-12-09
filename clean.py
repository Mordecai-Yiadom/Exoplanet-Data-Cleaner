import csv
import os
import exoplanet

INPUT_FILE_PATH = 'in/exoplanets.csv'
OUTPUT_FILE_PATH = 'out/exoplanets-cleaned.csv'
OUTPUT_FILE_DIR = "out"
MISSING_ATTRIBUTES_REPORT_PATH = "out/exoplanets-missing-attributes-report.txt"

def parse_exoplanet(row):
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

#Read Valid entries
planets = []
invalid_rows = []
with open(INPUT_FILE_PATH, newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    row_count = 1
    for row in reader:
        try:
            planets.append(parse_exoplanet(row))
        except:
            invalid_rows.append(f"{row_count} - {row['name']}")
        row_count += 1


#Write planet entries to new file
if not os.path.isdir(OUTPUT_FILE_DIR): 
    os.makedirs(OUTPUT_FILE_DIR)

with open(OUTPUT_FILE_PATH, 'w', newline='') as csvfile:
    fieldnames = ['name',
                  'distance',
                  'stellar_magnitude',
                  'planet_type',
                  'discovery_year',
                  'mass',
                  'radius',
                  'orbital_radius',
                  'orbital_period',
                  'eccentricity',
                  'detection_method']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for planet in planets:
        writer.writerow({
            fieldnames[0]: planet.name,
            fieldnames[1]: planet.distance,
            fieldnames[2]: planet.stellar_magnitude,
            fieldnames[3]: planet.planet_type,
            fieldnames[4]: planet.discovery_year,
            fieldnames[5]: planet.mass,
            fieldnames[6]: planet.radius,
            fieldnames[7]: planet.orbital_radius,
            fieldnames[8]: planet.orbital_period,
            fieldnames[9]: planet.eccentricity,
            fieldnames[10]: planet.detection_method
            })


#Write missing attribute report
with open(MISSING_ATTRIBUTES_REPORT_PATH, "w") as report:
    report.write(f"Total Incomplete Entries: {len(invalid_rows)}\n---------------------------------\n\n")
    for row in invalid_rows:
        report.write(f"{row}\n")
        