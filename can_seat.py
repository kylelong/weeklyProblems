def can_seat(guests, violations):
    if len(violations) == 0:
        return True

    seating = {violations[0][0]: 1, violations[0][1]: 2}

    for i in range(1, len(violations)):
        guest_one, guest_two = violations[i][0],violations[i][1]
       
        # both guess don't have seats
        if guest_one not in seating and guest_two not in seating:
            waitlist.append(violations[i])
            # seating[guest_one] = 1
            # seating[guest_two] = 2

        # If one guest is assigned, assign the other to the opposite table. 
        if guest_one in seating and guest_two not in seating:
            guest_one_seat = seating[guest_one]
            seating[guest_two] = 1 if guest_one_seat == 2 else 2
        elif guest_two in seating and guest_one not in seating:
            guest_two_seat = seating[guest_two]
            seating[guest_one] = 1 if guest_two_seat == 2 else 2

        # If both are assigned, check whether they're at the same table. If so, return False.
        if guest_one in seating and guest_two in seating:
            if seating[guest_one] == seating[guest_two]:
                return False
    while waitlist:
         guest_one, guest_two = waitlist.pop()
        if guest_one not in seating and guest_two not in seating:
            waitlist.append(violations[i])
            seating[guest_one] = 1
            seating[guest_two] = 2

        # If one guest is assigned, assign the other to the opposite table. 
        if guest_one in seating and guest_two not in seating:
            guest_one_seat = seating[guest_one]
            seating[guest_two] = 1 if guest_one_seat == 2 else 2
        elif guest_two in seating and guest_one not in seating:
            guest_two_seat = seating[guest_two]
            seating[guest_one] = 1 if guest_two_seat == 2 else 2

        # If both are assigned, check whether they're at the same table. If so, return False.
        if guest_one in seating and guest_two in seating:
            if seating[guest_one] == seating[guest_two]:
                return False


    
    return True

assert can_seat(["Ang", "Ben", "Cam"], [["Ang", "Ben"], ["Ben", "Cam"]]) == True
assert can_seat(["Ang", "Ben", "Cam"], [["Ang", "Ben"], ["Ben", "Cam"], ["Cam", "Ang"]]) == False
assert can_seat(["Ang", "Ben", "Cam"], []) == True
assert can_seat(["Ang", "Ben", "Cam", "Dan"], [["Ang", "Ben"], ["Cam", "Dan"]]) == True
assert can_seat(
    ["A", "B", "C", "D"],
    [["A", "B"], ["C", "D"], ["B", "C"], ["D", "A"], ["A", "C"]]
) == False
assert can_seat(["A","B","C","D"], [["A","B"], ["C","D"], ["A","C"]]) == False