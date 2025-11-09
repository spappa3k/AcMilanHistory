from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, HttpResponseNotFound
from django.urls import reverse

# Create your views here.

listYearsRoster = {
    "zero": "2000",
    "one": "2001", 
    "two": "2002",
    "three": "2003",
    "four": "2004",
    "five": "2005",
    "six": "2006",
    "seven": "2007",
    "eight": "2008",
    "nine": "2009"
}
def whichYearByPosition(req, year):
    #url=f"<img src='static/img/{year}.png'>"
    keys=listYearsRoster.keys()
    value=""
    for key in keys:
        if key == year:
            keyToUse=key   
            for y in listYearsRoster:
                if keyToUse == y:
                    value=listYearsRoster[y]            
            if value != "":                         
                return HttpResponse(value)
    
    return whichYear(req, year)

def whichYear(req, num):
    for key in listYearsRoster:
        value=listYearsRoster[key]
        if str(num) == value: 
            return HttpResponseRedirect(reverse("yearInString", args=[key]))
    
    return HttpResponseNotFound("Year not found")