#include "factorial.h"

int fact(int n) {
	if (n == 0) {
		return 1;
	}

	return n * fact(n - 1);
}

vector<int> factN(int n) {
	vector<int> result;
	int count = 0;
	while (count <= n) {
		result.push_back(fact(count));
		count++;
	}

	return result;
}