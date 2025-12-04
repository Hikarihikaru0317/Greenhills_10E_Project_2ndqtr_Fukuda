# clubs information
from pyscript import display # type: ignore
from pyscript import document # type: ignore

# 1. swimming club
swimming_club = {
    'name': 'Swimming Club',
    'description':'a club for swimming',
    'meeting_time':'5:00-7:00m PM',
    'location':'pool',
    'club_moderator': 'John Doe',
    'number_of_member':'30'
} 

# display(swimming_club, target="output")


#2. baseball club
baseball_club = {
    'name': 'Baseball Club',
    'description':'a club for baseball',
    'meeting_time':'3:00-:800m PM',
    'location':'ground',
    'club_moderator':'Syohei Ohtani',
    'number_of_member':'40'
}
# display(baseball_club, target="output")

#3.computer club
computer_club = {
    'name': 'Computer Club',
    'description':'a club for computering',
    'meeting_time':'4:00-6:00m PM',
    'location':'room 123',
    'club_moderator': 'Charles Babbage',
    'number_of_member':'25'
}

# display(computer_club, target="output")

def displayClubInfo(e):
    clubSelectEl = document.getElementById("clubs")
    selectedClub = clubSelectEl.value

    outputDiv = document.getElementById("output")

    if selectedClub == "swimming_club":
        outputDiv.innerHTML = "<div id='club_info'>" \
        "<p> Name:" + swimming_club["name"] + "</p> " \
        "<p>" + swimming_club["description"] + "</p> " \
        "<p>" + swimming_club["meeting_time"] + "</p>" \
        "<p>" + swimming_club["location"] + "</p> " \
        "<p>" + swimming_club["club_moderator"] + "</p>" \
        "<p>" + swimming_club["number_of_member"] + "</p>" \
        "</div>"
        # display(swimming_club, target="output")
    
    if selectedClub == "baseball_club":
        outputDiv.innerHTML = "<div id='club_info'>" \
        "<p> Name:" + baseball_club["name"] + "</p> " \
        "<p>" + baseball_club["description"] + "</p> " \
        "<p>" + baseball_club["meeting_time"] + "</p>" \
        "<p>" + baseball_club["location"] + "</p> " \
        "<p>" + baseball_club["club_moderator"] + "</p>" \
        "<p>" + baseball_club["number_of_member"] + "</p>" \
        "</div>"
     
        # display(baseball_club, target="output")
    
    if selectedClub == "computer_club":
        outputDiv.innerHTML = "<div id='club_info'>" \
        "<p> Name:" + computer_club["name"] + "</p> " \
        "<p>" + computer_club["description"] + "</p> " \
        "<p>" + computer_club["meeting_time"] + "</p>" \
        "<p>" + computer_club["location"] + "</p> " \
        "<p>" + computer_club["club_moderator"] + "</p>" \
        "<p>" + computer_club["number_of_member"] + "</p>" \
        "</div>"
        # display(computer_club, target="output")
    
    return