"""
Seed script to populate the library database with sample data.
Run once to initialize the database with books, members, and issue records.
"""
from datetime import datetime, timedelta
import random

from app import app
from models import db, Book, Member, IssuedBook

BOOKS_DATA = [
    {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "isbn": "978-0743273565",
        "genre": "Classic Fiction",
        "publisher": "Scribner",
        "year_published": 1925,
        "total_copies": 4,
        "available_copies": 2,
        "shelf_location": "A-01",
        "description": "A story of the mysteriously wealthy Jay Gatsby and his love for Daisy Buchanan.",
        "cover_color": "#6C63FF"
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "isbn": "978-0061120084",
        "genre": "Classic Fiction",
        "publisher": "Harper Perennial",
        "year_published": 1960,
        "total_copies": 5,
        "available_copies": 3,
        "shelf_location": "A-02",
        "description": "The unforgettable novel of a childhood in a sleepy Southern town and the crisis of conscience that rocked it.",
        "cover_color": "#FF6584"
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "isbn": "978-0451524935",
        "genre": "Dystopian Fiction",
        "publisher": "Signet Classics",
        "year_published": 1949,
        "total_copies": 3,
        "available_copies": 1,
        "shelf_location": "A-03",
        "description": "A dystopian social science fiction novel about totalitarian regime and surveillance.",
        "cover_color": "#43B97F"
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "isbn": "978-0141439518",
        "genre": "Romance",
        "publisher": "Penguin Classics",
        "year_published": 1813,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "A-04",
        "description": "A romantic novel following the emotional development of Elizabeth Bennet.",
        "cover_color": "#FF9F43"
    },
    {
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "isbn": "978-0316769488",
        "genre": "Classic Fiction",
        "publisher": "Little, Brown",
        "year_published": 1951,
        "total_copies": 2,
        "available_copies": 1,
        "shelf_location": "A-05",
        "description": "The story of Holden Caulfield's experiences in New York City after being expelled from prep school.",
        "cover_color": "#5F27CD"
    },
    {
        "title": "Harry Potter and the Sorcerer's Stone",
        "author": "J.K. Rowling",
        "isbn": "978-0590353427",
        "genre": "Fantasy",
        "publisher": "Scholastic",
        "year_published": 1997,
        "total_copies": 6,
        "available_copies": 3,
        "shelf_location": "B-01",
        "description": "Harry discovers he is a wizard and begins his journey at Hogwarts School.",
        "cover_color": "#E74C3C"
    },
    {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "isbn": "978-0547928227",
        "genre": "Fantasy",
        "publisher": "Mariner Books",
        "year_published": 1937,
        "total_copies": 4,
        "available_copies": 2,
        "shelf_location": "B-02",
        "description": "Bilbo Baggins embarks on an unexpected journey across Middle-earth.",
        "cover_color": "#2ECC71"
    },
    {
        "title": "The Lord of the Rings",
        "author": "J.R.R. Tolkien",
        "isbn": "978-0544003415",
        "genre": "Fantasy",
        "publisher": "Mariner Books",
        "year_published": 1954,
        "total_copies": 3,
        "available_copies": 1,
        "shelf_location": "B-03",
        "description": "An epic high-fantasy novel about the quest to destroy the One Ring.",
        "cover_color": "#1ABC9C"
    },
    {
        "title": "A Brief History of Time",
        "author": "Stephen Hawking",
        "isbn": "978-0553380163",
        "genre": "Science",
        "publisher": "Bantam",
        "year_published": 1988,
        "total_copies": 2,
        "available_copies": 1,
        "shelf_location": "C-01",
        "description": "A landmark volume in science writing exploring the nature of time and the universe.",
        "cover_color": "#3498DB"
    },
    {
        "title": "Sapiens: A Brief History of Humankind",
        "author": "Yuval Noah Harari",
        "isbn": "978-0062316097",
        "genre": "History",
        "publisher": "Harper",
        "year_published": 2015,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "C-02",
        "description": "A brief history of humankind from the Stone Age to the present.",
        "cover_color": "#F39C12"
    },
    {
        "title": "The Alchemist",
        "author": "Paulo Coelho",
        "isbn": "978-0062315007",
        "genre": "Fiction",
        "publisher": "HarperOne",
        "year_published": 1988,
        "total_copies": 4,
        "available_copies": 3,
        "shelf_location": "A-06",
        "description": "A mystical story about Santiago, a shepherd boy who yearns to travel in search of treasure.",
        "cover_color": "#9B59B6"
    },
    {
        "title": "Atomic Habits",
        "author": "James Clear",
        "isbn": "978-0735211292",
        "genre": "Self-Help",
        "publisher": "Avery",
        "year_published": 2018,
        "total_copies": 3,
        "available_copies": 1,
        "shelf_location": "D-01",
        "description": "Tiny changes, remarkable results. An easy and proven way to build good habits.",
        "cover_color": "#E67E22"
    },
    {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "978-0132350884",
        "genre": "Technology",
        "publisher": "Prentice Hall",
        "year_published": 2008,
        "total_copies": 2,
        "available_copies": 1,
        "shelf_location": "E-01",
        "description": "A handbook of agile software craftsmanship for writing clean, maintainable code.",
        "cover_color": "#2C3E50"
    },
    {
        "title": "Introduction to Algorithms",
        "author": "Thomas H. Cormen",
        "isbn": "978-0262033848",
        "genre": "Technology",
        "publisher": "MIT Press",
        "year_published": 2009,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "E-02",
        "description": "A comprehensive textbook on algorithms widely used in universities worldwide.",
        "cover_color": "#16A085"
    },
    {
        "title": "The Art of War",
        "author": "Sun Tzu",
        "isbn": "978-1599869773",
        "genre": "Philosophy",
        "publisher": "Filiquarian",
        "year_published": -500,
        "total_copies": 2,
        "available_copies": 2,
        "shelf_location": "C-03",
        "description": "An ancient Chinese military treatise dating from the 5th century BC.",
        "cover_color": "#C0392B"
    },
    {
        "title": "Thinking, Fast and Slow",
        "author": "Daniel Kahneman",
        "isbn": "978-0374533557",
        "genre": "Psychology",
        "publisher": "Farrar, Straus and Giroux",
        "year_published": 2011,
        "total_copies": 2,
        "available_copies": 1,
        "shelf_location": "D-02",
        "description": "A groundbreaking tour of the mind explaining the two systems that drive the way we think.",
        "cover_color": "#8E44AD"
    },
    {
        "title": "The Diary of a Young Girl",
        "author": "Anne Frank",
        "isbn": "978-0553296983",
        "genre": "Biography",
        "publisher": "Bantam",
        "year_published": 1947,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "C-04",
        "description": "The diary kept by Anne Frank while she was in hiding during WWII.",
        "cover_color": "#D35400"
    },
    {
        "title": "Dune",
        "author": "Frank Herbert",
        "isbn": "978-0441172719",
        "genre": "Science Fiction",
        "publisher": "Ace",
        "year_published": 1965,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "B-04",
        "description": "A science fiction saga set on the desert planet Arrakis.",
        "cover_color": "#F1C40F"
    },
    {
        "title": "The Da Vinci Code",
        "author": "Dan Brown",
        "isbn": "978-0307474278",
        "genre": "Thriller",
        "publisher": "Anchor",
        "year_published": 2003,
        "total_copies": 4,
        "available_copies": 3,
        "shelf_location": "A-07",
        "description": "A mystery thriller involving a murder in the Louvre Museum.",
        "cover_color": "#7F8C8D"
    },
    {
        "title": "The Kite Runner",
        "author": "Khaled Hosseini",
        "isbn": "978-1594631931",
        "genre": "Fiction",
        "publisher": "Riverhead Books",
        "year_published": 2003,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "A-08",
        "description": "A story of friendship, betrayal, and redemption set in Afghanistan.",
        "cover_color": "#1E90FF"
    },
    {
        "title": "Python Crash Course",
        "author": "Eric Matthes",
        "isbn": "978-1593279288",
        "genre": "Technology",
        "publisher": "No Starch Press",
        "year_published": 2019,
        "total_copies": 4,
        "available_copies": 2,
        "shelf_location": "E-03",
        "description": "A hands-on, project-based introduction to Python programming.",
        "cover_color": "#3776AB"
    },
    {
        "title": "Data Structures Using C",
        "author": "Reema Thareja",
        "isbn": "978-0198099307",
        "genre": "Technology",
        "publisher": "Oxford University Press",
        "year_published": 2014,
        "total_copies": 5,
        "available_copies": 3,
        "shelf_location": "E-04",
        "description": "A comprehensive textbook on data structures concepts using C programming.",
        "cover_color": "#27AE60"
    },
    {
        "title": "Wings of Fire",
        "author": "A.P.J. Abdul Kalam",
        "isbn": "978-8173711466",
        "genre": "Biography",
        "publisher": "Universities Press",
        "year_published": 1999,
        "total_copies": 4,
        "available_copies": 3,
        "shelf_location": "C-05",
        "description": "An autobiography of the 'Missile Man of India', Dr. A.P.J. Abdul Kalam.",
        "cover_color": "#E74C3C"
    },
    {
        "title": "The White Tiger",
        "author": "Aravind Adiga",
        "isbn": "978-1416562603",
        "genre": "Fiction",
        "publisher": "Free Press",
        "year_published": 2008,
        "total_copies": 2,
        "available_copies": 1,
        "shelf_location": "A-09",
        "description": "A darkly humorous novel about India's class struggle, told through letters.",
        "cover_color": "#95A5A6"
    },
    {
        "title": "The Power of Your Subconscious Mind",
        "author": "Joseph Murphy",
        "isbn": "978-0735204553",
        "genre": "Self-Help",
        "publisher": "TarcherPerigee",
        "year_published": 1963,
        "total_copies": 3,
        "available_copies": 2,
        "shelf_location": "D-03",
        "description": "A guide to unlocking the extraordinary power of your subconscious mind.",
        "cover_color": "#8E44AD"
    },
]

