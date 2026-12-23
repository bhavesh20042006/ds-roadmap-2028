programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again."
}

print(programming_dictionary["Bug"])

# Adding a new key
programming_dictionary["loop"] = "The action of doing something again and again"

print(programming_dictionary)

# Changing an existing value
programming_dictionary["Bug"] = "I changed the definition."

print(programming_dictionary)

# Loop through dictionary
for key in programming_dictionary:
    print(key)
    print(programming_dictionary[key])

#wipe an existing dictionary 
programming_dictionary = {}
print(programming_dictionary)


student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
student_grades = {}
for student in student_scores:
    score = student_scores[student]
    if 91 <= score <= 100:
        student_grades[student] = "Outstanding"
    elif 81 <= score <= 90:
        student_grades[student] = "Exceeds Expectations"
    elif 71 <= score <= 80:
        student_grades[student] = "Acceptable"
    else:
        student_grades[student] = "Fail"
print(student_grades)


capitals = {
    "france" : "paris",
    "germany" : "berlin"
}

#nested list in dictionary
travel_log = {
    "france" : ["paris","little","dijon"],
    "germany" : ["stuttart", "berlin"]
}
print(travel_log["france"][0])


#nested list
nested_list =["a","b",["c","d"]]
print(nested_list[2][1])

#list in dictionary nested in dictionary
travel_logg = {
    "france": {
    "num_times_visited":8,
    "cities_visited" : ["paris","little","dijon"]
    },
    "germany" : {
        "cities_visited": ["stuttart", "berlin"],
        "total_visits" : 5
    },
}
print(travel_logg["germany"]["cities_visited"][0])


#bidding 
def find_highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_amount = bidding_record[bidder]
        if bid_amount > highest_bid:
            highest_bid = bid_amount
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}")


bids = {}
continue_bidding = True
while continue_bidding:
    name = input("What is your name?: ")
    price = int(input("What is your bid?: $"))
    bids[name] = price
    should_continue = input("Are there any other bidders? Type 'yes or 'no'.\n")
    if should_continue == "no":
        continue_bidding = False
        find_highest_bidder(bids)
    elif should_continue == "yes":
        print("\n" * 20)