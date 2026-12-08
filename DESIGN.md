Design

For Practice 2, I used pandas to analyse the transactions. I decided to check the data before doing the calculations, because invalid amounts, dates or duplicate IDs could give wrong results. The program only uses valid transactions and does not change the original CSV file.

I also decided to keep the code in different Python files to make it easier to understand. The analysis.py file handles the validation and calculations, while reports.py handles the terminal commands and exporting the results.

I chose this structure because it makes the code easier to test and fix if something goes wrong.