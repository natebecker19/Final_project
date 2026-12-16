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

**Solving method for Question 1:** Sum makes and models and compare them to eachother in a loop.\
**Output/visualization for Question 1:** list of top three most popular models and most popular makers of EVs
![Number_of_Vehicles.png](images/Question1_Graph.png)

**Question 2:** Is there a statistically significant difference in the average electric range of Battery Electric Vehicles and Plug-in Hybrid Electric Vehicles?

**Answer for Question 2:** Yes, I expect BEVs to have a significantly higher average electric range than PHEVs because BEVs rely entirely on electric power, while PHEVs typically have smaller batteries and also use gasoline.

**Justification/Proof of Concept for Question 2:** The dataset contains the electric range and vehicle type for each registered EV. We can separate the vehicles into BEV and PHEV groups, calculate the average electric range for each group, and perform an independent two-sample t-test to determine whether the difference in average range is statistically significant.

**Solving method for Question 2:** Independent 2-sample t-test\
**Output/visualization for Question 2:** A box plot comparing the electric ranges of BEVs and PHEVs, with the mean range of each group displayed.\
![Electric ranges of BEVs and PHEVs Box Plot](images/Question_2_Graph.png)

**Question 3:** Does the number of registered EVs differ by county?
**Answer for Question 3:** Counties with larger populations may have more registered electric vehicles. This question tests whether the number of registered EVs is significantly different across counties using only the Electric Vehicle Population dataset.
**Justification / Proof of Concept for Question 3:** The dataset includes county information and records of registered electric vehicles. By counting the number of EVs in each county, we can compare EV registrations across counties without needing another dataset.

**Solving method for Question 3:** Chi-square goodness-of-fit test

<pre>
<b>Additional Dataset:</b>
 Top 5 richest counties by median household income
 Rank   County            Median household income
 1      King County       $124,746
 2      Snohomish County  $111,246
 3      Kitsap County     $104,158
 4      Pierce County     $99,564
 5      Clark County      $97,536
</pre>

**Output/visualization for Question 3:**
![A Bar Graph showing Top 10 Counties by EV Registrations](images/Question_3_Graph.png)

**Results:**

Prior to printing output text or graphs for the three questions, the program will print a preview of the EV population\
dataset in a DataFrame form as seen below:
<pre>
  ------------------------------------------------------------------------------------------------------------------
Electric Vehicle Population Data dataset in the DataFrame form:
        VIN (1-10)     County  ...                                   Electric Utility    2020 GEOID
0       3FMTK3SU8P       King  ...       CITY OF SEATTLE - (WA)|CITY OF TACOMA - (WA)  5.303300e+10
1       JM3KKEHA8S   Thurston  ...                             PUGET SOUND ENERGY INC  5.306701e+10
2       5YJ3E1EB8J       King  ...      PUGET SOUND ENERGY INC||CITY OF TACOMA - (WA)  5.303303e+10
3       JHMZC5F12K     Island  ...                             PUGET SOUND ENERGY INC  5.302997e+10
4       1C4RJXN65R     Kitsap  ...                             PUGET SOUND ENERGY INC  5.303508e+10
...            ...        ...  ...                                                ...           ...
300137  5YJ3E1EA6T       King  ...      PUGET SOUND ENERGY INC||CITY OF TACOMA - (WA)  5.303303e+10
300138  5YJ3E1EA4R   Franklin  ...  BONNEVILLE POWER ADMINISTRATION||PUD NO 1 OF F...  5.302102e+10
300139  5YJ3E1EC5M  Snohomish  ...                             PUGET SOUND ENERGY INC  5.306105e+10
300140  1C4JJXR67P    Stevens  ...                  NO KNOWN ELECTRIC UTILITY SERVICE  5.306595e+10
300141  1C4RJYB67P    Spokane  ...  BONNEVILLE POWER ADMINISTRATION||AVISTA CORP||...  5.306301e+10

[300142 rows x 16 columns]
------------------------------------------------------------------------------------------------------------------
</pre>

**Question 1:**\
The program when calculating the plot for Question 1 prints the following text when running:
<pre>
  
Question 1: Which model and make of EV is the most popular?
------------------------------------------------------------------------------------------------------------------
Top 10 most popular electric vehicles:
 Rank       Make             Model  count
    1      TESLA           MODEL Y  66584
    2      TESLA           MODEL 3  38888
    3     NISSAN              LEAF  13382
    4      TESLA           MODEL S   7760
    5    HYUNDAI           IONIQ 5   7743
    6  CHEVROLET           BOLT EV   7598
    7      TESLA           MODEL X   7036
    8       FORD    MUSTANG MACH-E   6839
    9 VOLKSWAGEN              ID.4   6357
   10     TOYOTA RAV4 PRIME (PHEV)   5713
