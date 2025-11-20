from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from django.db.models import Sum, Value, DecimalField
from django.db.models.functions import Coalesce
from .models import Transaction


class HomeView(TemplateView):
    """
    Display the home page with financial summary statistics.
    
    Shows total income, total expenses, and current savings calculated
    from all transactions in the database.
    """
    
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        """Add financial summary data to the template context."""
        ctx = super().get_context_data(**kwargs)
        
        # Calculate total income
        income = self._get_total_by_type("income")
        
        # Calculate total expenses
        expenses = self._get_total_by_type("expense")
        
        # Calculate current savings
        savings = income - expenses
        
        ctx.update({
            "total_income": income,
            "total_expenses": expenses,
            "current_savings": savings,
        })
        return ctx
    
    def _get_total_by_type(self, transaction_type):
        """
        Calculate total amount for a specific transaction type.
        
        Args:
            transaction_type: Either 'income' or 'expense'
            
        Returns:
            Decimal: Total amount, or 0 if no transactions exist
        """
        return Transaction.objects.filter(type=transaction_type).aggregate(
            total=Coalesce(
                Sum("amount"),
                Value(0, output_field=DecimalField(max_digits=10, decimal_places=2)),
                output_field=DecimalField(max_digits=10, decimal_places=2),
            )
        )["total"]


class AboutView(TemplateView):
    """Display the about page with application information."""
    
    template_name = "about.html"


class TransactionListView(ListView):
    """
    Display a list of all transactions.
    
    Transactions are ordered by date (most recent first) as defined
    in the Transaction model's Meta class.
    """
    
    model = Transaction
    template_name = "finance/transaction_list.html"
    context_object_name = "transactions"


class TransactionDetailView(DetailView):
    """Display detailed information for a single transaction."""
    
    model = Transaction
    template_name = "finance/transaction_detail.html"


class TransactionCreateView(CreateView):
    """
    Handle creation of new transactions.
    
    Displays a form with all transaction fields and redirects to the
    transaction list upon successful creation.
    """
    
    model = Transaction
    fields = ["title", "amount", "type", "date", "notes"]
    template_name = "finance/transaction_form.html"
    success_url = reverse_lazy("transactions:list")


class TransactionUpdateView(UpdateView):
    """
    Handle updates to existing transactions.
    
    Displays a pre-populated form and redirects to the transaction list
    upon successful update.
    """
    
    model = Transaction
    fields = ["title", "amount", "type", "date", "notes"]
    template_name = "finance/transaction_form.html"
    success_url = reverse_lazy("transactions:list")


class TransactionDeleteView(DeleteView):
    """
    Handle deletion of transactions with confirmation.
    
    Displays a confirmation page before deletion and redirects to the
    transaction list upon successful deletion.
    """
    
    model = Transaction
    template_name = "finance/transaction_confirm_delete.html"
    success_url = reverse_lazy("transactions:list")
