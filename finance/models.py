from django.db import models


class Transaction(models.Model):
    """
    Represents a financial transaction (income or expense).
    
    Attributes:
        title: Short description of the transaction
        amount: Monetary value (max 10 digits, 2 decimal places)
        type: Transaction type (income or expense)
        date: Date when the transaction occurred
        notes: Optional additional information about the transaction
    """
    
    TRANSACTION_TYPES = [
        ("income", "Income"),
        ("expense", "Expense"),
    ]

    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=7, choices=TRANSACTION_TYPES)
    date = models.DateField()
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        """Return string representation of the transaction."""
        return f"{self.title} ({self.type}) - {self.amount}"
    
    @property
    def formatted_amount(self):
        """Return formatted amount with currency symbol."""
        return f"₹{self.amount:,.2f}"
    
    @property
    def is_income(self):
        """Check if transaction is income type."""
        return self.type == "income"
    
    @property
    def is_expense(self):
        """Check if transaction is expense type."""
        return self.type == "expense"
