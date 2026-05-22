class Member:

    def __init__(self,member_id,name,email,):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books=[]

    def borrowed_book(self,book_id):

        if book_id not in self.borrowed_books:
            self.borrowed_books.append(book_id)
            print(f"{self.name} borrowed book_id {book_id}")
        else:
            print(" Book already borrowd")

    def return_book(self,book_id):

        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
            print(f"{self.name} return the book_id {book_id}")
        else:
            print("Book not found on borrowwed list")

    def __str__(self):

        return (
            f"Member ID: {self.member_id} | "
            f"Name: {self.name} | "
            f"Email: {self.email} | "
            f"Borrowed Books: {self.borrowed_books}"
        )                       
        