"""
Library Management System - Main Application
Offline-capable Flask application with SQLite database.
"""
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from datetime import datetime, timedelta
from models import db, Book, Member, IssuedBook

app = Flask(__name__)
app.config['SECRET_KEY'] = 'library-secret-key-2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)


# ─── Context processor for templates ─────────────────────────────────────────
@app.context_processor
def inject_now():
    return {'now': datetime.utcnow()}


# ═══════════════════════════════════════════════════════════════════════════════
#  DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
@app.route('/')
def dashboard():
    total_books = Book.query.count()
    total_members = Member.query.count()
    total_issued = IssuedBook.query.filter_by(is_returned=False).count()
    overdue_count = 0
    active_issues = IssuedBook.query.filter_by(is_returned=False).all()
    for issue in active_issues:
        if issue.is_overdue:
            overdue_count += 1

    total_available = sum(b.available_copies for b in Book.query.all())

    # Recent activity
    recent_issues = IssuedBook.query.order_by(IssuedBook.issue_date.desc()).limit(8).all()

    # Genre distribution
    genres = db.session.query(Book.genre, db.func.count(Book.id)).group_by(Book.genre).all()

    return render_template('dashboard.html',
                           total_books=total_books,
                           total_members=total_members,
                           total_issued=total_issued,
                           overdue_count=overdue_count,
                           total_available=total_available,
                           recent_issues=recent_issues,
                           genres=genres)


# ═══════════════════════════════════════════════════════════════════════════════
#  BOOKS
# ═══════════════════════════════════════════════════════════════════════════════
@app.route('/books')
def books_list():
    search = request.args.get('search', '').strip()
    genre_filter = request.args.get('genre', '').strip()
    availability = request.args.get('availability', '').strip()

    query = Book.query

    if search:
        query = query.filter(
            db.or_(
                Book.title.ilike(f'%{search}%'),
                Book.author.ilike(f'%{search}%'),
                Book.isbn.ilike(f'%{search}%'),
            )
        )

    if genre_filter:
        query = query.filter(Book.genre == genre_filter)

    if availability == 'available':
        query = query.filter(Book.available_copies > 0)
    elif availability == 'unavailable':
        query = query.filter(Book.available_copies == 0)

    books = query.order_by(Book.title).all()
    genres = db.session.query(Book.genre).distinct().order_by(Book.genre).all()
    genres = [g[0] for g in genres]

    return render_template('books.html', books=books, genres=genres,
                           search=search, genre_filter=genre_filter,
                           availability=availability)


@app.route('/books/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title'].strip()
        author = request.form['author'].strip()
        isbn = request.form['isbn'].strip()
        genre = request.form['genre'].strip()
        publisher = request.form.get('publisher', '').strip()
        year_published = int(request.form.get('year_published', 2020))
        total_copies = int(request.form.get('total_copies', 1))
        shelf_location = request.form.get('shelf_location', '').strip()
        description = request.form.get('description', '').strip()
        cover_color = request.form.get('cover_color', '#6C63FF')

        if Book.query.filter_by(isbn=isbn).first():
            flash('A book with this ISBN already exists!', 'error')
            return redirect(url_for('add_book'))

        book = Book(
            title=title, author=author, isbn=isbn, genre=genre,
            publisher=publisher, year_published=year_published,
            total_copies=total_copies, available_copies=total_copies,
            shelf_location=shelf_location, description=description,
            cover_color=cover_color
        )
        db.session.add(book)
        db.session.commit()
        flash(f'"{title}" added successfully!', 'success')
        return redirect(url_for('books_list'))

    return render_template('add_book.html')


@app.route('/books/<int:book_id>')
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    issue_history = IssuedBook.query.filter_by(book_id=book_id).order_by(IssuedBook.issue_date.desc()).all()
    return render_template('book_detail.html', book=book, issue_history=issue_history)


@app.route('/books/<int:book_id>/edit', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)

    if request.method == 'POST':
        book.title = request.form['title'].strip()
        book.author = request.form['author'].strip()
        book.isbn = request.form['isbn'].strip()
        book.genre = request.form['genre'].strip()
        book.publisher = request.form.get('publisher', '').strip()
        book.year_published = int(request.form.get('year_published', 2020))
        book.total_copies = int(request.form.get('total_copies', 1))
        book.shelf_location = request.form.get('shelf_location', '').strip()
        book.description = request.form.get('description', '').strip()
        book.cover_color = request.form.get('cover_color', '#6C63FF')
        db.session.commit()
        flash(f'"{book.title}" updated successfully!', 'success')
        return redirect(url_for('book_detail', book_id=book.id))

    return render_template('edit_book.html', book=book)


