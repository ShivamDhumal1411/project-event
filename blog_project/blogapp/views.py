from django.shortcuts import render, Http404
from django.shortcuts import render
from .models import EmpDetails
from .models import CustomerDetails

POSTS = [
    {'id': 1, 'title': 'Getting started with Django', 'short': 'Intro to Django and project setup.', 'content': 'Full content for Django getting started...'},
    {'id': 2, 'title': 'Templates & Static Files', 'short': 'How templates and static assets work.', 'content': 'Full content about template inheritance and static files...'},
    {'id': 3, 'title': 'Deploying Django', 'short': 'Basics of deployment and WSGI.', 'content': 'Full content about deploying Django apps...'},
]

def home(request):
    return render(request, 'blogapp/home1.html', {'posts': POSTS})

def post_detail(request, post_id):
    post = next((p for p in POSTS if p['id'] == post_id), None)
    if not post:
        raise Http404("Post not found")
    return render(request, 'blogapp/post_detail.html', {'post': post})


def show_employees(request):
    employees = EmpDetails.objects.all()
    return render(request, 'blogapp/emplist.html', {"employees": employees})


def show_customers(request):
    customers = CustomerDetails.objects.all()
    return render(request, 'blogapp/customer_list.html', {"customers": customers})

#forms and crud

from django.shortcuts import render, redirect, get_object_or_404
from .models import CustomerDetails
from .forms import CustomerForm

# CREATE CUSTOMER
def add_customer(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_list')  # redirect after saving
    else:
        form = CustomerForm()
    return render(request, 'blogapp/add_customer.html', {'form': form})


# UPDATE CUSTOMER
def update_customer(request, pk):
    customer = get_object_or_404(CustomerDetails, id=pk)
    form = CustomerForm(request.POST or None, instance=customer)

    if form.is_valid():
        form.save()
        return redirect('customer_list')

    return render(request, 'blogapp/update_customer.html', {'form': form, 'customer': customer})


# LIST CUSTOMERS (for redirect)
def customer_list(request):
    customers = CustomerDetails.objects.all()
    return render(request, 'blogapp/customer_list.html', {'customers': customers})

# DELETE CUSTOMER
def delete_customer(request, pk):
    customer = get_object_or_404(CustomerDetails, id=pk)

    if request.method == "POST":
        customer.delete()
        return redirect('customer_list')

    #return render(request, 'delete_customer.html', {'customer': customer})

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import CustomerDetails
from .serializers import CustomerDetailsSerializer


# -----------------------------
# SHOW ALL CUSTOMERS (GET)
# -----------------------------
@api_view(['GET'])
def show_details(request):
    customers = CustomerDetails.objects.all()
    serializer = CustomerDetailsSerializer(customers, many=True)
    return Response(serializer.data)


# --------------------------------------
# GET / UPDATE / DELETE ONE CUSTOMER
# --------------------------------------
@api_view(['GET', 'PUT', 'DELETE'])
def customerdetails(request, id):

    # Fetch customer by ID
    try:
        customer = CustomerDetails.objects.get(id=id)
    except CustomerDetails.DoesNotExist:
        return Response({'message': 'Customer not found'}, status=404)

    # GET -> Show one customer
    if request.method == 'GET':
        serializer = CustomerDetailsSerializer(customer)
        return Response(serializer.data)

    # PUT -> Update customer
    if request.method == 'PUT':
        serializer = CustomerDetailsSerializer(customer, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Customer updated successfully',
                'data': serializer.data
            })
        return Response(serializer.errors, status=400)

    # DELETE -> Delete customer
    if request.method == 'DELETE':
        customer.delete()
        return Response({'message': 'Customer deleted successfully'})
