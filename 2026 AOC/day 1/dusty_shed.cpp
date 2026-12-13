#include <iostream>
#include <fstream>
#include <string>
#include <unordered_map>
#include <chrono>
#include <vector>
#include <algorithm>

int main()
{
    auto start = std::chrono::steady_clock::now();

    std::ifstream file("input_large.txt");
    std::unordered_map<int,int> freq; 
    std::vector<int> top_nums = {};
    std::vector<int> bot_nums = {};

    int num = 0;
    while(file >> num){
        freq[num]++;
    }

    std::vector<std::pair<int,int>> sorted_freq(freq.begin(), freq.end());

    sort(sorted_freq.begin(), sorted_freq.end(), [](auto a, auto b) {return a.second > b.second;});

    for(int i = 0; i < 3; i++)
    {
        top_nums.push_back(sorted_freq[i].first);
        bot_nums.push_back(sorted_freq[sorted_freq.size() - 1 - i].first);
    }

    std::cout << "Most frequent: ";
    for(int x : top_nums)
        std::cout << x << " ";

    std::cout << "\nLeast frequent: ";
    for(int x : bot_nums)
        std::cout << x << " ";

    std::cout << std::endl;

    auto end = std::chrono::steady_clock::now();

    std::chrono::duration<double, std::milli> elapsed = end - start;

    std::cout << "Sort time: " << elapsed.count() << " ms" << std::endl;

    return 0;
}