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
