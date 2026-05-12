from django.shortcuts import render
from django.db import connection

# Create your views here.

def search_vulnerable(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        sql = "SELECT * FROM products WHERE name LIKE '%" + query + "%'"
        with connection.cursor() as cursor:
            cursor.execute(sql)
            results = cursor.fetchall()
    return render(request, 'search.html',
        {'results': results, 'query': query, 'mode': 'vulnerable'})



def search_secure(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        sql = "SELECT * FROM products WHERE name LIKE %s"
        with connection.cursor() as cursor:
            cursor.execute(sql, ['%' + query + '%'])
            results = cursor.fetchall()
    return render(request, 'search.html',
        {'results': results, 'query': query, 'mode': 'secure'})