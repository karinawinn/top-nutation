from top_nutation import eff_potential_energy, calc_precession_rate, calc_approx_precession_rate
from pytest import main, approx
from math import pi

def test_eff_potential_energy():
    assert eff_potential_energy(pi/12) == approx(39.516, abs=0.001)
    assert eff_potential_energy(pi/6) == approx(19.738, abs=0.001)
    assert eff_potential_energy(pi/4) == approx(19.570, abs=0.001)
    assert eff_potential_energy(pi/3) == approx(24.500, abs=0.001)
    assert eff_potential_energy(pi/2) == approx(50.000, abs=0.001)
    assert eff_potential_energy((2*pi)/3) == approx(130.167, abs=0.001)
    assert eff_potential_energy((3*pi)/4) == approx(244.430, abs=0.001)
    assert eff_potential_energy((5*pi)/6) == approx(572.262, abs=0.001)
    assert eff_potential_energy((11*pi)/12) == approx(2344.710, abs=0.001)
    
def test_calc_precession_rate():
    assert calc_precession_rate(pi/12) == approx(33.926, abs=0.001)
    assert calc_precession_rate(pi/6) == approx(12.287, abs=0.001)
    assert calc_precession_rate(pi/4) == approx(8.686, abs=0.001)
    assert calc_precession_rate(pi/3) == approx(8.000, abs=0.001)
    assert calc_precession_rate(pi/2) == approx(10.000, abs=0.001)
    assert calc_precession_rate((2*pi)/3) == approx(18.667, abs=0.001)
    assert calc_precession_rate((3*pi)/4) == approx(31.314, abs=0.001)
    assert calc_precession_rate((5*pi)/6) == approx(67.713, abs=0.001)
    assert calc_precession_rate((11*pi)/12) == approx(264.638, abs=0.001)
    
def test_calc_approx_precession_rate():
    assert calc_approx_precession_rate(pi/12) == approx(8.282, abs=0.001)
    assert calc_approx_precession_rate(pi/6) == approx(9.238, abs=0.001)
    assert calc_approx_precession_rate(pi/4) == approx(11.314, abs=0.001)
    assert calc_approx_precession_rate(pi/3) == approx(16.000, abs=0.001)
    assert calc_approx_precession_rate((2*pi)/3) == approx(-16.000, abs=0.001)
    assert calc_approx_precession_rate((3*pi)/4) == approx(-11.314, abs=0.001)
    assert calc_approx_precession_rate((5*pi)/6) == approx(-9.238, abs=0.001)
    assert calc_approx_precession_rate((11*pi)/12) == approx(-8.282, abs=0.001)
    

# Call the main function that is part of pytest so that the
# computer will execute the test functions in this file.
main(["-v", "--tb=line", "-rN", __file__])