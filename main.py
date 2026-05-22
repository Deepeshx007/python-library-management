from library import Library
from book import Book , Ebook
from member import Member

l = Library()
l.load_data()

while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Add Ebook")
    print("3. Remove Book")
    print("4. Search Book")
    print("5. Register Member")
    print("6. Borrow Book")
    print("7. Return Book")
    print("8. Show All Books")
    print("9. Save Data")
    print("10. Exit")

    choice = input("Enter Your Choice :  ")

    if choice == "1":

        book_id = int(input("Enter Your Book_id : "))
        title = input("Enter Title : ")
        author = input("Enter Author : ")
        genere = input("Enter Genere : ")
        available = True

        book = Book(book_id,title,author,genere,available)
        l.add_book(book)

    elif choice == "2":

        book_id = int(input("Enter Your Book_id : "))
        title = input("Enter Title : ")
        author = input("Enter Author : ")
        genere = input("Enter Genere : ")
        download_link = input("Enter Link : ")
        file_size = float(input("Enter File Size : "))
        available = True

        ebook = Ebook(book_id,title,author,genere,available,download_link,file_size)
        l.add_book(ebook)

    elif choice == "3":

        book_id = int(input("Enter Book ID to Remove : "))
        l.remove_book(book_id)

    elif choice == "4":

        keyword = input("Enter Keyword : ")

        results = l.search_book(keyword)

        if results:

            print("\nBook Found\n : ")

            for book in results:
                print(book)

        else:
            print("Book not found")

    elif choice == "5":               
        
        member_id = input("Enter Member Id : ")
        name = input("Enter Name : ")
        email = input("Enter Email : ")
        
        member = Member(member_id,name,email)

        l.register_member(member)

    elif choice == "6":    

        member_id = int(input("Enter Member ID: "))
        book_id = int(input("Enter Book ID: "))

        l.borrow_book(member_id, book_id)    
    
    elif choice == "7":

        member_id = int(input("Enter Member ID: "))
        book_id = int(input("Enter Book ID: "))

        l.return_book(member_id, book_id)

    elif choice == "8":

        print("\n===== ALL BOOKS =====\n")

        if not  l.books:
            print("No Books Availble")

        else:
            for book in l.books:
                print(book)

    elif choice == "9":

        l.save_data()

    elif choice == "10":

        l.save_data()

        print("Exiting Library System.....")
        break

    else:

        print("Invalid choice. Try again.")                         

