CREATE TABLE authors (
    author_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    author_name TEXT NOT NULL UNIQUE
);
CREATE TABLE members (
    member_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    member_name TEXT NOT NULL,
    joined_on DATE NOT NULL
);
CREATE TABLE books (
    book_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    author_id INTEGER NOT NULL REFERENCES authors(author_id),
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    daily_fee NUMERIC(8, 2) NOT NULL CHECK (daily_fee >= 0)
);
CREATE TABLE loans (
    loan_id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(book_id),
    member_id INTEGER NOT NULL REFERENCES members(member_id),
    borrowed_on DATE NOT NULL,
    returned_on DATE
);
