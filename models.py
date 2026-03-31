from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta

db = SQLAlchemy()


class Book(db.Model):
    __tablename__ = 'books'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(150), nullable=False)
    isbn = db.Column(db.String(20), unique=True, nullable=False)
    genre = db.Column(db.String(80), nullable=False)
    publisher = db.Column(db.String(150), default='')
    year_published = db.Column(db.Integer, default=2020)
    total_copies = db.Column(db.Integer, default=1)
    available_copies = db.Column(db.Integer, default=1)
    shelf_location = db.Column(db.String(20), default='')
    description = db.Column(db.Text, default='')
    cover_color = db.Column(db.String(7), default='#6C63FF')  # For UI display
    date_added = db.Column(db.DateTime, default=datetime.utcnow)

    issues = db.relationship('IssuedBook', backref='book', lazy=True)

    @property
    def is_available(self):
        return self.available_copies > 0

    def __repr__(self):
        return f'<Book {self.title}>'


class Member(db.Model):
    __tablename__ = 'members'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    phone = db.Column(db.String(15), default='')
    membership_id = db.Column(db.String(20), unique=True, nullable=False)
    membership_type = db.Column(db.String(20), default='Standard')  # Standard, Premium
    date_joined = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)

    issues = db.relationship('IssuedBook', backref='member', lazy=True)

    @property
    def active_issues_count(self):
        return IssuedBook.query.filter_by(member_id=self.id, is_returned=False).count()

    def __repr__(self):
        return f'<Member {self.name}>'


class IssuedBook(db.Model):
    __tablename__ = 'issued_books'

    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    issue_date = db.Column(db.DateTime, default=datetime.utcnow)
    due_date = db.Column(db.DateTime, nullable=False)
    return_date = db.Column(db.DateTime, nullable=True)
    is_returned = db.Column(db.Boolean, default=False)
    fine_amount = db.Column(db.Float, default=0.0)
    notes = db.Column(db.Text, default='')

    @property
    def is_overdue(self):
        if not self.is_returned and datetime.utcnow() > self.due_date:
            return True
        return False

    @property
    def days_overdue(self):
        if self.is_overdue:
            return (datetime.utcnow() - self.due_date).days
        return 0

    @property
    def calculated_fine(self):
        """Rs 2 per day overdue"""
        if self.is_overdue:
            return self.days_overdue * 2.0
        return 0.0

    def __repr__(self):
        return f'<IssuedBook {self.book.title} -> {self.member.name}>'