MEMBERS_DATA = [
    {"name": "Aarav Sharma", "email": "aarav.sharma@email.com", "phone": "9876543210", "membership_id": "LIB-2024-001", "membership_type": "Premium"},
    {"name": "Priya Patel", "email": "priya.patel@email.com", "phone": "9876543211", "membership_id": "LIB-2024-002", "membership_type": "Standard"},
    {"name": "Rohan Gupta", "email": "rohan.gupta@email.com", "phone": "9876543212", "membership_id": "LIB-2024-003", "membership_type": "Standard"},
    {"name": "Sneha Reddy", "email": "sneha.reddy@email.com", "phone": "9876543213", "membership_id": "LIB-2024-004", "membership_type": "Premium"},
    {"name": "Karthik Iyer", "email": "karthik.iyer@email.com", "phone": "9876543214", "membership_id": "LIB-2024-005", "membership_type": "Standard"},
    {"name": "Ananya Singh", "email": "ananya.singh@email.com", "phone": "9876543215", "membership_id": "LIB-2024-006", "membership_type": "Standard"},
    {"name": "Vikram Joshi", "email": "vikram.joshi@email.com", "phone": "9876543216", "membership_id": "LIB-2024-007", "membership_type": "Premium"},
    {"name": "Meera Nair", "email": "meera.nair@email.com", "phone": "9876543217", "membership_id": "LIB-2024-008", "membership_type": "Standard"},
    {"name": "Arjun Verma", "email": "arjun.verma@email.com", "phone": "9876543218", "membership_id": "LIB-2024-009", "membership_type": "Standard"},
    {"name": "Divya Kapoor", "email": "divya.kapoor@email.com", "phone": "9876543219", "membership_id": "LIB-2024-010", "membership_type": "Premium"},
]


