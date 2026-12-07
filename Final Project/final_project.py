"""
The complete program.
"""
import sys
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

"""
This section of the program opens and reads the dataset.
"""
def parse_data(file_path):

    # opens and reads the csv file,
    # turns it into a pandas DataFrame,
    # and uses exception handling as a safeguard
    try:
        dataframe = pd.read_csv(file_path)
    except FileNotFoundError:
        print('File ', file_path, ' not found. Exiting program.')
        sys.exit(-1)

    return dataframe

"""
This section of the program answers Question 1:

Question 1: Which model and make of EV is the most popular?

Answer for Question 1: EVs manufactured by Tesla.

Justification/Proof of Concept for Question 1: The dataset contains the make and model of each EV,
such as a Tesla Model Y for example. By counting how many times a make and model of an EV appears
and comparing it to other EVs, we can see which one is the most popular.

Solving Method: Create a new dataframe, iterate through the dataset to determine what are the most
popular make and models of electric vehicles, and plot it.
"""
def most_popular_vehicles (dataframe, n = 10):
    """
    A function that finds the most popular EVs in the dataset.
    "n" is how many spots are in the list, so "n = 10" would
    create the top 10 most popular electric vehicles list. "n"
    has a default value set to 10, but it can be overridden. 
    """

    # creates a new dataframe that consists of the top n vehicles
    # based on how many exist in the original dataframe
    most_popular_electric_vehicles = (
        dataframe[["Make", "Model"]]
        .value_counts()
        .nlargest(n)
        .reset_index()
    )

    # adds "Rank" as a regular column at position 0
    most_popular_electric_vehicles.insert(0, "Rank", range(1, len(most_popular_electric_vehicles) + 1))

    # for ui purposes
    line = "-" * 114
    print(line)
    print("\nQuestion 1: Which model and make of EV is the most popular?")
    print(line)
    # prints the top n most popular cars list while hiding the index
    print(f"Top {n} most popular electric vehicles:")
    print(most_popular_electric_vehicles.to_string(index = False))

    return most_popular_electric_vehicles

def plot_ev_bar_graph (dataframe):

    # counts how many vehicles are present in the dataframe
    n = len(dataframe)

    # creates lists to define data
    vehicles = []
    num_of_vehicles = []

    # creates variables for the for loop
    vehicle = None
    num_of_vehicle = None

    # iterates through the dataframe to add the list of vehicles into the
    # vehicles list, and the number of said vehicle in the num_of_vehicles list
    for i, row in dataframe.iterrows():
        vehicle = f"{row["Make"]} {row["Model"]}"
        num_of_vehicle = row["count"]
        vehicles.append(vehicle)
        num_of_vehicles.append(num_of_vehicle)

    # creates a new canvas (figure) in Matplotlib
    # and sets its dimensions to 8 inches wide and 5 inches tall
    plt.figure(figsize=(9, 6))

    # creates the bar graph
    plt.barh(vehicles, num_of_vehicles)

    # adds the title and axis labels
    plt.title(f"Top {n} most popular electric vehicles:")
    plt.xlabel("Number of Electric Vehicles")
    plt.ylabel("Electric Vehicle Model")

    # flips the y-axis so the most popular vehicle is at the top
    plt.gca().invert_yaxis()

    # automatically adjusts subplot parameters so that plots fit cleanly
    # within the figure area without overlapping, makes the plot look nicer
    plt.tight_layout()

    # display the graph
    plt.show()

"""
This section of the program answers Question 2:

Question 2: Is there a statistically significant difference in the average electric
range of Battery Electric Vehicles and Plug-in Hybrid Electric Vehicles?

Answer for Question 2: Yes, I expect BEVs to have a significantly higher average
electric range than PHEVs because BEVs rely entirely on electric power, while PHEVs
typically have smaller batteries and also use gasoline.

Justification/Proof of Concept for Question 2: The dataset contains the electric range
and vehicle type for each registered EV. We can separate the vehicles into BEV and PHEV
groups, calculate the average electric range for each group, and perform an independent
two-sample t-test to determine whether the difference in average range is statistically
significant.

Solving Method: Independent 2-sample t-test Output/visualization: A box plot comparing
the electric ranges of BEVs and PHEVs, with the mean range of each group displayed.
"""
def compare_ev_ranges(dataframe):
    """
    Compares the electric range of BEVs and PHEVs using
    an independent two-sample Welch's t-test.
    """

    # Select the electric vehicle type and electric range columns
    range_data = dataframe[["Electric Vehicle Type", "Electric Range"]].copy()

    # Convert electric range to numeric values
    range_data["Electric Range"] = pd.to_numeric(
        range_data["Electric Range"], errors="coerce"
    )

    # Remove rows with missing range or vehicle type
    range_data = range_data.dropna()

    # Separate BEVs and PHEVs
    bev_ranges = range_data[
        range_data["Electric Vehicle Type"].str.contains(
            "Battery Electric Vehicle", case=False
        )
    ]["Electric Range"]

    phev_ranges = range_data[
        range_data["Electric Vehicle Type"].str.contains(
            "Plug-in Hybrid Electric Vehicle", case=False
        )
    ]["Electric Range"]

    # Calculate the average electric range for each group
    bev_mean = bev_ranges.mean()
    phev_mean = phev_ranges.mean()

    # Perform an independent two-sample t-test
    # Welch's test does not assume equal population variances
    t_statistic, p_value = stats.ttest_ind(
        bev_ranges,
        phev_ranges,
        equal_var=False
    )

    # Print the results
    print("\nQuestion 2: BEV vs PHEV Electric Range")
    print("-" * 114)
    print(f"Number of BEVs: {len(bev_ranges)}")
    print(f"Number of PHEVs: {len(phev_ranges)}")
    print(f"Average BEV range: {bev_mean:.2f} miles")
    print(f"Average PHEV range: {phev_mean:.2f} miles")
    print(f"T-statistic: {t_statistic:.4f}")
    print(f"P-value: {p_value:.6f}")

    # Determine whether the difference is statistically significant
    alpha = 0.05

    if p_value < alpha:
        print("Reject the null hypothesis.")
        print("There is a statistically significant difference in average range.")
    else:
        print("Fail to reject the null hypothesis.")
        print("There is not a statistically significant difference in average range.")

    # Create a box plot comparing the two groups
    plt.figure(figsize=(8, 6))

    plt.boxplot(
        [bev_ranges, phev_ranges],
        tick_labels=["BEV", "PHEV"],
        showmeans=True
    )

    plt.title("Electric Range Comparison: BEVs vs PHEVs")
    plt.ylabel("Electric Range (miles)")
    plt.xlabel("Electric Vehicle Type")
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()

    return t_statistic, p_value

