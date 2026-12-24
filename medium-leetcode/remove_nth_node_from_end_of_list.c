/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* removeNthFromEnd(struct ListNode* head, int n) {
    int length = 1;
    struct ListNode *tmp = head;

    while (tmp->next != NULL) {
        tmp = tmp->next;
        length += 1;
    }

    if (n == length) {
        head = head->next;
    }

    else {
        struct ListNode *prev = head;

        int step = 1;

        while (step < length - n) {
            prev = prev->next;
            step += 1;
        }

        struct ListNode* removed = prev->next;

        prev->next = removed->next;
    }


    return head;
}