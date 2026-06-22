from django.shortcuts import render



# Create your views here.


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Transaction
from .forms import TransactionForm
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):



    if request.method == 'POST':
        form = TransactionForm(request.POST)

        if form.is_valid():
            transaction = form.save(commit=False)
            transaction.user = request.user
            transaction.save()

            return redirect('dashboard')


    else:
        form = TransactionForm()

    transactions = Transaction.objects.filter(user=request.user)
    income = sum(t.amount for t in transactions if t.type == 'income')
    expense = sum(t.amount for t in transactions if t.type == 'expense')
    balance = income - expense

    context = {
        'transactions': transactions,
        'income': income,
        'expense': expense,
        'balance': balance,
        'form': form,
    }

    return render(request, 'dashboard.html', context)


def delete_transaction(request, id):
    transaction = Transaction.objects.get(id=id)
    transaction.delete()

    return redirect('dashboard')
def edit_transaction(request, id):
    transaction = Transaction.objects.get(id=id)

    if request.method == 'POST':
        form = TransactionForm(request.POST, instance=transaction)

        if form.is_valid():
            form.save()
            return redirect('dashboard')

    else:
        form = TransactionForm(instance=transaction)

    return render(request, 'edit_transaction.html', {'form': form})