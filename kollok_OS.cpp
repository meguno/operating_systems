#include "kollok_OS.h"

void Menu() {
	cout << "\nTasks:";
	cout << "\n1. Print first n factorials;";
	cout << "\n2. Delete duplicates from container;";
	cout << "\n3. End program";
	cout << "\nChoose one of them: ";
}
void Fact() {
	int n;
	
	cout << "Enter n (to print first n factorials): ";
	cin >> n;
	
	cout << "The first n factorials: ";
	vector<int> result = factN(n);
	for (int i = 0; i <= n; i++) {
		cout << result[i] << " ";
	}
}
void Del_dupls() {
	int n, elem;
	
	cout << "Enter the size of array: ";
	cin >> n;
	vector<int> arr;
	vector<int> result;

	cout << "Enter the elements of array: ";
	for (int i = 0; i < n; i++) {
		cin >> elem;
		arr.push_back(elem);
	}
	result = del_duplicates(arr);

	cout << "New array without duplicates: ";
	for (int i = 0; i < result.size(); i++) {
		cout << result[i] << " ";
	}
}

int main() {
	int choose;

	do {
		Menu();
		cin >> choose;

		switch (choose) {
		case 1:
			Fact();
			break;
		case 2:
			Del_dupls();
			break;
		case 3:
			cout << "Stop program" << endl;
			break;
		default:
			cout << "Wrong input!" << endl;
		}
	}
	while (choose != 3);
	
	return 0;
}