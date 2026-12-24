int findNumbers(int* nums, int numsSize) {
    int even_pcs = 0;
    for (int i = 0; i <= numsSize -1 ; i++){
        int num = nums[i];
        int digit_number = 0;
        while (num != 0){
            num /= 10;
            digit_number++;
        }
        if (digit_number % 2 == 0){
            even_pcs++;
        }
    }
    return even_pcs;
}