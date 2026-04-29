from queue import Queue
from stack import Stack

def intro_message():
    print("\nType the number for the action you wish to perform and then hit Enter.")
    print("1. Open a new ticket\n2. List All Open Tickets\n3. Close ticket\n4. Review All Closed Tickets\n5. Review Previously Closed Ticket\n6. Quit")
    print("What do you want to do? ", end=" __")
    return input()


def ticket_data(t_number, ticket_message):
    return "#" +  format_ticket_number(t_number) + " - " + ticket_message

def format_ticket_number(t_number):
    if t_number < 10:
        t_number = "000" + str(t_number)
    elif t_number < 100:
        t_number = "00" + str(t_number)
    elif t_number < 1000:
        t_number = "0" + str(t_number)
    else:
        t_number = str(t_number)
    return t_number
    
print("Welcome to Thibodeaux's Tech Triage\n-----------------------------------")
option = intro_message()
ticket_queue = Queue()
ticket_stack = Stack()
ticket_number = 0

while option != "6":
    if option == "1":
        print("\tTicket Number: " + format_ticket_number(ticket_number))
        print("\tTicket:", end=" ")
        data = input()
        ticket_number+=1
        ticket_queue.enqueue(ticket_data(ticket_number, data))
    elif option == "2":
        print(ticket_queue)
    elif option == "3":
        ticket_stack.push(ticket_queue.dequeue())
    elif option == "4":
        print(ticket_stack)
    elif option == "5":
        print("\tPreviously Closed Ticket\n\t" + ticket_stack.top.data)
    else:
        print("I'm sorry, that is not an appropriate action.")
    option = intro_message()