"""
This section of the program answers Question 3:

Question 3: Does the number of registered EVs differ by county?

Answer for Question 3: Counties with larger populations may have more registered electric
vehicles. This question tests whether the number of registered EVs is significantly different
across counties using only the Electric Vehicle Population dataset.

Justification/Proof of Concept for Question 3: The dataset includes county information and records
of registered electric vehicles. By counting the number of EVs in each county, we can compare EV
registrations across counties without needing another dataset.

Solving Method: Chi-square goodness-of-fit test.

Additional Dataset:
Rank	County	            Median household income
1	    King County	        $124,746
2	    Snohomish County	$111,246
3	    Kitsap County	    $104,158
4	    Pierce County	    $99,564
5	    Clark County	    $97,536
"""
def analyze_ev_counties(dataframe):
    """
    Counts EV registrations by county and performs a
    chi-square goodness-of-fit test.
    """

    # Remove records without a county
    county_data = dataframe["County"].dropna()

    # Count the number of EVs registered in each county
    county_counts = county_data.value_counts()

    # Calculate the expected number of EVs per county
    # under the assumption that registrations are evenly distributed
    expected_count = county_counts.sum() / len(county_counts)

    # Perform the chi-square goodness-of-fit test
    chi_statistic, p_value = stats.chisquare(
        f_obs=county_counts,
        f_exp=[expected_count] * len(county_counts)
    )

    # Print the results
    print("\nQuestion 3: EV Registrations by County")
    print("-" * 114)
    print("EV registrations by county:")
    print(county_counts.to_string())

    print(f"\nNumber of counties: {len(county_counts)}")
    print(f"Total EV registrations: {county_counts.sum()}")
    print(f"Expected registrations per county: {expected_count:.2f}")
    print(f"Chi-square statistic: {chi_statistic:.4f}")
    print(f"P-value: {p_value:.6f}")

    # Determine whether registrations differ significantly
    alpha = 0.05

    if p_value < alpha:
        print("Reject the null hypothesis.")
        print("EV registrations are significantly different across counties.")
    else:
        print("Fail to reject the null hypothesis.")
        print("There is not enough evidence that registrations differ across counties.")

    # Plot the 10 counties with the most EV registrations
    top_counties = county_counts.nlargest(10).sort_values()

    plt.figure(figsize=(9, 6))
    plt.barh(top_counties.index, top_counties.values)

    plt.title("Top 10 Counties by EV Registrations")
    plt.xlabel("Number of Registered EVs")
    plt.ylabel("County")
    plt.tight_layout()
    plt.show()

    return chi_statistic, p_value

"""
The code below executes the entire program.
"""
if __name__ == "__main__":
    '''
    Executes the program
    '''
    # for ui purposes
    line = "-" * 114

    # reads the data, returns it as a dataframe after calling "parse_data()"
    EVPD_DataFrame = parse_data("Final Project/data/electric_vehicle_population_data.csv")
    # and then prints it
    print(line)
    print("Electric Vehicle Population Data dataset in the DataFrame form:")
    print(EVPD_DataFrame)

    # creates a variable to store a new dataframe that shows
    # the top n (default = 10) most popular electric vehicles
    most_popular_evs = most_popular_vehicles(EVPD_DataFrame)

    # plots the top n most popular evs dataframe 
    plot_ev_bar_graph(most_popular_evs)

    # for ui purposes
    print(line)

    # Add code here to call functions written to answer the other two questions
    # Answer Question 2: Compare BEV and PHEV electric ranges
    compare_ev_ranges(EVPD_DataFrame)

    # for ui purposes
    print(line)

    # Answer Question 3: Analyze EV registrations by county
    analyze_ev_counties(EVPD_DataFrame)

    # for ui purposes
    print(line)
