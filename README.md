# Money Buddy

A clean and intuitive Django-based personal finance tracker to help you manage your income, expenses, and savings.

## Features

- 💰 **Transaction Management**: Full CRUD operations for income and expenses
- 📊 **Financial Overview**: Real-time dashboard showing total income, expenses, and savings
- 🎨 **Modern UI**: Clean, dark-themed interface with responsive design
- 📱 **Mobile Friendly**: Responsive layout that works on all devices
- 🏷️ **Transaction Types**: Categorize transactions as income or expense
- 📝 **Notes Support**: Add optional notes to each transaction

## Technology Stack

- **Backend**: Django 5.2
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS (with CSS Variables)
- **Design**: Custom dark theme with gradient backgrounds

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/money-buddy.git
   cd money-buddy
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Open your browser** and navigate to `http://127.0.0.1:8000`

## Usage

### Managing Transactions

1. **Add Transaction**: Click "Add Transaction" from the home page
2. **View All Transactions**: Click "View Transactions" to see all entries
3. **Edit Transaction**: Click "Edit" on any transaction in the list
4. **Delete Transaction**: Click "Delete" to remove a transaction (with confirmation)

### Dashboard

The home page displays:
- Total Income (green card)
- Total Expenses (red card)
- Current Savings (blue card)

## Project Structure

```
money-buddy/
├── finance/              # Main app
│   ├── migrations/       # Database migrations
│   ├── templates/        # App templates
│   ├── admin.py          # Admin configuration
│   ├── models.py         # Transaction model
│   ├── urls.py           # App URLs
│   └── views.py          # View logic
├── moneybuddy/           # Project settings
│   ├── settings.py       # Django settings
│   ├── urls.py           # Root URL configuration
│   └── wsgi.py           # WSGI config
├── static/               # Static files
│   └── css/
│       └── styles.css    # Custom styles
├── templates/            # Global templates
│   ├── base.html         # Base template
│   ├── home.html         # Homepage
│   └── about.html        # About page
├── db.sqlite3            # SQLite database (gitignored)
└── manage.py             # Django management script
```

## Code Quality

This project follows best practices:
- ✅ Comprehensive docstrings in all Python files
- ✅ PEP 8 compliant code
- ✅ DRY principle (Don't Repeat Yourself)
- ✅ Semantic HTML and CSS
- ✅ No inline styles (all CSS in external file)
- ✅ Django messages framework integrated

## Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/` to:
- Manage transactions with advanced filtering
- Search by title or notes
- Filter by type and date
- Navigate by date hierarchy

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available under the MIT License.

## Future Enhancements

Potential features for future development:
- User authentication and multi-user support
- Transaction categories
- Budget planning
- Expense analytics and charts
- Export to CSV/PDF
- Recurring transactions

## Contact

**Developer**: Fuhad Arangodan

- LinkedIn: [linkedin.com/in/fuhad-arangodan](https://www.linkedin.com/in/fuhad-arangodan)
- GitHub: [Your GitHub Profile](https://github.com/yourusername)

For questions or suggestions, please open an issue on GitHub or connect on LinkedIn.

---

Made with ❤️ using Django
