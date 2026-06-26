'''
This program is to visualize the rotation of a top, and find an angular frequency at which the top can rotate with a constant vertical angle (theta). To do this, it first calculates the potential energy (a fucntion of theta) for a range of theta values. Then it creates a graph of the potential energy vs theta. After that the program finds the minimum potential energy and the theta value corresponding with that. The program then takes that theta value and uses it to calculate the approximate and exact angular frequencies for that constant theta value.
'''

from math import pi, cos, sin
import matplotlib.pyplot as plt

# Define some global variables
L3 = 8
Lz = 10
lambda1 = 1
MgR = 1

def main():
    # The theta value to start calculating with
    initial_theta = 0.01
    final_theta = pi
    # Calculate potential energy values and create list for potential energy values
    # Also create a list for theta values
    a, b = get_potential_energy_values(initial_theta, final_theta)
    theta_list = a
    potential_energy_list = b
    # Create the graph using matplotlib
    graph_potential_energy(theta_list, potential_energy_list)
    # Find and print theta_0
    theta_0 = find_theta_0(theta_list, potential_energy_list)
    print(f'theta_0 = {theta_0:.3f}')
    # Calculate and print approximate precession rate
    approx_precession_rate = calc_approx_precession_rate(theta_0)
    print(f'The approximate precession rate at a constant angle theta_0 is {approx_precession_rate:.3f}')
    # Calculate and print precession rate
    precession_rate = calc_precession_rate(theta_0)
    print(f'The exact precession rate at a constant angle theta_0 is {precession_rate:.3f}')
    
def eff_potential_energy(theta):
    '''
    This funtion calculates the effective potential energy of the top using this formula:
    
                (Lz - L3cos(theta))^2            L3^2
    U_eff = ------------------------------ + ------------- + (MgR * cos(theta))
             2 * lambda_1 * (sin(theta))^2    2 * lambda_3
    
    where Lz = 10, L3 = 8, lambda_1 = 1, and theta is the inputted angle. M,g, and R are three constants 
    (mass, gravitational constant, and radius). We're making the units of each so that when they are 
    mulitiplied together, it equals 1. The second term in this equation is being ignored because it is constant
    and will disappear when we take the derivative. 
    
    Parameters: an angle (in radians)
    
    Return: the effective potential energy
    '''
    # Calculate the potential energy using the formula
    potential_energy = (((Lz - (L3 * cos(theta)))**2) / (2 * 1 * (sin(theta))**2)) + (MgR * cos(theta))
    return potential_energy

def get_potential_energy_values(initial_theta, final_theta):
    '''
    This function calls the eff_potential_energy function to calculate the potential
    energy for a range of theta values (two input values not included in the calculation).
    It also creases lists for both the theta values and potential energy values. 
    
    Parameters: lower bound for theta, upper bound for theta
    
    Return: list of all theta values, list of all potential energies
    '''
    # Create a list for potential energy values and theta values
    potential_energy_list = []
    theta_list = []
    # Set up for while loop
    theta = initial_theta
    while theta < final_theta:
        # Calculate potential energy for specific theta value
        potential_energy = eff_potential_energy(theta)
        # Append calculated value to potential energy list
        potential_energy_list.append(potential_energy)
        # Append theta value to the theta list
        theta_list.append(theta)
        # Change theta value for the next iteration`
        theta += 0.05
    return theta_list, potential_energy_list

def graph_potential_energy(theta_list, potential_energy_list):
    '''
    This function creates a graph with the potential energy values on the vertical axis
    and the theta values on the horizontal axis.
    
    Parameters: list of theta values, list of potential energy values
    
    Return: No return. Plots a graph
    '''
    # Resolution for the graph image
    plt.figure(dpi = 200)
    # Graph title
    plt.title('Effective Potential Energy vs Theta')
    # Axis labels
    plt.xlabel('Theta')
    plt.ylabel('Effective Potential Energy')
    # Create the graph
    plt.plot(theta_list, potential_energy_list)

# eff_potential_energy approaches infinity as theta approaches 0 and pi. In between 0 and pi,
# eff_potential_energy decreases, then increases again. This means there is going to be a theta value where
# eff_potential_energy is at a minimum, which is where the derivative of the eff_potential_energy equals 0
# and there is a stable equilibrium point. This means that if the top rotates at the angle theta_0 associated 
# with that potential energy, the rate of precession will be constant.

def find_theta_0(theta_list, potential_energy_list):
    '''
    This function finds and returns the theta value corresponding with the minimum potential energy.
    
    Parameters: all theta values and all potential energy values
    
    Return: the angle required to make precession rate constant
    '''
    # Initial minimum value
    min = 10000
    # Loop through the potential energy list
    for i in range(len(potential_energy_list)-1):
        # If the potential energy is less than the minimum...
        if potential_energy_list[i] < min:
            # Make it the minimum...
            min = potential_energy_list[i]
            # And save the index.
            index = i
    # Use the saved index to find the corresponding theta value
    theta_0 = theta_list[index]
    return theta_0

def calc_precession_rate(theta_0):
    '''
    This function calculates the exact precession rate using this formula:
    
               Lz - L3cos(theta)
    rate = -------------------------
           lambda_1 * (sin(theta))^2
           
    where Lz = 10, L3 = 8, lambda_1 = 1, and theta is the inputted angle
    
    Parameters: the angle required to make this precession rate constant
    
    Return: the precession rate
    '''
    # Calculate the precession rate using the formula
    precession_rate = (Lz - L3*cos(theta_0))/(1*((sin(theta_0))**2))
    return precession_rate

def calc_approx_precession_rate(theta_0):
    '''
    This function calculates the approximate precession rate using this formula:
    
             lambda_3 * omega_3
    rate = -----------------------
            lambda_1 * cos(theta)
            
    where lambda_3 * omega_3 = L3 = 8, lambda_1 = 1, and theta is the inputted angle.
    
    Parameters: the angle required to make this precession rate constant
    
    Return: the approximate precession rate
    '''
    # Calculate the approximate precession rate using the formula
    approx_precession_rate = L3 / (1*cos(theta_0))
    return approx_precession_rate

# Call to main protected by an if statement
if __name__ == '__main__':
    main()