#Calculating manning activity coefficient (inside membrane)
from membrane_toolkit.core.manning import get_activity_coefficient_manning

#Input parameters
xi = 1.1 #Manning parameter
C_fix = -12.5  #Concentration of fixed charges in mol/L water absorbed
Cs = 2 #Concentration of mobile salt inside the polymer in mol/L water absorbed
type = "mean" #Specifies whether the counter-ion, co-ion, or the mean ionic activity coefficient is returned. Valid arguments are 'counter', 'co', and 'mean'. Defaults to 'mean' if not specified.
nu_counter = 1 #Stoichiometric coefficient of the counter-ion in the parent salt
nu_co = 1 #Stoichiometric coefficient of the co-ion in the parent salt
z_counter = 1 #Net charge, including sign, of the counter-ion
z_co = -1 #Net charge, including sign, of the co-ion

gamma_manning = get_activity_coefficient_manning(xi, C_fix, Cs, type, nu_counter, nu_co, z_counter, z_co)

print("Activity coefficient:", gamma_manning)

#Calculating activity coefficient of solutions using Pitzer equations