#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> arr = {10, 20, 30, 40, 50};

    cout << "Array elements: ";
    for (int val : arr) {
        cout << val << " ";
    }
    cout << endl;

    return 0;
}
