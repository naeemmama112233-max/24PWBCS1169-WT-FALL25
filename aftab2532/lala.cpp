#include <iostream>
#include <vector>
#include <cmath>
using namespace std;

int main() {
    vector<int> arr = {12, 15, 20, 25, 30};

    if (arr.empty()) {
        cout << "Array is empty.\n";
        return 0;
    }

    int maxVal = arr[0], minVal = arr[0], sum = 0;
    for (int val : arr) {
        maxVal = max(maxVal, val);
        minVal = min(minVal, val);
        sum += val;
    }

    double avg = static_cast<double>(sum) / arr.size();
    double stdDev = 0.0;

    for (int val : arr) {
        stdDev += pow(val - avg, 2);
    }
    stdDev = sqrt(stdDev / arr.size());

    cout << "Max: " << maxVal << endl;
    cout << "Min: " << minVal << endl;
    cout << "Average: " << avg << endl;
    cout << "Standard Deviation: " << stdDev << endl;

    return 0;
}
