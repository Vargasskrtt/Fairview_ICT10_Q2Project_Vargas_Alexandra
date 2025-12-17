# main.py
# this stores the Volleyball Varsity club info and displays it.

# its a Club dictionary
club = {
    "Name": "Volleyball Varsity",
    "Description": "A competitive team for students passionate about volleyball and athletic excellence.",
    "Meeting Time": "Every Wednesday, 3:00–5:00 PM",
    "Location": "OBMC Quadrangle",
    "Club Moderator": "Coach Adrian Ruiz",
    "Number of Members": 25
}

# this functions to show the club info
def show_club_info():
    print("Club Information:")
    print("Name:", club["Name"])
    print("Description:", club["Description"])
    print("Meeting Time:", club["Meeting Time"])
    print("Location:", club["Location"])
    print("Club Moderator:", club["Club Moderator"])
    print("Number of Members:", club["Number of Members"])

# this will run the function
show_club_info()