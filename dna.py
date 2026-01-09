import csv
import sys

def main():
    # process of this task is
    # given files:-
    #      csv file which contain list of names of people with STR counts
    #      and a text file(sequences) which contains a sequences of DNA samples
    # step :- 1) open the csv file in read mode
    # step :- 2) read the csv file content into the memory
    # step :- 3) then our programme should open the DNA file an read its sequences into the memory
    # step :- 4)

    # TODO: Check for command-line usage
    if len(sys.argv) != 3:
        print("Please provide the command line input")
        sys.exit(1)

    # TODO: Read database file into a variable
    rows = []
    with open(sys.argv[1]) as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)

    # TODO: Read DNA sequence file into a variable
    with open(sys.argv[2], encoding="utf-8") as f:
        DNAString = f.read()

    # TODO: Find longest match of each STR in DNA sequence

    STRNames = reader.fieldnames  # it is storing STR into the list like ['names', 'AGAT', 'AGCT']
    STRNames.remove('name')       # removing the first variable of the list
    DNADictionary = {}

    for i in STRNames:
        DNADictionary[i] = longest_match(DNAString, i) # DNAString carrying the numbers of repeated particular STR like an 'AGAT'

    # TODO: Check database for matching profiles

    # rows contains data like -> person 1:- name =  alice, AGAT = 2, AATG = 8
    # DNADictionary contain data like -> AGAT -> 3 , AATG -> 4

    for people in rows:
        is_matched = True
        for j in STRNames:
            if int(people[j]) != DNADictionary[j]:
                is_matched = False
                break
        if is_matched == True:
            print(people['name'])
            exit()

    print("No match")

    return


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "substring" (a subset of characters) within sequence
        # If a match, move substring to next potential match in sequence
        # Continue moving substring and checking for matches until out of consecutive matches
        while True:

            # Adjust substring start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the substring
            if sequence[start:end] == subsequence:
                count += 1

            # If there is no match in the substring
            else:
                break

        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


main()