def seed_database():
    with app.app_context():
        db.drop_all()
        db.create_all()

        # Add books
        books = []
        for data in BOOKS_DATA:
            book = Book(**data)
            db.session.add(book)
            books.append(book)

        db.session.flush()

        # Add members
        members = []
        for data in MEMBERS_DATA:
            member = Member(**data)
            db.session.add(member)
            members.append(member)

        db.session.flush()

        # Create some issued book records (both active and returned)
        now = datetime.utcnow()

        # Past returned books
        past_issues = [
            {"book_idx": 0, "member_idx": 0, "days_ago_issued": 45, "days_ago_returned": 30},
            {"book_idx": 1, "member_idx": 1, "days_ago_issued": 60, "days_ago_returned": 46},
            {"book_idx": 2, "member_idx": 2, "days_ago_issued": 30, "days_ago_returned": 16},
            {"book_idx": 5, "member_idx": 3, "days_ago_issued": 40, "days_ago_returned": 26},
            {"book_idx": 6, "member_idx": 4, "days_ago_issued": 25, "days_ago_returned": 12},
            {"book_idx": 10, "member_idx": 5, "days_ago_issued": 35, "days_ago_returned": 21},
            {"book_idx": 11, "member_idx": 6, "days_ago_issued": 50, "days_ago_returned": 36},
            {"book_idx": 13, "member_idx": 7, "days_ago_issued": 20, "days_ago_returned": 7},
            {"book_idx": 18, "member_idx": 8, "days_ago_issued": 55, "days_ago_returned": 42},
            {"book_idx": 20, "member_idx": 9, "days_ago_issued": 15, "days_ago_returned": 2},
        ]

        for p in past_issues:
            issue_date = now - timedelta(days=p["days_ago_issued"])
            return_date = now - timedelta(days=p["days_ago_returned"])
            due_date = issue_date + timedelta(days=14)
            fine = max(0, (return_date - due_date).days * 2.0) if return_date > due_date else 0.0

            issue = IssuedBook(
                book_id=books[p["book_idx"]].id,
                member_id=members[p["member_idx"]].id,
                issue_date=issue_date,
                due_date=due_date,
                return_date=return_date,
                is_returned=True,
                fine_amount=fine,
            )
            db.session.add(issue)

        # Currently issued books (not returned yet)
        current_issues = [
            {"book_idx": 0, "member_idx": 1, "days_ago_issued": 10},   # Not overdue
            {"book_idx": 0, "member_idx": 3, "days_ago_issued": 5},    # Not overdue
            {"book_idx": 1, "member_idx": 4, "days_ago_issued": 8},    # Not overdue
            {"book_idx": 1, "member_idx": 6, "days_ago_issued": 3},    # Not overdue
            {"book_idx": 2, "member_idx": 0, "days_ago_issued": 18},   # Overdue!
            {"book_idx": 2, "member_idx": 5, "days_ago_issued": 16},   # Overdue!
            {"book_idx": 5, "member_idx": 2, "days_ago_issued": 7},    # Not overdue
            {"book_idx": 5, "member_idx": 7, "days_ago_issued": 12},   # Not overdue
            {"book_idx": 5, "member_idx": 8, "days_ago_issued": 4},    # Not overdue
            {"book_idx": 7, "member_idx": 9, "days_ago_issued": 20},   # Overdue!
            {"book_idx": 7, "member_idx": 1, "days_ago_issued": 15},   # Overdue!
            {"book_idx": 11, "member_idx": 3, "days_ago_issued": 6},   # Not overdue
            {"book_idx": 11, "member_idx": 5, "days_ago_issued": 17},  # Overdue!
            {"book_idx": 15, "member_idx": 6, "days_ago_issued": 9},   # Not overdue
            {"book_idx": 20, "member_idx": 0, "days_ago_issued": 11},  # Not overdue
            {"book_idx": 20, "member_idx": 8, "days_ago_issued": 16},  # Overdue!
            {"book_idx": 23, "member_idx": 2, "days_ago_issued": 19},  # Overdue!
        ]

        for c in current_issues:
            issue_date = now - timedelta(days=c["days_ago_issued"])
            due_date = issue_date + timedelta(days=14)

            issue = IssuedBook(
                book_id=books[c["book_idx"]].id,
                member_id=members[c["member_idx"]].id,
                issue_date=issue_date,
                due_date=due_date,
                is_returned=False,
            )
            db.session.add(issue)

        db.session.commit()
        print("[OK] Database seeded successfully!")
        print(f"   - {len(BOOKS_DATA)} books added")
        print(f"   - {len(MEMBERS_DATA)} members added")
        print(f"   - {len(past_issues)} returned issues created")
        print(f"   - {len(current_issues)} active issues created")


if __name__ == '__main__':
    seed_database()
