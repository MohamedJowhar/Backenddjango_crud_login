from django.shortcuts import render, redirect, get_object_or_404
from .models import Address
from .form import AddressForm
def login_required_custom(view_func):
    def wrapper(request, *args, **kwargs):
        if 'user_id' not in request.session:
            return redirect('user_login')  # not logged in → redirect
        return view_func(request, *args, **kwargs)
    return wrapper
# Create your views here.
@login_required_custom
def address_list(request):
    addresses = Address.objects.all()
    return render(request, 'address/address_list.html', {'addresses': addresses})



"""
3: return render(request, 'address/address_list.html', {'addresses': addresses})

render() → takes three things:

request → the letter from the browser

'address/address_list.html' → which HTML page to send back

{'addresses': addresses} → data you want to give to that page
3: return render(request, 'address/address_list.html', {'addresses': addresses})

render() → takes three things:

request → the letter from the browser

'address/address_list.html' → which HTML page to send back

{'addresses': addresses} → data you want to give to that page
 """
@login_required_custom
def address_create(request):
    if request.method == 'POST':
        form = AddressForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('address_list')
    else:
        form = AddressForm()
        """hat AddressForm() does

AddressForm() → creates an empty form with input fields for name, street, city.

Example:

User opens the “Add Address” page → form is empty:

Name: _________
Street: _______
City: _________
[Save button]


Django automatically generates these fields from your model."""

        return render(request, 'address/address_form.html', {'form': form})
@login_required_custom
def address_update(request, pk):
    address = get_object_or_404(Address, pk=pk)
    if request.method == 'POST':
        form = AddressForm(request.POST, instance=address)
        if form.is_valid():
            form.save()
            return redirect('address_list')
    else:
        form = AddressForm(instance=address)
    return render(request, 'address/address_form.html', {'form': form})

@login_required_custom
def address_delete(request, pk):
    address = get_object_or_404(Address, pk=pk)
    if request.method == 'POST':
        address.delete()
        return redirect('address_list')

    
    # return render(request, 'address/address_confirm_delete.html', {'address': address})


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import user as MyUser
# Registration view
def user_register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('user_register')

        if MyUser.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('user_register')

        new_user = MyUser(full_name=full_name, username=username)
        new_user.set_password(password)
        messages.success(request, "Registration successful! You can now login.")
        return render(request, 'address/login.html')

    return render(request, 'address/register.html')


# Login view
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = MyUser.objects.get(username=username)
            if user.check_password(password):
                messages.success(request, f"Welcome, {user.full_name}!")
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('address_list')  # dashboard page
            else:
                messages.error(request, "Incorrect password!")
        except MyUser.DoesNotExist:
            messages.error(request, "User not found!")

    return render(request, 'address/login.html')


# Logout view
def user_logout(request):
    # Clear all session data
    request.session.flush()
    messages.success(request, "You have logged out successfully.")
    return redirect('user_login')  #



# 
from rest_framework import viewsets

from .models import Address
from .serializers import AddressSerializer
class AddressViewSet(viewsets.ModelViewSet):
    queryset = Address.objects.all()
    serializer_class = AddressSerializer
# ViewSet for Address model to provide API endpoints
