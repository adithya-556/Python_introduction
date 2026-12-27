event_name = input("enter event name: ")
registration_fee = 250.00
participants = ["Ravi","priya","kiran"]
event_date = (28,12,2026)
departments = {"CSE","ECE","CSE","EEE"}
participant_details = {
    "Name":"Ravi",
    "Age":20,
    "department":"CSE"
}
registration_status = True
certification_id = None
# replacing suresh with rahul
participants.append("arjun")

#replace kiran with rahul
participants[2] = "rahul"
print(f"Departments : {departments}")
participant_details["Age"]=21
total_participants_len = len(participants)
Total_registration_revenue = total_participants_len * registration_fee
print("=" * 50)
print("event registration system".center(40))
print("=" * 50)
print(f"Event Name  : {event_name}")
print(f"Event date  : {event_date[0]}/{event_date[1]}/{event_date[2]}")
print(f"Registration Fee : {registration_fee}")
print(f"Participants : {participants}")
print(f"Departments : {departments}")
print("Participant Details:")
print(f"Name       : {participant_details['Name']}")
print(f"Age        : {participant_details['Age']}")
print(f"Department : {participant_details['department']}")
print(f"Total participants : {total_participants_len}")
print(f"Total Revenue : {Total_registration_revenue}")
print(f"Registration Status : {registration_status}")
print(f"Certificate ID : {certification_id}")
print("=" * 50)

