# Prison Escape Data Analysis

This analysis is based on data scraped from the Wikipedia page:  
[List of helicopter prison escapes](https://en.wikipedia.org/wiki/List_of_helicopter_prison_escapes).

## Files Generated

1. **prison.csv**
   - The raw dataset directly scraped from Wikipedia.
   - Contains columns: `Date`, `Prison name`, `Country`, `Escapee(s)`, `Outcome`, `Details`.

2. **prison_clean.csv**
   - A cleaned version of the dataset.
   - The `Details` column was removed for simplicity.

3. **prison_final.csv**
   - A further modified dataset.
   - Includes transformations such as column renaming (e.g., `Prison name` → `Prison`) or filtering by country.

4. **prison_modified.csv**
   - A dataset created for demonstration purposes.
   - The `Details` column was dropped.
   - A new column `Failed` was added to indicate escape failure (default: `No`).

## Purpose of Multiple Files

- **prison.csv**: Keep the original structure for reference.   
- **prison_modified.csv**: Demonstrate adding a new feature/column (`Failed`) for potential analysis.

## Next Steps

- Perform statistical analysis (e.g., number of escapes per country, per decade).  
- Visualize escape trends over time.  
- Use the `Failed` column to compare successful vs failed attempts.

