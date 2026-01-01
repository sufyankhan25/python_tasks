ticket_ids = ["AVT1215M", "TLR0818E", "HPT1012A"]

total_price = 0

for ticket in ticket_ids:
    movie_code = ticket[0:3]
    seat_number = ticket[3:5]
    ticket_price = int(ticket[5:7])
    show_time = ticket[7]

    print("Ticket ID:", ticket)
    print("Movie Code:", movie_code)
    print("Seat Number:", seat_number)
    print("Ticket Price: $", ticket_price)
    print("Show Time:", show_time)
    print("-" * 30)

    total_price += ticket_price

print("Total Cost for All Tickets: $", total_price)

