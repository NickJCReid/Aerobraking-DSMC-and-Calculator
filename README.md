# Aerobraking-DSMC-and-Calculator

I ran SPARTA DSMC simulations of heating and drag for a 2D plate under hypersonic conditions around Earth and also coded a calculator using my values. 

## Results 
My results showed that as the density of the air increased, collisions cut the heating by considerably more than the drag. At Knudsen number (Kn) = 0.1 the heating coefficient (Ch) dropped by 59% compared to the collisionless model while the drag coefficient (Cd) only reduced by 14%. This is due to the particles creating a thick layer around the plate. This reduces the energy of the particles before they reach the plate whereas the pressure remains much the same, therefore the drag only changes slightly.

| Kn | Cd | Ch | Drag reduction | Heating reduction |
|---|---|---|---|---|
| 10 | 2.063 | 0.942 | 4% | 6% |
| 1.25 | 2.030 | 0.820 | 5% | 18% |
| 0.417 | 1.994 | 0.681 | 7% | 32% |
| 0.1 | 1.837 | 0.407 | 14% | 59% |

I found that collisions resulted in 16% less peak heating at 120 km than when collisions are ignored. This means the spacecraft can dip around 1.3 km deeper into the atmosphere with the same heating, while gaining 14% more braking per orbit.

## Validation
I validated my code by running Professor Berthet's conditions through my calculator code, which resulted in:
- Starting velocity: 10,191 m/s (paper: 10,191) 
- Change in velocity: 1.53 m/s (paper: 1.53) 
- Peak heating: 1,815 W/m^2 (paper: 1,814)

## Files
- The validation can be seen in `ProfessorBerthetPaperCheck.py`.
- The main calculator code can be found in `AerobrakingCalc.py`.
- A graph showing the spacecraft's behaviour due to aerobraking can be seen in `orbit.png`.
- A diagram of the gas density around the plate at Kn = 0.42 can be seen in `gas.png`.
- The libraries that need to be imported can be found in `requirements.txt`.
- For my SPARTA DSMC runs go to the `SPARTA` folder where `in.hyperbig` is Kn = 1.25.
- `Nicholas Reid - DSMC Flat Plate Study - Old.docx` is the report initially sent to Professor Sakai and Professor Berthet with a smaller box size.
- `Nicholas Reid - DSMC Flat Plate Study - New.docx` is a new, updated report, following Professor Berthet's feedback and also including the calculator work. (In progress)
- `DSMC SPARTA Results.xlsx` is the spreadsheet that I tracked values on throughout my SPARTA runs.

## How to Run
Run `pip install matplotlib numpy` to install the library then `python3 AerobrakingCalc.py`.

## Limitations
The limitations of this are that the plate is in 2D and only runs examples of a single orbit while also assuming the surface radiates 100% of its heat.

## References
The values for the density and heights were taken from Professor Berthet's "Analytical modelling of an aerobraking orbit" (2026), Table A.2.
