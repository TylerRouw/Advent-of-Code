#include <iostream>
#include <fstream>
#include <map>
#include <chrono>

int main() 
{
    auto start = std::chrono::steady_clock::now();

    std::ifstream file("input");
    std::map<char,int> freq = {
        {'r', 0},
        {'o', 0},
        {'y', 0},
        {'g', 0},
        {'b', 0},
        {'v', 0}
    };
    char ch = ' ';
    std::string new_str = "";
    std::string walk = "roygbv";
    int diff = 0;
    int tot_diff = 0;
    int pos = 0;

    while(file >> ch)
        freq[ch]++;

    for(auto it = walk.rbegin(); it != walk.rend(); it++)
    {
        if (*it == 'r')
            new_str = std::string(freq[*it],*it) + new_str;
        else
            new_str += std::string(freq[*it],*it);   
    }

    for(char ch : new_str){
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

    std::chrono::duration<double,std::milli> elapsed =  end - start;
    std::cout << "Elapsed time: " << elapsed.count() << std::endl;
}