class Contact:
    def __init__(self,name,phone,email):
        self.name = name
        self.phone = phone
        self.email = email
        
    def show_contact(self):
        print(f"Name: {self.name}")    
        print(f"Phone: {self.phone}")    
        print(f"Email_id: {self.email}")    
        print(f"-"*20)
        
class ContactBook:
    def __init__(self):
        self.contact = []
        
    def add_contact(self):
        name = input("Enter name :  ")
        phone = input("Enter phone number:  ")
        email = input("Enter email: ")
        
        contact = Contact(name ,phone, email) 
        self.contact.append(contact)
        print("Contact added successfully!!\n")
        
    def view_contacts(self):
        if not self.contact:
            print("NO contacts found\n")
            return
        for contact in self.contacts:
            contact.show_contact() 
            
    def search_contact(self):
        name = input ("Enter name to search :  ")
        found = False
        
        for contact in self.contacts:
            if contact.name.lower() ==name.lower():
                contact.show_contact()
                found = True
                break
            
            if not found:
                print("Contact not found\n")
                
    def delete_contact(self):
        name = input("Enter name to delete: ")
        
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                self.contacts.remove(contact)
                print("Contact deleted successfully\n")
                return
        print ("Contact not found...\n")
        
def main():
    book = ContactBook()
    
    while True :
        print("-----Contact Book-------") 
        print("1. Add Contact")
        print('2. View Contacts')
        print("3. Search Contact")
        print("4. Delete Contact")
        print("'5. Exit")
        
        choice = input("Enter Your Choice: ")
        
        if choice == '1':
          book.add_contact()
        elif choice == '2':
            book.view_contacts()
        elif choice == '3':
            book.search_contact()
        elif choice == '4':
            book.delete_contact()
        elif choice == '5':
            print("Existing Contact  Book.")
            break
        else:
            print("Invalid choice \n")
            
main()            
                          
                                                       
            