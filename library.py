import json
from book import Book, Ebook
from  member import Member

class Library:

    def __init__(self):
        self.books = []
        self.members = []

    
    def add_book(self,book):

        self.books.append(book)
        print(f"Book {book.title} add successfully")
        

    def remove_book(self,book_id):

        for book in self.books:    
            
            if book.book_id == book_id:
                self.books.remove(book)
                print("Book removed successfully")
                return
            else:
                print("Book not found")


    def search_book(self,keyword):

        found_book = []
        for book in self.books:

            if(keyword.lower() in book.title.lower() or 
               keyword.lower() in book.author.lower() or 
               keyword.lower() in book.genere.lower()
               ):
                found_book.append(book)


                return found_book

    def register_member(self,member):

        self.members.append(member)
        print(f"Member '{member.name}' registered successfully.")

    def borrow_book(self,member_id,book_id):

        member = None
        book = None

        # find member
        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        # find book
        for b in self.books:
            if b.book_id == book_id:
                book = b
                break

        #validation
        if member == None:
            print("Member not found")
            return
        
        if book == None:
            print("Book not found")
            return
        
        if not book.is_available:
            print("Book is already issued")
            return
        
        #Boorow process
        member.borrowed_book(book_id)
        book.is_available = False
        print(f"'{book.title}' issued to {member.name}")

    def return_book(self , member_id , book_id):

        member = None
        book = None

        # find member
        for m in self.members:
            if m.member_id == member_id:
                member = m
                break

        # find book
        for b in self.books:
            if b.book_id == book_id:
                book = b
                break

        #validation
        if member == None:
            print("Member not found")
            return
        
        if book == None:
            print("Book not found")
            return
        
        
        #return process
        member.return_book(book_id)
        book.is_available = True
        print(f"'{book.title}' return successfuly")

    def save_data(self):

        books_data = []

        for book in self.books:

            if isinstance(book,Ebook):

               data = {
                    "type" : "Ebook",
                    "book_id" : book.book_id,
                    "title" : book.title,
                    "author" : book.author,
                    "genere" : book.genere,
                    "is_available" : book.is_available,
                    "download_link" : book.download_link,
                    "file_size" : book.file_size
                    
                }
            else:
                data = {
                    "type" : "book",
                    "book_id" : book.book_id,
                    "title" : book.title,
                    "author" : book.author,
                    "genere" : book.genere,
                    "is_available" : book.is_available
                }

            books_data.append(data)

            with open("data/book.json","w") as file:
                json.dump(books_data,file,indent=4)


        members_data =[]

        for member in self.members:
            
            data = {
                "member_id" : member.member_id,
                "name" : member.name,
                "email" : member.email,
                "borrowed_books" : member.borrowed_books
            }

            members_data.append(data)


        with open("data/member.json","w") as file:
            json.dump(members_data,file,indent=4)

        print("Data saved successfuly")


    def load_data(self):

        try:
            with open("data/book.json","r") as file:
                books_data = json.load(file)

            for data in books_data:

                if data["type"]  == "Ebook":

                    book = Ebook.from_dict(data)  
                else:
                    book = Book.from_dict(data)
                    
                self.books.append(book)

        except FileNotFoundError:
            print("book.json not availble")

        
        try:
            with open("data/member.json","r") as file:
                members_data = json.load(file)

            for data in members_data:


                member = Member(
                        int(data["member_id"]),
                        data["name"],
                        data["email"]
                        
                    )   
                member.borrowed_books = data["borrowed_books"]
                
                self.members.append(member)

        except FileNotFoundError:
            print("member.json not availble")

        print(" Data loaded successfuly")                 
                                      