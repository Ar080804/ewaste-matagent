# Data
`reagents.csv` currently holds **placeholder rows** (reagent_A ... reagent_D) so the code runs. They are not real reagents or values.

Columns: name, role, cost_inr_per_kg, min_temp_c, max_temp_c, ph_min, ph_max, hazard_level (1 low – 5 severe), source.
Replace with real reagents and cite each row in `source`. Cost values are currently prefixed `PLACEHOLDER_` on purpose; the loader strips the prefix only for testing.
