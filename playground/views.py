from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# this is where we define our views or views function
# a view function take a request and returns a response
#request handler

def say_hello(request):
	# pull data from DB
	# transform data
	return render(request , "hello.html" , {'name' : 'Ankita'})