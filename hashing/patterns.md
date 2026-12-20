# Patterns
## Top K Frequent Elements
For this problem, since they are asking for the most K frequent elements, we should be consider counting with hash values since we are not allowed to sort the array or the counts themselves. Also we should use the bucket sort because if we consider it, the total number of counts a list can have is its length so we use that fact and use the indexes of the list to act as our count indicators. We add numbers to the corresponding counts inside that list. Time: O(n)

## Product of Array Except Self
For this problem, since the problem asks for the product of all numbers in an array except itself, this is a prefix and suffix problem where we can get the total product of all numbers in an array excep itself by multiplying the prefix product and the suffix product of all numbers except it in that index position. Time: O(n)

## Encode and Decode
This one was super confusing because I did not remember the delimiter pattern where we had to use # as a delimiter and add the count afterwards. Time: O(n)

## Longest Consecutive Sequence
For this problem, I chose to use the set to hash all the numbers first and use that set to loop over its items,
For each item, I check whether this item has been counted or not. If its not counted yet, I start counting. Time: O(n)

## Valid Sudoku
For this problem, we have to use hash tables to keep track of what numbers are inside which rows, columns and which boxes. We can get the box number of a num by doing (row // 3, col // 3). Time: O(n x n) if n is 9 and O(N) if N is 81

## Reverse String
To reverse a string in place, the best thing to do would be to swap the characters starting at the outer edge and move our way in. Two pointers with collision seems like the best fit for it. Time: O(n), Space: O(1)

## Valid Palindrome
Since a palindrome is a string that reads the same forward and backwards, we need to check if the characters are the same from the edge and move our way in. Two pointers with collision seems like a good fit. One thing we must be careful is that a valid palindrome string can also contain characters that are not numbers or letters so we must account for them and maintain symmertry between the left and right pointers. We do this by skipping any characters that are not alphanumeric on both pointers. Since we compare the characters at the two pointers, skipping these characters would not result in asymmertry and the check remains the same. Time: O(n), Space: O(1)

## Two Sums II
For this problem, since the array is sorted in an non-decreasing order, in order to check if two numbers add up to a target number, we can use two pointers with collision because we can compare if the current_sum of the two numbers at the ends are lesser than or greater than the target number. If lesser, we just need to move the left pointer which points to the least highest number in the array and if its greater, we move the right pointer which points to the highest number in the array. For a total sum that is less than the target number, we can safely move on to the next number on the left side that has a slightly higher value because this left pointer number combined with the highest possible right pointer number and yet the sum is less than the target so no combination with this number at the left pointer is a solution for the target. This way, we can work out which pair of numbers add up to a target. Time: O(n), Space: O(1)

## Container with Most Water
We want to find the amount of water that can be trapped between two walls of an array. That is just area so we want something with a high wall with a good amount of width but water can only go as far as the least highest wall between two wall. We use two pointer with collision again because we want to get the width as well. We just need to remember the width between the pointers and which wall is the currently the lowest out of two. We just find the area between the two and we check if its higher than the current highest area. Time: O(n), Space: O(1)

## Trapping Rain Water

Since we want to know how much water can be held between point A and point B, and sum all of these held water, we should use a two pointer solution.
How much water can a bar/slot trap depends on the walls on its left and right. Specifically it depends on the least highest wall between the two walls since the container cannot be slated and stays horizontal.
So how do we actually use the two pointers to measure how much water can be trapped in an elevation map?
We can consider calculating how much water can be held between the current left and right pointers but that would involve some complex logic where we can make mistakes if we just assume the left or right wall is the highest.
A better way to just  individually calculate how much water can be held on each individual bar. We let the pointers start from each end and remember their highest seen bar. We start the move from bar to bar comparing whether if the left or the right wall is higher. If the right wall is higher, we calculate how much water can be held there by deducting the current bar's height from the left's highest seen wall because at the bar, the highest amount of water can be held is the least highest wall of the two walls minus the current bar's height. If the left wall is higher, we repeat the same process from the right. We do this until the left and the right pointers meet in the middle. Time: O(n), Space: O(1)

## Move Zeroes
The problem request an in-place modification of the array and the best way to do that would be two pointers moving the same direction. For read pointer, reads each num in the list and writes it to the current write pointer if its not zero. The two pointers move forward on different rules, the write pointer never moves if the read number is not zero, maintaining the current index of the non-zero numbers in the array. We use a while loop to write the zeroes after the non-zeroes at the end. Time: O(n), Space: O(1)

## Remove Duplicates from Sorted Array
Since this is a sorted array and we want to do the in-place modification where we remove dupes, the same two pointer solution with read/write same direction works. Time: O(n), Space: O(1)

## Squares of a Sorted Array
For this, since we are also considering negative numbers whoose squares can become positive and be bigger than the sqaures of the numbers on the right, we must constantly compare the edge numbers and only add the highest number out of the two to the new array starting from the back. For this, we need to two pointers to start from the edges of the squared list and work our way in, doing it until they are equal so that we add that last number that has nothing to compare itself against. We track where to add at the sorted squares array by doing the index from the back of the list. Time: O(n), Space: O(1)

## Merge Sorted Array
In this case, since its sorted, we could merge the two num arrays by running running a pointer for each of them (parraell pointers) and we can do this from the start or the end if we can use a new array to store the values. We must do this in-place by replacing the n amount of zeroes and sort all the m+n numbers inside nums1. Since the extra space of n zeroes are placed at the end of nums1, we should start doing the sorting from the back starting with the comparison of the highest numbers from each of the lists and we work until a list is n numbers are inserted or an array is depleted. In this case, if nums1 is depleted, we just need to dump the rest of nums2 to the front of nums1. And if nums2 is depleted, since we have done n insertions for both cases, nums1 is already sorted. Time: O(m + n), Space: O(1)
- The inital gap is n so when the main loop finishes, we are left with two possibilities:
- 1. The items in nums2 has run out, that means that the gap is 0 and since nums1 is m + n, current_index is now equal to l so there is no need to copy or do anything
- 2. The items in nums1 run out and nums2 remains so we go over the remaining gap and replace the nums1 items by looping with r.


## Is Subsequence
Since we have two strings that we need to check in parellel, the parellel two pointers are good enough. For moving the pointer in s, we only do that when we have a matching character in t while we move the t pointer in every iteration of the loop. Time: O(n), Space: O(n)

## Valid Palindrome II
We need to use two pointers with collision twice, one for checking the palindrome once, and the check may end if its a palindrome but if it doesn't, we need to run the check on the left side and the right side again but by skipping one character on each side respectively. Time: O(n), Space: O(1)

## 3Sums
We need to use both looping and two pointers for this. We set the initial number with the looping and we set the two pointers from that index, and use collision to find triplet with that fixed number that will result in a zero. We skip any duplicates numbers on the fixed number as well as the left and right and we append each unique triplet for each fixed number. Time: O(n^2)
Space: O(n)