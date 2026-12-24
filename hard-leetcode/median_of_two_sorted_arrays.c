double findMedianSortedArrays(int* nums1, int nums1Size, int* nums2, int nums2Size) {
    int ptr1 = 0;
    int ptr2 = 0;
    
    int len = nums1Size + nums2Size;
    int nums3[len]; 
    int index = 0;

    while (ptr1 < nums1Size || ptr2 < nums2Size) {
        if (ptr1 < nums1Size && (ptr2 >= nums2Size || nums1[ptr1] < nums2[ptr2])) {
            nums3[index++] = nums1[ptr1++];
        } else {
            nums3[index++] = nums2[ptr2++];
        }
    }

    if (len % 2 == 0) {
        return (double)(nums3[(len/2)-1] + nums3[len/2]) / 2.0;
    } else {
        return (double)nums3[len/2];
    }
}