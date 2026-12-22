import pandas as pd
df = pd.read_csv("Projects/CFDME-2025-041_Ocotillo_WUI/Validation/E119_companion_sim_results.csv")
# T_unexposed_avg_C reaches 139 C rise above 21 C ambient = 160 C absolute
# Let's check values around 160 C
print(df[df['T_unexposed_avg_C'] >= 159.0].head(10))
