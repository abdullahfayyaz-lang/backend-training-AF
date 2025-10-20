from django.shortcuts import render, redirect
from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from rest_framework import generics , filters
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets
from django.contrib import messages
from django.http import HttpResponse
# Create your views here.

def about(request):
    return HttpResponse("This is aboutpage")
