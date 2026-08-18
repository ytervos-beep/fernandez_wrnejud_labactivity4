import unittest

#Eye Candy (Text color and effects codes)

BLACK = "\033[0;30m"
RED = "\033[0;31m"
GREEN = "\033[0;32m"
BROWN = "\033[0;33m"
BLUE = "\033[0;34m"
PURPLE = "\033[0;35m"
CYAN = "\033[0;36m"
LIGHT_GRAY = "\033[0;37m"
DARK_GRAY = "\033[1;30m"
LIGHT_RED = "\033[1;31m"
LIGHT_GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
LIGHT_BLUE = "\033[1;34m"
LIGHT_PURPLE = "\033[1;35m"
LIGHT_CYAN = "\033[1;36m"
LIGHT_WHITE = "\033[1;37m"

RESET = "\033[0m"
BOLD = "\033[1m"

HEADER = "°º¤ø,¸¸,ø¤º°`°º¤ø,¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸"
HALF_HEADER = "¸,ø¤°º¤ø,¸¸,ø¤º°`°º¤ø,¸"

# --- DESIGN PATTERN: SINGLETON ---
class TicketQueue:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(TicketQueue, cls).__new__(cls)
            # Initialize the single queue list
            cls._instance.queue = []
        return cls._instance

    def add_ticket(self, ticket_id, is_priority):
        if is_priority:
            # Priority tickets go to the top (index 0)
            self.queue.insert(0, ticket_id)
        else:
            # Normal tickets go to the end of the queue
            self.queue.append(ticket_id)

    def clear_ticket(self, ticket_id):
        if ticket_id in self.queue:
            self.queue.remove(ticket_id)
            return True
        return False

    def clear_all_tickets(self):
        self.queue.clear()

    def get_queue(self):
        return self.queue


# --- UNIT TESTS ---
class TestTicketQueue(unittest.TestCase):
    def setUp(self):
        self.ticket_manager = TicketQueue()
        self.ticket_manager.clear_all_tickets()

    def test_add_ticket_ordering(self):
        #Verify that priority tickets go to the front and normal to the back.
        self.ticket_manager.add_ticket("1001", False)
        self.ticket_manager.add_ticket("1002", False)
        self.ticket_manager.add_ticket("9999", True) # Priority
        
        queue = self.ticket_manager.get_queue()
        
        # 9999 should be at the top (index 0) despite being added last
        self.assertEqual(queue[0], "9999")
        self.assertEqual(queue[1], "1001")
        self.assertEqual(queue[2], "1002")

    def test_clear_specific_ticket(self):
        # Verify that a specific ticket is removed correctly by ID.
        self.ticket_manager.add_ticket("A-1", False)
        self.ticket_manager.add_ticket("A-2", False)
        
        result_success = self.ticket_manager.clear_ticket("A-1")
        result_fail = self.ticket_manager.clear_ticket("Z-9")
        queue = self.ticket_manager.get_queue()
        
        self.assertTrue(result_success)
        self.assertFalse(result_fail)
        self.assertNotIn("A-1", queue)
        self.assertIn("A-2", queue)

    def test_clear_all_tickets(self):
        # Verify that clearing all tickets completely empties the queue.
        self.ticket_manager.add_ticket("T1", True)
        self.ticket_manager.add_ticket("T2", False)
        
        self.ticket_manager.clear_all_tickets()
        queue = self.ticket_manager.get_queue()
        
        self.assertEqual(len(queue), 0)


# --- MAIN PROGRAM / CLI ---
def main():
    manager = TicketQueue()

    while True:
        print(f"\n{HALF_HEADER}IT support ticket queue{HALF_HEADER}")
        print("\nQUEUE:")
        
        current_queue = manager.get_queue()
        if not current_queue:
            print("Empty")
        else:
            print(f"Currently serving: {current_queue[0]}")
            for ticket in current_queue[1:]:
                print(ticket)
        
        print("\nActions:")
        print("1. Add ticket")
        print("2. Clear ticket")
        print("3. Clear all tickets")
        print("4. Exit program")
        
        choice = input("\nSelect an action: ")
        
        if choice == '1':
            t_id = input("Enter ticket ID: ")
            p_input = input("Is this a priority ticket? (y/n): ").strip().lower()
            is_priority = (p_input == 'y')
            manager.add_ticket(t_id, is_priority)
            print(f"Ticket {t_id} added.")
            
        elif choice == '2':
            t_id = input("Enter ticket ID to clear: ")
            if manager.clear_ticket(t_id):
                print(f"Ticket {t_id} removed from the queue.")
            else:
                print(f"Ticket {t_id} not found.")
                
        elif choice == '3':
            manager.clear_all_tickets()
            print("All tickets cleared.")
            
        elif choice == '4':
            print("\nThank you for using the program!\n")
            break
            
        else:
            print("Invalid input. Please try again.")

if __name__ == "__main__":
    print(f"\n{BOLD}{YELLOW}Welcome to the IT Support Ticket Queue System.{RESET}")
    print(f"{DARK_GRAY}By: Wrnejud Fernandez{RESET}\n")
    print("1. Run IT Support Desk Program")
    print("2. Run Unit Tests")
    
    startup_choice = input("Select mode (1 or 2): ")
    
    if startup_choice == '1':
        main()
    elif startup_choice == '2':
        print("\nRunning Unit Tests...\n")

        
        suite = unittest.TestLoader().loadTestsFromTestCase(TestTicketQueue)
        unittest.TextTestRunner(verbosity=2).run(suite)
    else:
        print("Invalid choice. Exiting.")