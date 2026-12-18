
from django.shortcuts import render
from datetime import date
# Create your views here.
class User:
    def __init__(self,username,age):
        self.username=username
        self.age=age
def home(request):
    context={
        "name":"Roman Rayamajhi",
        "age":22,
        "skill":["Python","Django","HTML","CSS"],
        "date":date.today(),
        "user":User("pranisha",22),
        "blog":{
            "name":"My First Blog",
            "content":"This is my first blog.",
        },
        "bool":True,
    }
    return render(request,"home.html",context)
def home_details(request):
    post={
        "title":"My First Blog",
        "content":"This is my first blog.",
        "CREATED_AT":date.today(),
        "comment":[
            {
                "user":"Roman",
                "message":"Nice blog.",
                "rating":5,
            },
            {
                "user":"Roman",
                "message":"Nice blog.",
                "rating":5,
            },
            {
                "user":"Roman",
                "message":"Nice blog.",
                "rating":5,
            },
        ],
        "price":100.

        
    }
    return render(request,"home_details.html",{"post":post})
    
def control_flow(request):
    post_list=[
        {
            "title":"Post 1",
            "content":"Content 1",
        },
        {
            "title":"Post 2",
            "content":"Content 2",
        },
        {
            "title":"Post 3",
            "content":"Content 3",
        },
    ]
    context={
        "post_list":post_list,
        
    }
    return render(request,"control_flow.html",context)