------------------------------------------------------------------------------------------------------------------
</pre>

The program also outputs this graph:\
![Question1_Graph.png](images/Question1_Graph.png)

**Question 2:**\
The program when calculating the plot for Question 2 prints the following text when running:
<pre>
  
Question 2: BEV vs PHEV Electric Range
------------------------------------------------------------------------------------------------------------------
Number of BEVs: 241840
Number of PHEVs: 58267
Average BEV range: 37.08 miles
Average PHEV range: 32.28 miles
T-statistic: 26.6997
P-value: 0.000000
Reject the null hypothesis.
There is a statistically significant difference in average range.
------------------------------------------------------------------------------------------------------------------
</pre>

The program also outputs this graph:\
![Question_2_Graph.png](images/Question_2_Graph.png)

**Question 3:**\
The program when calculating the plot for Question 3 prints the following text when running:
<pre>
  
Question 3: EV Registrations by County
------------------------------------------------------------------------------------------------------------------
EV registrations by county:
County
King                    143976
Snohomish                37803
Pierce                   25169
Clark                    18915
Thurston                 11043
Kitsap                   10383
Spokane                   8778
Whatcom                   7573
Benton                    4548
Skagit                    3596
Island                    3304
Yakima                    2201
Chelan                    2060
Clallam                   1897
Cowlitz                   1701
Jefferson                 1679
Mason                     1616
Lewis                     1439
San Juan                  1387
Franklin                  1380
Grant                     1300
Kittitas                  1241
Grays Harbor              1205
Walla Walla                892
Douglas                    718
Whitman                    633
Klickitat                  583
Okanogan                   506
Stevens                    432
Pacific                    393
Skamania                   318
Adams                      146
Asotin                     135
Pend Oreille               130
Wahkiakum                  107
Lincoln                    100
Ferry                       66
San Diego                   44
Columbia                    29
Fairfax                     28
El Paso                     21
Orange                      21
Maricopa                    20
Santa Clara                 18
Virginia Beach              18
Los Angeles                 15
Montgomery                  15
Riverside                   14
Hamilton                    14
District of Columbia        11
Lake                        11
Garfield                    10
Multnomah                    9
Duval                        9
Anne Arundel                 8
Suffolk                      8
Harris                       8
Bexar                        8
Chesapeake                   8
Travis                       7
Norfolk                      7
Alameda                      7
San Bernardino               7
Prince George's              7
Sarpy                        6
Clackamas                    6
San Mateo                    6
San Francisco                6
Ada                          6
Williamson                   6
Ventura                      6
Arlington                    6
Alexandria                   6
Macomb                       6
Prince William               5
Bell                         5
Shelby                       5
Kings                        5
Washington                   4
Frederick                    4
Kootenai                     4
Saratoga                     4
Cumberland                   4
Rockingham                   4
Sacramento                   4
Newport                      4
Solano                       4
Hillsborough                 4
Burlington                   4
San Joaquin                  4
Moore                        4
Middlesex                    4
Okaloosa                     4
Allegheny                    4
St. Mary's                   4
Broward                      4
Clay                         3
Pulaski                      3
Harford                      3
Madison                      3
Harnett                      3
Chatham                      3
Loudoun                      3
Chesterfield                 3
Collin                       3
Kern                         3
Richmond                     3
Placer                       3
Washoe                       3
St. Clair                    3
Bernalillo                   3
Hennepin                     3
Cook                         3
Miami-Dade                   3
Contra Costa                 3
Monterey                     3
New London                   3
Arapahoe                     3
Autauga                      3
Jackson                      2
Wake                         2
Lee                          2
Houston                      2
Portsmouth                   2
Hampton                      2
Boulder                      2
Clatsop                      2
James City                   2
Escambia                     2
Marin                        2
Laramie                      2
Berkeley                     2
York                         2
Polk                         2
Prince George                2
Deschutes                    2
Honolulu                     2
Camden                       2
Muscogee                     2
St. Charles                  2
Osceola                      2
St. Johns                    2
Maui                         2
Charles                      2
Yolo                         2
Greene                       2
Beauregard                   2
St. Louis                    2
Sarasota                     2
Sussex                       2
Allen                        2
Pinal                        2
Geary                        2
Howard                       2
Hoke                         2
Putnam                       1
Leavenworth                  1
Fulton                       1
Beaver                       1
Rutherford                   1
Hernando                     1
Butte                        1
Will                         1
Dallas                       1
Hudson                       1
Kane                         1
Fairfield                    1
Morris                       1
Gwinnett                     1
Bossier                      1
Kent                         1
Anoka                        1
DeKalb                       1
Pasco                        1
Dorchester                   1
Gallatin                     1
Milwaukee                    1
Rockwall                     1
Coryell                      1
Hampden                      1
Summit                       1
Santa Cruz                   1
Bannock                      1
Stanislaus                   1
Bergen                       1
Blaine                       1
Guam                         1
Curry                        1
Clinton                      1
Doña Ana                     1
Wayne                        1
Marion                       1
Stafford                     1
Routt                        1
Spartanburg                  1
Queens                       1
Berkshire                    1
Onondaga                     1
Washtenaw                    1
Volusia                      1
Knox                         1
Yavapai                      1
Fayette                      1
Pinellas                     1
Albemarle                    1
Newport News                 1
Sonoma                       1
Oldham                       1
Yuba                         1
Brown                        1
Minnehaha                    1
Carroll                      1
Harrison                     1
Yuma                         1
Davidson                     1
Dale                         1
Texas                        1
Hardin                       1
Fresno                       1
Orleans                      1
Manassas                     1
Onslow                       1
New York                     1
Ellis                        1
Hartford                     1
Denver                       1
Davis                        1
Tarrant                      1
Forsyth                      1
Pima                         1
Riley                        1
Hendricks                    1
Penobscot                    1
Alachua                      1
Baltimore                    1
Hunterdon                    1
Meade                        1
Manatee                      1
Bucks                        1
Nueces                       1
Durham                       1
Palm Beach                   1
Stark                        1
Essex                        1
Dane                         1
Baldwin                      1
Monroe                       1
Galveston                    1
Latah                        1
Currituck                    1
Richland                     1
Niagara                      1
Umatilla                     1
Medina                       1

