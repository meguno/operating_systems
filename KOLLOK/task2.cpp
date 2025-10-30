#include "task2.h"

vector<int> del_duplicates(vector<int> arr) {
	vector<int> result;
	int count = arr[0];
	sort(arr.begin(), arr.end());
	for (int i = 1; i < arr.size(); i++) {
		if (count != arr[i]) {
			result.push_back(count);
			count = arr[i];
		}
	}
	result.push_back(count);

	return result;
}