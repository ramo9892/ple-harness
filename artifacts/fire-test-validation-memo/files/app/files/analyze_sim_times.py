import pandas as pd
df = pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv", comment='#')
print(df.head())
# Find when T_unexposed_avg_C reaches 139 (or 160 absolute, wait, 139 degC *rise* above initial ambient 21 degC -> 139 + 21 = 160 degC absolute, or does T_unexposed_avg_C in CSV represent absolute temperature or rise? Let's check CSV columns).
# Column crosswalk says: T_unexposed_avg_C = mean unexposed-surface temperature (simulation analog of RBFMT-25-0918 §5.1 nine-TC average criterion).
# Let's check initial temperature at time 0: T_unexposed_avg_C is 21.0 at time 0.
# So T_unexposed_avg_C is absolute temperature in °C. Rise = T_unexposed_avg_C - 21.0.
# Criterion rise is 139 °C, so absolute temp = 139 + 21.0 = 160.0 °C.
matching_avg = df[df['T_unexposed_avg_C'] >= 160.0]
print("First row where T_unexposed_avg_C >= 160.0:")
print(matching_avg.head(3))

matching_max = df[df['T_unexposed_max_C'] >= (181.0 + 21.0)] # 202.0 C absolute for single point rise of 181 C
print("First row where T_unexposed_max_C >= 202.0:")
print(matching_max.head(3))
