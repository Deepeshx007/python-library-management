class Book:
    def __init__(self,book_id,title,author,genere,is_available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.genere = genere
        self.is_available = is_available

    def __str__(self):
        status = "Available" if self.is_available else "Issued"

        return (
            f"ID : {self.book_id} |"
            f"Title : {self.title} |"
            f"Author : {self.author} |"
            f"Genere : {self.genere} |"
            f" Status : {status} |"
        )

    def to_dict(self):

        return{
            "type" : "book",
            "book_id" : self.book_id,
            "title" : self.title,
            "author" : self.author,
            "genere" :  self.genere,
            "is_available" : self.is_available
        } 
    @classmethod
    def from_dict(cls,data):
       return cls(
           data["book_id"],
           data["title"],
           data["author"],
           data["genere"],
           data["is_available"]
       )
    

class Ebook(Book):

    def __init__(self, book_id, title, author, genere, is_available,download_link,file_size):
        super().__init__(book_id, title, author, genere, is_available)
        self.download_link = download_link
        self.file_size = file_size
        
    # Overriding parent __str__()
    def __str__(self):
        status = "Available" if self.is_available else "Issued"
        return (
            f"[Ebook]"
            f"ID : {self.book_id} |"
            f"Title : {self.title} |"
            f"Author : {self.author} |"
            f"Genere : {self.genere} |"
            f" Status : {status} |"
            f"Download_link : {self.download_link} |"
            f"file_size : {self.file_size} |"
        )
    
    def to_dict(self):

        return{
            "type" : "Ebook",
            "book_id" : self.book_id,
            "title" : self.title,
            "author" : self.author,
            "genere" :  self.genere,
            "is_available" : self.is_available,
            "download_link" : self.download_link,
            "file_size" : self.file_size
        } 
    @classmethod
    def from_dict(cls,data):
       return cls(
           data["book_id"],
           data["title"],
           data["author"],
           data["genere"],
           data["is_available"],
           data["download_link"],
           data["file_size"]
       )
    

            
