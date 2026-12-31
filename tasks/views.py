from django.shortcuts import render

# Create your views here.
from rest_framework.response import Response # Response is used to send data back to the client, usually as JSON. 
from rest_framework.views import APIView  # APIView is used to create API views and handle HTTP requests.
from tasks.models import Project,Task
from tasks.serializers import ProjectSerializer, TaskSerializer
from django.shortcuts import get_object_or_404 # used to return 404 error as the reslnse is no there or invalid case or returing answer.
from rest_framework import status # Provides HTTP status codes such as 200, 201, 400 and 404.as per developers need

class ProjectListCreateView(APIView):
    def get(self,request):
        datas = Project.objects.all()
        serializer = ProjectSerializer(datas , many = True)
        # return Response(serializer.data)
        return Response(serializer.data , status= status.HTTP_202_ACCEPTED) # not common wat as per developers need we can gave status.
        # return Response(serializer.data, status=status.HTTP_201_ACCEPTED) # serializer.data – Returns the saved record.# HTTP_201_CREATED – Indicates that a new record was accepeted.

    def post(self,request):
        serializer = ProjectSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response("Added successsfully" , status= status.HTTP_201_CREATED)
        return Response("invalid data", status= status.HTTP_401_UNAUTHORIZED)

class ProjectRetrieveUpdateDeleteView(APIView):
    def get_object(self,pk): # get_object() – your own method name.
        return get_object_or_404(Project, id = pk) # returns the project if found; otherwise, returns a 404 Not Found response.
# the method get_object is used to get the object of the project with the given id, # if not found it will ret 404 error  

## to retrieve a specific object from the Model project
    def get(self,request,pk):
        datas = self.get_object(pk) # Calls the get_object() method that you created earlier.
        serializer = ProjectSerializer(datas)
        return Response(serializer.data,status= status.HTTP_200_OK)
    
# simple: # DELETE - Delete a specific project
#     def delete(self, request, pk):
#        datas = self.get_object(pk)
#        datas.delete()
#        return Response("Project deleted", status=status.HTTP_200_OK)
    
# DELETE - Delete a specific project
    def delete(self, request, pk):
        project = get_object_or_404(Project, id=pk)
        project.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)