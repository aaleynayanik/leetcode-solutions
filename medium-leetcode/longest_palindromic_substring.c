char* longestPalindrome(char* s) {
    int len = strlen(s);
    if (len == 0) return "";
    
    int max_start = 0;
    int max_length = 1;
    
    for (int left = 0; left < len; left++) {
        for (int right = left; right < len; right++) {
            int substring_len = right - left + 1;
            
            // Palindrome kontrolü
            bool is_palindrome = true;
            for (int i = 0; i < substring_len / 2; i++) {
                if (s[left + i] != s[right - i]) {
                    is_palindrome = false;
                    break;
                }
            }
            
            // En uzun palindrome'u güncelle
            if (is_palindrome && substring_len > max_length) {
                max_start = left;
                max_length = substring_len;
            }
        }
    }
    
    // Sonucu dinamik bellek ayırarak döndür
    char* result = (char*)malloc((max_length + 1) * sizeof(char));
    strncpy(result, s + max_start, max_length);
    result[max_length] = '\0';
    
    return result;
}