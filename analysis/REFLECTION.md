# Written Reflection

## Assumptions (Question, Assumption, Risk)

1. Assumption 1
   - **Question:** What is considered low stock?
   - **Assumption:** I would assume anything below 3 would be considered low stock.
   - **Risk:** If the assumption is wrong I would check it by verifying with shareholders and then change up the conditional statement to correctly validate if it item is low stock.
2. Assumption 2
   - **Question:** What should I do with an item without a category?
   - **Assumption:** I should create a new category maybe called unlabeled.
   - **Risk:** It might skew data if there are items that are supposed to belong to a category that are missing.

## The 3+ edge cases you found and handled


1. In the data on line 141, "ADD,Basketballs,,Equipment" was missing a quantity. In my validate lines function I did a conditional statement that checks if there is a quantity field if the line is an ADD or REMOVE command.
2. In the data on line 147 "ADD,Dri-Fit T-Shirts (M),five,Apparel" has the word five instead of the number. In my validate lines function I have an error handler that after it validates that there is a field for quantity it will handle an error and return a print of it's not a number.
3. In the data on line 283, "add,Yoga Mats,5,Equipment" there was a lowercase command called "add". In my get_command function. I used a casefold() function to recognize a command regardless of capitalization.

## Function scope

A variable in my function is a local variable that only exists in the function compared to a global variable outside of a function which any piece of code in the file can see and use. If every variable were visible everywhere it can cause important variable to be overwritten which can mess up counts of different things.

## Search complexity: linear scan vs. dict lookup

I used a dictionary so it would be easy for find_item to call on an item named. This would be 0(1) because the item is named and wouldn't have to do a linear scan. This cuts to runtime down by a lot because if the dataset grows 100x for example, it would be easier to call on the item instead of going through 40,000 rows.

## AI-assisted edge-case discovery

I would ask AI to go through the data and check for additional edge cases. Then I would ask AI to point them out for me. With the info AI provides me, I would go into the data and verify that I can point them out as well.

## One real AI prompt, checked

```text
Look at /Users/Marcy_Student/Documents/Python-Sporting-Goods-Inventory-Tracker/data/SOURCE.md and show me all the edge cases in my data/athletic_transactions.txt file. For each one, give me the line number, the exact line from the file, and a short explanation of what makes it an edge case.

Example: Line 141 — ADD,Basketballs,,Equipment — The quantity is missing because there’s nothing between the two commas after Basketballs.

Use that format for the rest of the edge cases.
```

- **Technique:** I used context by giving the file path so my AI can read through the file.
- **What came back:** It came back with all edge cases it found and what line.
- **How I checked it:** I compared the AI result with me looking at the actual file and validating that it is a real edge case I can look through.
- **What the check showed:** It showed me the examples of the edge cases for example, in line 328 it showed that ADD was spelt incorrectly. 
