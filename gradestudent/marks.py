import sys

# Check if user provided command-line arguments
if len(sys.argv) > 1:
    print("User provided input values:")
    script_name = sys.argv[0]
    
    # Convert all arguments except script name into integers
    scores = list(map(int, sys.argv[1:]))

else:
    print("No input given -- using default values:")
    script_name = sys.argv[0]
    scores = [50, 60, 70, 80, 90]   # default scores

# Calculations
total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

# Display output
print("Script Name:", script_name)
print("Scores:", scores)
print("Sum of Scores:", total)
print("Average of Scores:", average)
print("Maximum Score:", maximum)
print("Minimum Score:", minimum)