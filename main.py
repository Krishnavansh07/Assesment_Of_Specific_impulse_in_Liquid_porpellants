import math
from scipy.optimize import brentq
import sys 
def area_ratio_function(Me, E, gamma):
    ratio = ( (2/(gamma+1)) * (1 + (gamma-1)/2 * Me**2) ) ** ( (gamma+1) / (2*(gamma-1)) )
    calculated_E = (1/Me) * ratio
    return calculated_E - E
Pc = float(input("Chamber pressure Pc (Pa): "))
Tc = float(input("Chamber temperature Tc (K): "))
gamma = float(input("Gamma: "))
Mm = float(input("Molar mass of compound: "))
At = float(input("Throat area At (m^2): "))
Ae = float(input("Exit area Ae (m^2): "))
g0 = 9.81
R = 8314.46/Mm
print(f"Calculated Specific Gas Constant R (J/kg.K) = {R:.4f}")
E = Ae / At
try:
    Me = brentq(area_ratio_function, 1.0 + 1e-6, 10.0, args=(E, gamma))
except ValueError:
    print("\nERROR: Could not find a supersonic Mach number for the given expansion ratio and gamma.")
    Me = float('nan')
    sys.exit()
Te = Tc / (1 + (gamma - 1)/2 * Me**2)
Pe = Pc * (1 + (gamma - 1)/2 * Me**2) ** (-gamma / (gamma - 1))
rho = Pe / (R * Te)
Ve = Me * math.sqrt(gamma * R * Te)
mdot = Ve * Ae * rho
print("\n--- Ambient Environment Selection ---")
print("1: Sea Level (Pa = 101325 Pa)")
print("2: Vacuum (Pa = 0)")
Pa_choice = input("Enter choice (1 or 2): ").strip()
if Pa_choice == '1':
    Pa = 101325.0
    Pa_label = "Sea Level"
elif Pa_choice == '2':
    Pa = 0
    Pa_label = "Vacuum (Pa = 0)"
else:
    print("Invalid choice. Defaulting to Sea Level (101325 Pa).")
    Pa = 101325.0
    Pa_label = "Sea Level (Default)"
F = mdot * Ve + (Pe - Pa) * Ae
Isp = F / (mdot * g0)
c_star = Pc * At / mdot
print("\n=== RESULTS ===")
print(f"Ambient Environment Used: {Pa_label}")
print("Specific Gas Constant R (J/kg.K) =", f"{R:.4f}")
 