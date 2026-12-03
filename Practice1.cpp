#include <iostream>
# include <cmath>
using namespace std;

int main() {
    double base;
    double perp;
    double hypo;
    cout << "Enter value of base: ";
    cin >> base;
    cout<< "Enter value of perpendicular: ";
    cin >> perp;
    
    base = pow(base, 2);
    perp = pow(perp, 2);
    hypo = sqrt(base + perp);

    cout << "Value of hypotenuse is: " <<hypo;
    return 0;
}