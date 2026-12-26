# ================================
# MY TRAVEL TICKET COUNTER
# ================================

# PART 1 - TYPES OF DATA

passenger_name = "Rahul"
destination = "Dubai"
ticket_price = 1200.50
number_of_tickets = 4
is_available = True

print("===== PASSENGER DETAILS =====")
print("Passenger Name:", passenger_name)
print("Destination:", destination)
print("Ticket Price: Rs", ticket_price)
print("Number of Tickets:", number_of_tickets)
print("Tickets Available?", is_available)

print("\n===== DATA TYPES =====")
print(type(passenger_name))
print(type(destination))
print(type(ticket_price))
print(type(number_of_tickets))
print(type(is_available))

# PART 2 - ARITHMETIC OPERATORS

total_cost = ticket_price * number_of_tickets
discount = 200
final_cost = total_cost - discount
tax = 150
amount_with_tax = final_cost + tax

print("\n===== BILL CALCULATION =====")
print("Total Cost: Rs", total_cost)
print("Discount: Rs", discount)
print("Final Cost: Rs", final_cost)
print("Additional Tax: Rs", tax)
print("Amount Including Tax: Rs", amount_with_tax)

print("Double Ticket Price: Rs", ticket_price * 2)
print("Triple Ticket Price: Rs", ticket_price * 3)
print("Ticket Price After Rs50 Increase: Rs", ticket_price + 50)
print("Half Ticket Price: Rs", ticket_price / 2)
print("Remaining Amount After Rs500 Payment: Rs", amount_with_tax - 500)
print("Extra Tickets Possible:", number_of_tickets + 2)
print("Remainder When Divided by 3:", number_of_tickets % 3)

# PART 3 - COMPARISON OPERATORS

print("\n===== COMPARISON OPERATORS =====")
print("Is ticket price under Rs1500?", ticket_price < 1500)
print("Are more than 3 tickets booked?", number_of_tickets > 3)
print("Is destination Dubai?", destination == "Dubai")
print("Is final cost more than Rs4000?", final_cost > 4000)
print("Are exactly 4 tickets booked?", number_of_tickets == 4)
print("Is ticket price equal to Rs1000?", ticket_price == 1000)
print("Is destination different from Goa?", destination != "Goa")
print("Is ticket price greater than or equal to Rs1200?", ticket_price >= 1200)
print("Are tickets less than or equal to 5?", number_of_tickets <= 5)

# PART 4 - STRING OPERATIONS

travel_message = passenger_name + " is travelling to " + destination + "."

print("\n===== STRING OPERATIONS =====")
print("Travel Message:", travel_message)
print("Destination in uppercase:", destination.upper())
print("Destination in lowercase:", destination.lower())
print("Passenger name in lowercase:", passenger_name.lower())
print("Passenger name in uppercase:", passenger_name.upper())
print("First letter of destination:", destination[0])
print("Last letter of destination:", destination[-1])
print("Length of passenger name:", len(passenger_name))
print("Length of destination:", len(destination))
print("Welcome Message:", "Welcome " + passenger_name + "!")

# PART 5 - SWAPPING VALUES

morning_ticket_price = 800
evening_ticket_price = 1100

print("\n===== BEFORE SWAPPING =====")
print("Morning Ticket Price: Rs", morning_ticket_price)
print("Evening Ticket Price: Rs", evening_ticket_price)

morning_ticket_price, evening_ticket_price = evening_ticket_price, morning_ticket_price

print("\n===== AFTER SWAPPING =====")
print("Morning Ticket Price: Rs", morning_ticket_price)
print("Evening Ticket Price: Rs", evening_ticket_price)

# PART 6 - ADDITIONAL CALCULATIONS

price_per_person = total_cost / number_of_tickets
booking_fee = 50
grand_total = amount_with_tax + booking_fee

print("\n===== ADDITIONAL DETAILS =====")
print("Price Per Person: Rs", price_per_person)
print("Booking Fee: Rs", booking_fee)
print("Grand Total: Rs", grand_total)
print("Destination Starts With:", destination[0])
print("Total Characters in Travel Message:", len(travel_message))

# FINAL SUMMARY

print("\n================================")
print("       TRAVEL TICKET SUMMARY")
print("================================")
print("Passenger:", passenger_name)
print("Destination:", destination)
print("Tickets Booked:", number_of_tickets)
print("Price Per Ticket: Rs", ticket_price)
print("Discount Applied: Rs", discount)
print("Final Amount to Pay: Rs", grand_total)
print("Booking Confirmed?", is_available)
print("Thank You for Booking!")
print("Have a Safe Journey!")
print("================================")
