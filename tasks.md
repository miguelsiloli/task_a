**A. Price Analytics Expert**

**A1. Price Analysis**

Analyse prices of properties in three cities: Hong Kong, Montreal, and Barcelona.
Assume that three people will stay for one week. Based on this assumption, calculate the price per person per night, including any additional charges such as cleaning fee etc.

Create box plots for five property types - Apartment, Guesthouse, Hostel, House, Townhouse - for each city, mark the range of prices per person per night, make sure to include min and max prices, mark the median and the range where 50 % of prices lie. 

The delivered assignment should have three components: 1. any assumptions and decisions made at the beginning. 2. one graph with 15 box plots where each box plot corresponds to a rating category and contains the distributions for the three cities side by side for comparison. 3. result analysis and interpretation (250-350 words).

**A2. Query Pipeline Analysis**

You will calculate the accommodation prices in New York per property type. You are only interested in those properties that have all of the following: Wifi, Hair dryer, 24-hour check-in, Air conditioning, Bed linens. 

Among the selected properties, distinguish between two categories:
    
        A. Wheelchair-friendly properties, defined as those that include at least one of the following amenities: Elevator, Ground floor access, Wheelchair accessible, Wide doorway, Disabled parking spot; 
        B. Family-friendly properties, defined as those that include at least one of the following amenities: Crib, Family/kid friendly, Stair gates, Table corner guards.

Assume that three people will stay for one week. Based on this assumption, the aggregation pipeline should calculate the price per person per night, including any additional charges such as cleaning fee, extra person fee, child fee, or other applicable fees. Calculate the prices for both groups of properties, and both customer categories (wheelchair-, and child-friendly). Transform the output into easy-to-read comparison table.

Create visual with box plots for five most numerous property types for each category (wheelchair- and family-friendly cases side-by-side) on x-axis, and range of prices per person per night on y-axis. Include Median, interquartile range (50% of cases), min/max, outliers.

As this query will be regularly run on this subset, use 'explain' function, to analyse which sequence of pipeline stages, indexes (if any), and any other methods improve your query performance. Output a table with metrics like execution time, docs examined, keys examined, stage, memory, etc to compare raw pipeline query and improved query after you apply different methods to optimize it.

The delivered assignment should have three components: 1. any assumptions and decisions made at the beginning, e.g. data interpretation. 2. visual with 10 box plots (5 types * 2 categories). 3. table with comparison metrics of before and after query performance. 4. result analysis and interpretation (max 200 words).

**A3. Analytical Price Suggestion**

A number of properties in the collection are missing prices. Analyse those properties, define similar properties where the price exists, and suggest a specific value to the hosts of properties without prices. You can choose to consider property type, location, host details, number of rooms and/or bathrooms, amenities, house rules, etc that indicate the type of clients that those properties attract. 

Another possible avenue to define similar properties could be to analyze the raw reviews using sentiment analysis external to mongodb (e.g. chatgpt can assess the sentiment of review text), and add additional attributes that help you define similar properties. The method and attributes you use to suggest the price is up to you. Keep a clear record of how you did it (a short description before the calculation cell).

As the result, each property that was missing a price should have a new field 'price_suggestion' with a value, all assumptions made and calculation elements considered should be listed, described, and explained clearly. 

Considering only the suggested prices, create box plots for five property types - Apartment, Guesthouse, Hostel, House, Townhouse - for Hong Kong, Montreal, and Barcelona city, mark the range of prices per person per night, make sure to include min and max prices, mark the median and the range where 50 % of prices lie. 

The delivered assignment should have three components: 1. any assumptions and decisions made at the beginning, e.g. reference properties used to estimate suggested price. 2. one graph with 15 box plots where box plots are grouped by property type (not by city). 3. result analysis and interpretation (250-350 words).