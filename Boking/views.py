from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(req):
    return render(req, 'index.html')
def ex1(req):
    return HttpResponse("This is ex1 page")
def analyze(req):
    djtext = req.POST.get('text', 'default')
    removepunc = req.POST.get('removepunc', 'default')
    capitalize = req.POST.get('capitalize', 'default')
    extraspaceremover = req.POST.get('extraspaceremover', 'default')
    charcounter = req.POST.get('charcounter', 'default')
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyze = ""
        for char in djtext:
            if char not in punctuations:
                analyze = analyze + char
        params = {'purpose': 'Removed Punctuations', 'analyzed_text': analyze}
        djtext = analyze
       
    if capitalize == "on":
        analyze = ""
        for char in djtext:
            analyze = analyze + char.upper()
        params = {'purpose': 'Capitalized Text', 'analyzed_text': analyze}
        return render(req, 'analyze.html', params)
    if extraspaceremover == "on":
        analyze = ""
        for index, char in enumerate(djtext):
            if not (djtext[index] == " "and djtext[index + 1] == " "):
                analyze = analyze + char
        params = {'purpose': 'Extra Space Remover', 'analyzed_text': analyze}
        djtext = analyze
    if charcounter == "on":
        count = 0
        for char in djtext:
            if char != " ":
                count = count + 1
        analyze = "The number of characters in the given text is: " + str(count)
        params = {'purpose': 'Character Counter', 'analyzed_text': analyze}
        djtext = analyze
    if (removepunc != "on" and capitalize != "on" and extraspaceremover != "on" and charcounter != "on"):
        return HttpResponse("error")
    return render(req, 'analyze.html', params)
    
    
    