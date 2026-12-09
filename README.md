# Exoplanet Data Cleaner

This project cleans missing and combines entries and attributes a from the a dataset of [NASA Exoplanet discoveries](https://www.kaggle.com/datasets/adityamishraml/nasaexoplanets).


### How are missing attributes handled?
If there is any data missing from an entry, it is simply discarded and reported to the user a file called: `out/exoplanets-missing-attributes-report.txt`.

### What attributes were combined?
The mass_wrt and mass_multiplier attributes are combined together to create be one attribute `mass` 10e24 kilograms (kg).

The radius_wrt and radius_multiplier attributes are combined together to create be one attribute `radius` kilometers (km).

***It is important to note the script makes the assumption you are using all 13 columns of the dataset provided from the kaggle link above.***

#### How to run the project.

Simply use: 

```shell
   python clean.py
```

All the results should be in the `out/` directory.