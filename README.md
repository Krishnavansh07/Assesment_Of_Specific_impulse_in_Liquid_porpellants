# Assesment_Of_Specific_impulse_in_Liquid_porpellants
2. Specific Impulse Improvement in Liquid Rocket Engines

Idea: Specific impulse (Isp) tells you how efficiently an engine uses its propellant. This project calculates Isp from isentropic flow relations and checks the results with CFD, using the Vulcain-1 (Ariane 5) nozzle as the reference.

What was done
Wrote a Python tool that takes chamber pressure, chamber temperature, gamma, molar mass and the throat and exit areas, and returns exit Mach number, exit velocity, thrust and Isp.
Ran a parametric study at 100, 150 and 200 bar and 3000, 3500 and 4000 K.
Estimated the adiabatic flame temperature of N2O4/H2 (about 3608 K).
Simulated the Vulcain-1 nozzle in ANSYS Fluent and compared it with the hand calculations.
