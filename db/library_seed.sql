INSERT INTO authors (author_name) VALUES ('Anita Desai'), ('Vikram Seth'), ('R K Narayan');
INSERT INTO members (member_name, joined_on) VALUES
    ('Isha Mehta', '2024-01-10'), ('Jon Bell', '2024-02-15'), ('Kiran Shah', '2024-03-20');
INSERT INTO books (author_id, title, genre, daily_fee) VALUES
    (1, 'Clear Light', 'Fiction', 2.50), (1, 'Fire Mountain', 'History', 3.00),
    (2, 'River Song', 'Fiction', 4.00), (3, 'Malgudi Days', 'Fiction', 2.00);
INSERT INTO loans (book_id, member_id, borrowed_on, returned_on) VALUES
    (1, 1, '2024-06-01', '2024-06-05'), (2, 2, '2024-06-03', NULL),
    (3, 1, '2024-06-10', '2024-06-12'), (4, 3, '2024-06-11', NULL),
    (1, 2, '2024-06-20', '2024-06-22');
