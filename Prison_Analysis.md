## Helicopter Prison Escape Analysis



Here i'm trying to explain what i have understand about this project.



Global Prison Escape Patterns: Understanding Escapees and Success Rates Through Data Analysis

##### 

##### 1\. **Importing Python libraries**

  

import requests

from bs4 import BeautifulSoup

from datetime import datetime

import matplotlib as mpl, matplotlib.pyplot as plt, matplotlib.colors as mcolors

%matplotlib inline

from collections import defaultdict

import re

import pandas as pd

import unicodedata

import numpy as np



**Explanation of Each Import**



###### **1.1 requests**



* Used to send HTTP requests and fetch web pages.
* In this project, it retrieves the Wikipedia page containing prison escape data.



###### **1.2 BeautifulSoup (from bs4)**



* Parses the HTML content fetched by requests.
* Helps in navigating and extracting specific elements (like <table> tags).



###### **1.3 datetime**



* Provides tools for handling dates and times.
* Essential for converting string dates into structured datetime objects.



###### **1.4 matplotlib (mpl, pyplot, colors)**



* matplotlib → base plotting library.
* pyplot (plt) → used for creating plots (line charts, bar charts).
* colors (mcolors) → provides color utilities for customizing graphs.



###### **1.5 %matplotlib inline**



* A Jupyter Notebook magic command.
* Ensures that all plots appear inside the notebook instead of opening a separate window.

###### 

###### **1.6 defaultdict (from collections)**



* A dictionary subclass that assigns default values for missing keys.
* Useful for counting or grouping data without extra checks.



###### **1.7 re**



* Python’s regular expressions module.
* Useful for extracting numbers (like prisoner counts) or cleaning text.



###### **1.8 pandas (pd)**



* The core library for handling tabular data.
* Converts scraped HTML tables into DataFrames for easy manipulation.



###### **1.9 unicodedata**



* Used for Unicode character handling.
* Helps normalize prison names (removing accents, diacritics).



###### **1.10 numpy (np)**



* Provides numerical operations and array handling.
* Often used alongside Pandas for calculations.



##### **2. Extracting Data into Pandas DataFrame**



This code scrapes the Wikipedia page on Helicopter Prison Escapes, extracts the relevant table, and converts it into a structured Pandas DataFrame.



Step 1: Downloads the web page using requests.



Step 2: Parses HTML with BeautifulSoup to locate all <table> elements.



Step 3: Loops through tables to find the one containing "Date" and "Prison name" in the header row.



Step 4: Extracts table rows (<tr>), cleans text with .strip(), and stores them in a list.



Step 5: Prints the header row and first 2 rows of data for inspection.



Step 6: Converts the extracted data into a Pandas DataFrame with proper column headers.



Step 7: Saves the dataset into a CSV file named prison.csv.



##### **3. Temporal Analysis**



###### **3.1 How many prison escapes occurred each year? Are there any notable trends or patterns over time?**



* Temporal Analysis of Prison Escapes
* The code converts the Date column into datetime format, handling invalid entries as NaT.
* Extracts the Year from each valid date and stores it in a new column.
* Counts the number of escapes that occurred per year using value\_counts() and orders them chronologically.
* Produces a year-wise frequency table of prison escapes, enabling identification of temporal patterns and trends over time.



###### **3.2 Are there specific months or days of the week when prison escapes are more likely to happen?**



* Monthly Analysis of Prison Escapes
* Converts the Date column into datetime format and extracts the Month.
* Counts the number of escapes for each month and organizes them in chronological order.
* Maps numeric months to their corresponding month names (Jan–Dec).
* It produces a month-wise frequency table of prison escapes, allowing identification of seasonal or monthly patterns.



###### **3.3 Day-of-Week Analysis of Prison Escapes**



* Extracts the day of the week from the Date column and counts escapes for each day.
* Renames numeric day indices into weekday labels (Mon–Sun).
* Creates a pie chart showing the percentage distribution of escapes across the week.
* Provides a clear visualization of which days are more or less common for prison escapes.



##### **4. Geographical Analysis**



###### **4.1 Which countries have the highest number of recorded prison escapes?**



* Geographical Analysis of Prison Escapes
* In the code it Counts the number of recorded escapes grouped by Country.
* Identifies and lists the top 10 countries with the highest frequency of prison escapes.
* Produces a ranked summary of countries, enabling comparison of escape prevalence across regions.



