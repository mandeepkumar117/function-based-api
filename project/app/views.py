from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import Student
from .serializers import Stu_serealizers
from rest_framework.renderers import JSONRenderer
from rest_framework.response import Response
from rest_framework.decorators import api_view


from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from app.models import Student
from app.serializers import Stu_serealizers

# Create your views here.
# def stu_list(request):
#     stu=Student.objects.all()
#     print(stu)
#     serializer=Stu_serealizers(stu,many=True)
#     print("serializer=",serializer)
#     print(serializer.data)    
#     return JsonResponse(serializer.data,safe=False) 
#     # json_data=JSONRenderer().render(serializer.data)
#     # print("json_data=",json_data)
#     # return HttpResponse(json_data,content_type='application/json')
# def stu_details(request):
#     pass

# @csrf_exempt
@api_view(['GET','POST'])
def stu_list(request):
    """
    List all code snippets, or create a new snippet.
    """
    if request.method == 'GET':
        snippets = Student.objects.all()
        serializer = Stu_serealizers(snippets, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        # data = JSONParser().parse(request)
        serializer = Stu_serealizers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        else:
            return Response(serializer.errors, status=400)


# @csrf_exempt
@api_view(['GET','PATCH','PUT','DELETE'])
def stu_details(request, pk):
    """
    Retrieve, update or delete a code snippet.
    """
    try:
        snippet = Student.objects.get(id=pk)
    except Student.DoesNotExist:
        return Response(status=404)

    if request.method == 'GET':
        serializer = Stu_serealizers(snippet)
        return Response(serializer.data)

    elif request.method == 'PUT':
        # data = JSONParser().parse(request)
        serializer = Stu_serealizers(snippet, data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)
    
    elif request.method == 'PATCH':
        # data = JSONParser().parse(request)
        serializer = Stu_serealizers(snippet, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    elif request.method == 'DELETE':
        snippet.delete()
        return Response(status=204)
