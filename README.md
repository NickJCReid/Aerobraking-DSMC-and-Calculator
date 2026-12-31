# Aerobraking-DSMC-and-Calculator

I ran SPARTA DSMC simulations of heating and drag for a 2D plate under hypersonic conditions around Earth and also coded a calculator using my values. 

## Results 
I found that collisions resulted in 16% less peak heating at 120 km than when collisions are ignored. This means the spacecraft can dip around 1.3 km deeper into the atmosphere with the same heating, while gaining 14% more braking per orbit.

## Validation
I validated my code by running Professor Berthet's conditions through my calculator code, which resulted in:
- Starting velocity: 10191 m/s (paper: 10191) 
- Change in velocity: 1.53 m/s (paper: 1.53) 
- Peak heating: 1815 W/m^2 (paper: 1814).

## Files
- The validation can be seen in `ProfessorBerthetPaperCheck.py`.
- The main calculator code can be found in `AerobrakingCalc.py`.
- A graph showing the spacecraft's behaviour due to aerobraking can be seen in `orbit.png`.
- The libraries that need to be imported can be found in `requirements.txt`.

## How to Run
Run `pip install matplotlib numpy` to install the library then `python3 AerobrakingCalc.py`.

## Limitations
The limitations of this are that the plate is in 2D and only runs examples of a single orbit while also assuming the surface radiates 100% of its heat.

## References
The values for the density and heights were taken from Professor Berthet's "Analytical modelling of an aerobraking orbit" (2026), Table A.2.