##### **5. Success Analysis**



###### **5.1 What is the overall success rate of prison escapes in the dataset?**



* Success Analysis of Prison Escapes
* The code analyzes the success rate of recorded prison escape attempts using the Succeeded column.
* It calculates both absolute counts (Yes/No) and percentages, giving a complete view of outcomes.
* The output includes:



&nbsp;    Total escape attempts recorded in the dataset.

&nbsp;    Number and percentage of successful escapes (Yes).

&nbsp;    Number and percentage of failed escapes (No).


* This summary provides insight into the likelihood of success for helicopter prison escapes, helping to understand whether most attempts were effective or if security measures often prevented them.
* The analysis serves as a key performance indicator for evaluating the overall effectiveness of prison escape attempts across different years, countries, and contexts.



##### **6. Escapee Analysis**



###### **6.1 What is the average number of escapees per incident?**



* Escapee Analysis of Prison Escapes
* Calculates the number of escapees per incident by splitting entries in the Escapee(s) column (comma-separated names).
* Determines the count of individuals involved in each escape attempt.
* Computes the average number of escapees per incident across the entire dataset.
* Produces a single metric that reflects whether escapes typically involve individual prisoners or groups of multiple escapees, offering insight into the scale of these incidents.



###### **6.2 Who are the hardened escape inmates?**



* Hardened Escape Inmates
* Processes the Escapee(s) column by splitting multiple names, removing missing values, and normalizing entries.
* Expands the dataset so each escapee is represented individually.
* Counts how many times each person appears in the dataset.
* Identifies persistent escapees who attempted multiple helicopter prison escapes.
* Produces a ranked list of repeat offenders, highlighting the most determined or “hardened” inmates.



###### **6.3 Recurrent Escapee Analysis**



* Configures Pandas to display longer text for better readability.
* Selects key columns (Escapee(s), Succeeded, Prison name, Date, Country) for focused reporting.
* Identifies repeated escapees by counting occurrences of names in the Escapee(s) column.
* Filters the dataset to include only those incidents involving these recurrent escapees.
* Produces a refined DataFrame (duplicated\_df) highlighting details of each attempt (success/failure, prison, date, country).
* Final output presents “The Unstoppable” — inmates with multiple helicopter escape attempts, along with contextual details of their repeated escapes.



##### **Findings:**



* **Repeat Escapees Exist:** Some prisoners have attempted multiple escapes, indicating patterns of persistence and planning.
* **Success Rates Vary by Prison:** Certain facilities show higher success rates for escape attempts, suggesting differences in security measures.
* **Global Distribution:** Prison escapes occur worldwide, but some countries have a higher frequency of reported escapes.
* **Unusual Escape Methods:** Helicopter-assisted escapes and other high-profile methods are rare but noteworthy, highlighting creativity and risk in escape planning.
* **Trends Over Time:** Escape attempts and success rates have fluctuated over the years, showing periods of increased activity.



##### **Conclusion:**



Helicopter Prison Escapes Analysis



This project systematically explored helicopter prison escapes by scraping, cleaning, and analyzing data from Wikipedia. The analysis provides insights into when, where, and how these incidents occurred, as well as the success rates and key individuals involved.



**Temporal Trends:** Escapes first appeared in the 1970s, peaked between the 1980s–2000s, and have shown a decline in recent decades, likely due to stronger security measures.

**Seasonality \& Timing:** Escapes occur across different months and days, with no single dominant pattern, but some clustering hints at strategic timing.

**Geographical Patterns:** Certain countries report higher numbers of helicopter-assisted prison escapes, indicating localized vulnerabilities.

**Success Rates:** A notable proportion of attempts succeeded, but failures highlight the effectiveness of evolving prison security systems.

**Escapee Dynamics:** On average, most incidents involved a small number of prisoners, though some group escapes occurred.

**Persistent Escapees:** A few “hardened” inmates made multiple attempts, underscoring determination and adaptability despite recapture.



Helicopter prison escapes, while rare, represent high-risk, high-ingenuity attempts that expose gaps in prison security. Over time, improved surveillance and restrictions on aerial access appear to have reduced their frequency. However, repeated offenders and occasional recent cases show that this phenomenon, though declining, has not disappeared entirely.


