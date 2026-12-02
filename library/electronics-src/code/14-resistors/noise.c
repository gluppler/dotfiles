/* Thermal noise, v = sqrt(4 k T R B), the same for every resistor of one value whatever it is made
   of; and current noise, which flows only while a direct voltage is across the part and is rated as a
   noise index in dB: microvolts of noise per volt of DC, in each decade of frequency. */
#include <math.h>
#include <stdio.h>

int main(void)
{
    double k = 1.380649e-23, T = 300.0; /* Boltzmann's constant, J/K; and room temperature, K */
    printf("thermal noise at 300 K, as a voltage in series or a current in parallel:\n");
    const double rs[] = {50.0, 1e3, 10e3, 100e3, 1e6};
    for (int i = 0; i < 5; i++) {
        double density = sqrt(4 * k * T * rs[i]);
        printf("  %9.0f ohm: %7.3f nV/rtHz, %7.3f pA/rtHz, %7.3f uV rms over 20 kHz\n", rs[i], density * 1e9,
               sqrt(4 * k * T / rs[i]) * 1e12, density * sqrt(20e3) * 1e6);
    }
    double volts = 10.0, r = 100e3, f1 = 10.0, f2 = 10e3;
    double decades = log10(f2 / f1);
    double thermal = sqrt(4 * k * T * r * (f2 - f1));
    printf("100 kohm with %.0f V across it, %.0f Hz to %.0f Hz, %.0f decades: thermal noise %.3f uV rms\n", volts, f1,
           f2, decades, thermal * 1e6);
    const char *kinds[] = {"thick film", "thin film", "metal foil"};
    const double indices[] = {-10.0, -30.0, -40.0};
    for (int i = 0; i < 3; i++) {
        double per = pow(10, indices[i] / 20); /* uV of noise per V of DC, per decade */
        double excess = per * 1e-6 * volts * sqrt(decades);
        double total = sqrt(thermal * thermal + excess * excess);
        printf("  %-10s, index %.0f dB = %.4f uV/V: current noise %.3f uV, total %.3f uV rms\n", kinds[i], indices[i],
               per, excess * 1e6, total * 1e6);
    }
    return 0;
}