@app.route('/books/<int:book_id>/delete', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    active = IssuedBook.query.filter_by(book_id=book_id, is_returned=False).count()
    if active > 0:
        flash('Cannot delete book with active issues!', 'error')
        return redirect(url_for('book_detail', book_id=book.id))

    title = book.title
    IssuedBook.query.filter_by(book_id=book_id).delete()
    db.session.delete(book)
    db.session.commit()
    flash(f'"{title}" deleted successfully!', 'success')
    return redirect(url_for('books_list'))


# ═══════════════════════════════════════════════════════════════════════════════
#  MEMBERS
# ═══════════════════════════════════════════════════════════════════════════════
@app.route('/members')
def members_list():
    search = request.args.get('search', '').strip()
    query = Member.query

    if search:
        query = query.filter(
            db.or_(
                Member.name.ilike(f'%{search}%'),
                Member.email.ilike(f'%{search}%'),
                Member.membership_id.ilike(f'%{search}%'),
            )
        )

    members = query.order_by(Member.name).all()
    return render_template('members.html', members=members, search=search)


@app.route('/members/add', methods=['GET', 'POST'])
def add_member():
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        phone = request.form.get('phone', '').strip()
        membership_type = request.form.get('membership_type', 'Standard')

        # Auto-generate membership ID
        last = Member.query.order_by(Member.id.desc()).first()
        next_num = (last.id + 1) if last else 1
        membership_id = f"LIB-2024-{next_num:03d}"

        if Member.query.filter_by(email=email).first():
            flash('A member with this email already exists!', 'error')
            return redirect(url_for('add_member'))

        member = Member(name=name, email=email, phone=phone,
                        membership_id=membership_id, membership_type=membership_type)
        db.session.add(member)
        db.session.commit()
        flash(f'Member "{name}" added with ID: {membership_id}', 'success')
        return redirect(url_for('members_list'))

    return render_template('add_member.html')


@app.route('/members/<int:member_id>')
def member_detail(member_id):
    member = Member.query.get_or_404(member_id)
    issue_history = IssuedBook.query.filter_by(member_id=member_id).order_by(IssuedBook.issue_date.desc()).all()
    return render_template('member_detail.html', member=member, issue_history=issue_history)


# ═══════════════════════════════════════════════════════════════════════════════
#  ISSUE / RETURN BOOKS
# ═══════════════════════════════════════════════════════════════════════════════
@app.route('/issue', methods=['GET', 'POST'])
def issue_book():
    if request.method == 'POST':
        book_id = int(request.form['book_id'])
        member_id = int(request.form['member_id'])
        days = int(request.form.get('days', 14))

        book = Book.query.get_or_404(book_id)
        member = Member.query.get_or_404(member_id)

        if not book.is_available:
            flash(f'"{book.title}" has no available copies!', 'error')
            return redirect(url_for('issue_book'))

        # Check if member already has this book
        existing = IssuedBook.query.filter_by(
            book_id=book_id, member_id=member_id, is_returned=False
        ).first()
        if existing:
            flash(f'{member.name} already has "{book.title}" issued!', 'error')
            return redirect(url_for('issue_book'))

        issue = IssuedBook(
            book_id=book_id,
            member_id=member_id,
            due_date=datetime.utcnow() + timedelta(days=days),
        )
        book.available_copies -= 1
        db.session.add(issue)
        db.session.commit()
        flash(f'"{book.title}" issued to {member.name} for {days} days!', 'success')
        return redirect(url_for('issued_books'))

    books = Book.query.filter(Book.available_copies > 0).order_by(Book.title).all()
    members = Member.query.filter_by(is_active=True).order_by(Member.name).all()
    return render_template('issue_book.html', books=books, members=members)


@app.route('/return/<int:issue_id>', methods=['POST'])
def return_book(issue_id):
    issue = IssuedBook.query.get_or_404(issue_id)
    if issue.is_returned:
        flash('This book has already been returned!', 'error')
        return redirect(url_for('issued_books'))

    issue.is_returned = True
    issue.return_date = datetime.utcnow()
    issue.fine_amount = issue.calculated_fine
    issue.book.available_copies += 1
    db.session.commit()

    msg = f'"{issue.book.title}" returned by {issue.member.name}.'
    if issue.fine_amount > 0:
        msg += f' Fine: ₹{issue.fine_amount:.2f}'
    flash(msg, 'success')
    return redirect(url_for('issued_books'))


@app.route('/issued')
def issued_books():
    filter_type = request.args.get('filter', 'active')

    if filter_type == 'all':
        issues = IssuedBook.query.order_by(IssuedBook.issue_date.desc()).all()
    elif filter_type == 'overdue':
        all_active = IssuedBook.query.filter_by(is_returned=False).all()
        issues = [i for i in all_active if i.is_overdue]
    elif filter_type == 'returned':
        issues = IssuedBook.query.filter_by(is_returned=True).order_by(IssuedBook.return_date.desc()).all()
    else:  # active
        issues = IssuedBook.query.filter_by(is_returned=False).order_by(IssuedBook.issue_date.desc()).all()

    return render_template('issued_books.html', issues=issues, filter_type=filter_type)


# ═══════════════════════════════════════════════════════════════════════════════
#  API ENDPOINTS (for search autocomplete etc.)
# ═══════════════════════════════════════════════════════════════════════════════
@app.route('/api/search')
def api_search():
    q = request.args.get('q', '').strip()
    if len(q) < 2:
        return jsonify([])

    books = Book.query.filter(
        db.or_(
            Book.title.ilike(f'%{q}%'),
            Book.author.ilike(f'%{q}%'),
            Book.isbn.ilike(f'%{q}%'),
        )
    ).limit(10).all()

    return jsonify([{
        'id': b.id,
        'title': b.title,
        'author': b.author,
        'available': b.available_copies,
        'genre': b.genre,
    } for b in books])


# ═══════════════════════════════════════════════════════════════════════════════
#  RUN
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
