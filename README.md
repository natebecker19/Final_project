# Final_project
**By:** Nate Becker and Allen Solano-Rodriguez\
**Team Name:** EV

**Dataset:** The [Electric Vehicle Population Data](https://catalog.data.gov/dataset/electric-vehicle-population-data?from_hint=eyJzb3J0IjoicG9wdWxhcml0eSJ9) dataset contains a CSV file of every Battery Electric Vehicles (BEVs) and Plug-in Hybrid Electric Vehicles (PHEVs) that are currently registered in the state of Washington.

**Motivation:**
  Electric Vehicles are on the cutting edge of modern transportation, using clean energy. Through this project, we will explore how electric vehicles are being brought into daily life. The data we are using is Electric Vehicle Population Data [1] collected by the Washington State Department of Licensing. We are using Washington State as a small sample that might extend to the entire United States. The data was collected to determine which EV owners are eligible for Clean Alternative Fuel Vehicle rebates and to count and register electric vehicles. This data set can include the type of EV, model and make, and county; summing the data will give us the number of EVs, the range of EVs, and eligibility of EVs for Clean Alternative Fuel Vehicle (CAFV).
Selected Questions
[1] State of Washington - Electric Vehicle Population Data 

**Question 1:** Which model and make of EV is the most popular?\
**Answer for Question 1:** EVs manufactured by Tesla.\
**Justification/Proof of Concept for Question 1:** The dataset contains the make and model of each EV, such as a Tesla Model Y for example. By counting how many times a make and model of an EV appears and comparing it to other EVs, we can see which one is the most popular.

sum makes and models and compare them to eachother in a loop\
**Output/visualization:** list of top three most popular models and most popular makers of EVs
![Number_of_Vehicles.png](images/Number_of_Vehicles.png)
![Question1_Graph.png](images/Question1_Graph.png)
**Question 2:** Do counties with higher income have more EVs?\
**Answer for Question 2:** Yes, higher-income areas will have more electric vehicles as they tend to cost more money upfront.\
**Justification/Proof of Concept for Question 2:** The dataset assigns each EV with the country it’s located in, we can find out which counties have the highest numbers of EVs and then use another source of data to find out which counties have the highest income levels. Then by comparing the two sets of data, we can see if there is any correlation between the number of EVs in a county and the level of income the county has.

sum number of county entries to get a number of EVs per county then compare to income in counties\
**Output/visualization:** bar chart with two bars per county, EVs per capita and income percapita\
![Number_of_EVs_in_Counties.png](images/Number_of_EVs_in_Counties.png)

**Question 3:** What percent of the EVs are eligible for Clean Alternative Fuel Vehicle rebates from the state of Washington?\
**Answer for Question 3:** We’ve speculated that 75% of EVs are eligible for CAFV rebates.\
**Justification/Proof of Concept for Question 3:** The dataset contains a datapoint called “Clean Alternative Fuel Vehicle (CAFV) Eligibility” which tells us if an EV is eligible for CAFV rebates or not. Because every EV in the dataset includes the “Clean Alternative Fuel Vehicle (CAFV) Eligibility” datapoint, we can calculate and find the percentage of EVs that are CAFV eligible.


New (More complex questions)
Question 1: Is there a statistically significant difference in the average electric range of Battery Electric Vehicles and Plug-in Hybrid Electric Vehicles?

Answer for Question 1: Yes, I expect BEVs to have a significantly higher average electric range than PHEVs because BEVs rely entirely on electric power, while PHEVs typically have smaller batteries and also use gasoline.

Justification/Proof of Concept for Question 1: The dataset contains the electric range and vehicle type for each registered EV. We can separate the vehicles into BEV and PHEV groups, calculate the average electric range for each group, and perform an independent two-sample t-test to determine whether the difference in average range is statistically significant.

solving method:
independent 2-sample t-test
Output/visualization: A box plot comparing the electric ranges of BEVs and PHEVs, with the mean range of each group displayed.
   

Sum eligibility and divide by total\
**Output/visualization:** a percentage or a pie chart
![Pie_Chart.png](images/Pie_Chart.png)

Question 2: Does the number of registered EVs differ by county?
Answer: Counties with larger populations may have more registered electric vehicles. This question tests whether the number of registered EVs is significantly different across counties using only the Electric Vehicle Population dataset.
Justification / Proof of Concept
The dataset includes county information and records of registered electric vehicles. By counting the number of EVs in each county, we can compare EV registrations across counties without needing another dataset.

chi-square goodness-of-fit test
 top 5 richest counties by median household income
 Rank	County	Median household income
1	King County	$124,746
2	Snohomish County	$111,246
3	Kitsap County	$104,158
4	Pierce County	$99,564
5	Clark County	$97,536


**Results:**
The program when calculating the plot for Question 1 prints* the following text when running it:\
![Question1_Output.png](images/Question1_Output.png)\
*The text seen above is a screenshot taken of the text pasted on the Notepad app on a Windows PC, though the exact contents\
seen in the Notepad app is identical to what the program printed in Visual Studio Code.

The program also outputs this graph:\
![Question1_Graph.png](images/Question1_Graph.png)


**Conclusions:**\
As predicted, the most popular Electric Vehicle make in the state of Washington is a Tesla vehicle,\
with the Tesla Model Y as the most popular model of Tesla vehicles.

**Actions to be completed:**
tbd

**References/Source files:**
N/A
