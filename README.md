# Function Calculator
## Description:
Now that we have learned how to create functions, you are going to alter the design of your loop calculator.
I have provided you with an implementation of the loop calculator, but you may use your own version if you wish.
The calculator has been moved into the body of the ```main()``` function. Your job is to move each of the operations
calculations out of the main function and into their own.

Each of the functions should take 2 parameters ```a``` and ```b```. When you call the function, you will supply
your ```num1``` and ```num2``` variables as arguments like so:
```
add(num1, num2)
```

Additionally, you must use your ```add()``` and ```subtract()``` functions inside your ```multiply()``` and ```divide()```
function inplace of the regular operations.

## Steps:
1. Create your 4 functions
   1. Define 4 new functions at the top of the file.
      - ```add(a, b)```
      - ```subtract(a, b)```
      - ```multiply(a, b)```
      - ```divide(a, b)```
   2. Move each of the operations into their own function.
      - You will need to refactor the operations to use ```a``` and ```b``` rather than ```num1``` and ```num2```.
   3. Return the result of your calculations.
2. Add function calls to each of the operation inside the main function.
    - You will supply your function calls with ```num1``` and ```num2``` as arguments.
4. Store the results in variable(s)
5. Print the results

## Submission Instructions:
1. GitHub Codespaces
   - In the menu bar on the left side of the screen, left-click on the “Source Control” button 
   - In the “SOURCE CONTROL” panel, Write a comment for your changes. (For longer projects it is a good idea to write about the areas your worked on or bugs you fixed.)
   - Left-click on the dropdown arrow on the right side of the blue “Commit” button.
   - Left-click on the option “Commit & Push”
   - You may get a warning box saying “There are no staged changes to commit.”
   - Left-click the blue “Yes” button.
2. Go back to GitHub
   - Open the assignment repository
   - Left-click on the python file you want to submit.
   - On the right side of the screen left-click on the download button
3. On your computer
   - Open windows explorer
   - Left-click on “Downloads”  
   - Highlight the files to submit
   - Right-click on your files
      - Zip selection
   - Name the file with the following format:
      - lastname_firstname_assignmentname.zip
4. On Schoology
   - go to the assignment
   - Left-click “Submit Assignment”
   - Ensure that you are looking at the “Upload” tab
   - Drag and drop the lastname_firstname_assignmentname.zip file into Schoology
   - Left-click “Submit”

## Example Output:
```
This program provides the functionality of a four-function calculator.
The program will take two user-generated numbers and one of the four basic arithmetic operations
(addition, subtraction, multiplication, and division), then perform the desired operation on the
two numbers.

Please enter your first number on the line below.
3
Please enter your desired operation.
For addition please input: +
For subtraction please input: -
For multiplication please input: *
For division please input: /
*
Please enter your second number on the line below.
4

3 * 4 = 12

Preform another calculation? [y/N]
y

Please enter your first number on the line below.
7
Please enter your desired operation.
For addition please input: +
For subtraction please input: -
For multiplication please input: *
For division please input: /
/
Please enter your second number on the line below.
2

7 / 2 = 3R1

Preform another calculation? [y/N]
n

Thank you for using the four-function calculator.
```
