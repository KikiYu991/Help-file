# Kimani Dyer, CSC 212, Project 1
# I had to use the textbook to write notes for the functions and the equations, to study the logic
# Learned more about the poplist() function 

def getdata(USPopulation):
    # Reads population data from a file and returns it as a list of integers
    with open(USPopulation, "r") as file:
        return [int(line.strip()) for line in file]

def putdata(data):
    # Prints out each value in a list
    for item in data:
        print(item)

def pop_change(poplist):
    # Computes annual population increase and returns a list of differences
    return [poplist[i] - poplist[i-1] for i in range(1, len(poplist))]

def main():
    filename = "USPopulation.txt"
    
    # Phase 1 & 2: Read data into a list and output it
    poplist = getdata(filename)
    print("Population Data:")
    putdata(poplist)
c    
    # Phase 3: Compute annual increases
    annual_increase = pop_change(poplist)
    print("Annual Population Increase:")
    putdata(annual_increase)
    print("\n")
    
    # Find highest and smallest population increase
    max_increase = max(annual_increase)
    min_increase = min(annual_increase)
    max_year = 1950 + annual_increase.index(max_increase) + 1
    min_year = 1950 + annual_increase.index(min_increase) + 1
    
    print(f"Highest increase: {max_increase} in {max_year}")
    print(f"Smallest increase: {min_increase} in {min_year}")
    print(f"Average increase: {sum(annual_increase) / len(annual_increase):.2f}")

# Run the program
if __name__ == "__main__":
    main()
