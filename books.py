from fastapi import Body, FastAPI

app=FastAPI()


BOOKS = [
    {'title': 'Title One', 'author': 'Author One', 'category': 'science'},
    {'title': 'Title Two', 'author': 'Author Two', 'category': 'science'},
    {'title': 'Title Three', 'author': 'Author Three', 'category': 'history'},
    {'title': 'Title Four', 'author': 'Author Four', 'category': 'math'},
    {'title': 'Title Five', 'author': 'Author Five', 'category': 'math'},
    {'title': 'Title Six', 'author': 'Author Two', 'category': 'math'}
]

@app.get('/books')
async def get_all_books():
    return BOOKS

@app.get('/book/{book_title}')
async def get_book_by_title(book_title:str):
    for book in BOOKS :
        if(book.get('title').casefold()==book_title.casefold()):
            return book
    return {"message":"not found"}

@app.get('/books/{book_author}')
async def get_author_category_by_query(book_author:str,category:str):
    print("ahmed")
    books_to_return =[]
    for book in BOOKS:
        if book.get('author').casefold()==book_author.casefold() and book.get('category').casefold() == category.casefold():
         books_to_return.append(book)
    return books_to_return

@app.post('/book')
async def create_book(new_book=Body()):
   BOOKS.append(new_book) 

@app.put('/book')
async def update_book(updated_book=Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book

@app.delete('/book/{book_title}')
async def delete_book(book_title:str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold()==book_title.casefold():
            BOOKS.pop(i)
            break