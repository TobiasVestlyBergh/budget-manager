# AI Disclosure

I used ChatGPT to help me understand the code, correct mistakes and explain things when I got stuck. It helped generate and improve parts of analysis.py, reports.py, validation.py, storage.py, test_analysis.py and test_validation.py. It also helped with the sample data and documentation.

I worked on the project step by step and used AI especially when I got stuck. I worked with the code in VS Code, tested the commands, checked the results and made corrections when something did not work. I also made sure that the code followed the material from our classes.

## Example 1 - Invalid Transactions

**Input:** A CSV file with duplicate IDs, an invalid date and invalid amounts.

**Expected:** The program should identify 4 invalid transactions and keep 1 valid transaction.

**Actual:** The program identified all 4 errors and kept 1 valid transaction.

**Correction:** No changes were needed after this test.

## Example 2 - Exporting Reports

**Input:** The command to export the monthly summary and category ranking.

**Expected:** Two CSV files should be saved in the reports folder.

**Actual:** The export first failed because the reports folder was in the wrong location.

**Correction:** I used ChatGPT to understand the error and moved the folder to the correct location. After running the command again, both CSV files were created.

## What I Learned

AI helped me understand how pandas works, especially groupby(), filtering and checking invalid data. I also learned how to handle errors and use automated tests to check if the results are correct.

After the final changes, all eight automated tests passed.