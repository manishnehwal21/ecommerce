from django.shortcuts import render

def admin_login(request):
    if request.method == "GET":
        return render(request, 'adminlogin.html')


def admin_dashboard(request):
    if request.method == "GET":
        return render(request, 'admindashboard.html')