Number of counties: 254
Total EV registrations: 300127
Expected registrations per county: 1181.60
Chi-square statistic: 19666432.2772
P-value: 0.000000
Reject the null hypothesis.
EV registrations are significantly different across counties.
------------------------------------------------------------------------------------------------------------------
</pre>

The program also outputs this graph:\
![Question_3_Graph.png](images/Question_3_Graph.png)


**Conclusions:**

**Question 1:**\
As predicted, the most popular Electric Vehicle make in the state of Washington is a Tesla vehicle,\
with the Tesla Model Y as the most popular model of Tesla vehicles. This extreme drop-off in the number of cars after the first two Tesla cars shows just how much of the EV market is dominated by Tesla.

**Question 2:**\
BEVs have a much larger range than PHEVs, which aligns with the prediction that the range of BEVs is greater than the range of PHEVs.

**Question 3:**\
The null hypothesis used for this test being rejected indicates that the number of EVs varies between counties and that counties with larger populations have more registered EVs, matching the prediction made for this question. This shows that the higher upfront cost but lower long-term cost appeals more to the richer counties and is more out of reach for lower-income counties

**Individual reflection:**\
Nate Becker:\
  The coding process for this project seemed fairly straightforward, just applying concepts we learned through the semester such as t-tests and the goodness-of-fit chi-square test. The results from our code didn't surprise me too much as Tesla is by far the biggest name and it makes sense that richer areas would have more EVs as they are often more luxury cars. I did, however, learn about the different types of electric vehicles and that certain EVs are eligible for tax exemption from the data set. If I had to do this project again, I would try and find more interesting questions to ask about the data set that could help me in everyday life, but I struggled to come up with those questions for this data set.
  I do feel like I learned a lot and my coding skills improved a lot from this course as when I came into this class I only really understood simple loops and if-else statements. This final project also helped us to work more efficiently in smaller groups as our group was only two people compared to the typical 3 or 4 for this project. Overall, this class and project helped me to improve my overall coding skills, even though we only focused on Python, and gave me experience working with and analysing large data sets.
  
Allen Solano-Rodriguez:\
  The process was for the most part pretty straightforward, with the vagueness of what dataset to choose and which questions are the right ones to ask being make made the process somewhat more challenging. The results aren't really surprising, Tesla is the most well known EV manufacturer in America, BEVs have larger batteries than PHEVs which in turn means longer range while on battery, and counties with more wealthy people tend to have more EVs and those wealthier people are more willing to buy one. It was interesting learning about what type of EVs exist and what pros and cons they have, I also didn't know how many car brands outside of Tesla make EVs. If I had to do this again I probably would've tried to see if there was a better way to analyze the dataset with more interesting questions. I feel like my coding skills have improved, and my understanding of statistics has also been greatly expanded. I'm still struggling with time management and procrastination but I've been able to improve my abilities to minimize these issues whenever possible. It's nice seeing the final product (the program) work and produce its own meaningful data after all the effort that was put into it.
  
**References/Source files:**
(https://catalog.data.gov/dataset/electric-vehicle-population-data?from_hint=eyJzb3J0IjoicG9wdWxhcml0eSJ9) 
