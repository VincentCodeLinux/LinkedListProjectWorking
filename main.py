class Node:
    def __init__(self, ip):
        self.ip = ip
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, ip):
        new_node = Node(ip)
        if not self.head:
            self.head = new_node
            return
        currenthead = self.head
        while currenthead.next:
            currenthead = currenthead.next
        currenthead.next = new_node

    def remove(self, ip):
        if not self.head:
            return False

        if self.head.ip == ip:
            self.head = self.head.next
            return True

        currenthead = self.head
        while currenthead.next:
            if currenthead.next.ip == ip:
                currenthead.next = currenthead.next.next
                return True
            currenthead = currenthead.next

        return False  # Not found


    def to_list(self):
        ips = []
        currenthead = self.head
        while currenthead:
            ips.append(currenthead.ip)
            currenthead = currenthead.next
        return ips

ips = LinkedList()

print("Welcome to Vincent's IP Tracker!!!")

print("Commands to do: ADD (ip address of your choice) , REMOVE (ip address you already inserted), TOTAL IP, EXIT")

while True:
    user_input = input("> ").strip()

    if user_input.upper() == "EXIT":
        break

    elif user_input.upper() == "TOTAL IP":
        print("IPs:", ips.to_list())

    elif user_input.upper().startswith("ADD "):
        ip = user_input[4:].strip()
        ips.add(ip)
        print("Added:", ip)

    elif user_input.upper().startswith("REMOVE "):
        ip = user_input[7:].strip()
        if ips.remove(ip):
            print("Removed:", ip)
        else:
            print("ip not found")
    else:
        print("Invalid command")