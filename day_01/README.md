# Day 1

## Challenge 1
*Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?*

**Thought process:**
1. Read the file containing the list of IDs. This is simple enough, we can use the built-in `open()` function to read the file line by line. One thing to note is that each line in the file will contain a single ID, so we can use the `rstrip()` method to remove any whitespace characters from the end of each line.
2. Count the occurrences of each ID. We can use a dictionary to store the counts, where the keys are the IDs and the values are the counts. We can iterate through the list of IDs and update the counts in the dictionary accordingly. Important thing - The IDs are strings, so we need to convert them to integers before we can perform any arithmetic operations on them.
3. Sort the dictionary by the counts in descending order. We can use the `sorted()` function to sort the dictionary items by the counts, and then convert the sorted items back into a dictionary. This will give us a new dictionary where the keys are the IDs and the values are the counts. In order to sort the dictionary by the counts, we can use a lambda function as the key for the `sorted()` function. The lambda function will take an item from the dictionary (which is a tuple of the form `(key, value)`) and return the value (the count) for that item. We can then use the `reverse=True` argument to sort the items in descending order.
4. Get the three most common IDs. We can use the `keys()` method of the dictionary to get a list of the keys (the IDs), and then use slicing to get the first three keys from that list. This will give us a list of the three most common IDs.
5. Multiply the three most common IDs together. We can use the `int()` function to convert the IDs from strings to integers, and then use the `*` operator to multiply them together. This will give us the final result, which is the product of the three most common IDs.

## Challenge 2
*What do you get if you multiply together the three IDs which appear least often?*

**Thought process:**

1. Almost similar approach till sorting the dictionary. This time we will not use `reverse=True` argument in the `sorted()` function, so that we can sort the items in ascending order. After that we will get the first three keys from the sorted dictionary and multiply them together to get the final result.
