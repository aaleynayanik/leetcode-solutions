#include <string.h>
#include <stdio.h>

int lengthOfLongestSubstring(char* s) {
    int map[128] = {0}; 

    int max_length = 0;
    int left = 0;
    int len = strlen(s);

    for (int right = 0; right < len; right++) {
        char currentChar = s[right];

        while (map[currentChar] == 1) {
            map[s[left]] = 0;
            left++;
        }

        map[currentChar] = 1;
        
        if (right - left + 1 > max_length) {
            max_length = right - left + 1;
        }
    }

    return max_length;
}