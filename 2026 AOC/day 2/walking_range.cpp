#include <fstream>
#include <string>
#include <iostream>
#include <chrono>

int main()
{
    auto start = std::chrono::steady_clock::now();
    std::ifstream file("input");

    char ch = ' ';
    std::string walk = "roygbv";
    int pos = 0;
    int diff = 0;
    int tot_diff = 0;

    while(file >> ch){
        if(walk.find(ch) != std::string::npos)
        {
            int new_pos = walk.find(ch);
            if (new_pos <= pos)
                diff = walk.length() - pos + new_pos;
            else
                diff = new_pos - pos;

            tot_diff += diff;
            pos = new_pos; 
        }
    }
    std::cout << tot_diff << std::endl;

    auto end = std::chrono::steady_clock::now();

    std::chrono::duration<double, std::milli> elapsed = end - start;

    std::cout << "Elapsed time: " << elapsed.count() << " ms" << std::endl;
}