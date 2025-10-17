#include <iostream>
using namespace std;

int main() {
    double stakeAmount, winMultiplier;
    char result;

    cout << "Enter your stake amount: ";
    cin >> stakeAmount;

    cout << "Enter win multiplier (e.g. 2 for double): ";
    cin >> winMultiplier;

    cout << "Did you win or lose? (w/l): ";
    cin >> result;

    if (result == 'w' || result == 'W') {
        double winnings = stakeAmount * winMultiplier;
        cout << "Congratulations! You won: " << winnings << endl;
    } else if (result == 'l' || result == 'L') {
        cout << "Sorry, you lost your stake of: " << stakeAmount << endl;
    } else {
        cout << "Invalid input." << endl;
    }

    return 0;
}