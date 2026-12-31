from django.db import models

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=50)
    created_at = models.DateField(auto_now_add= True)
    
    def __str__(self): # __str__() tells Django what name to display for an object when you view it as text.
       return  self.title
   
#    - def – Defines a method.
# - __str__ – Special Python method that returns a string representation of an object.
# - self – Refers to the current object.
# - return self.title – Returns the title of that particular task.

class Task(models.Model):
    status = [ # These are called choices in Django. List containing the available choices.
        ("Todo" , "Todo"),
        ("In progress" , "In progress"),
        ("Completed" , "Completed")
    ] # - First Todo – Value stored in the database. - Second Todo – Name displayed to the user.
    
    priority = [
        ("Low" , "Low"),
        ("Medium" , "Medium"),
        ("High" , "High")
    ]
    
    task_title = models.CharField(max_length=100)
    task_description = models.TextField(blank=True)
    status = models.CharField(max_length=100 , choices=status , default= "Todo") # Connects the previously defined list of choices to this field. Django uses these choices to provide a dropdown instead of allowing arbitrary status values. When you create a new task without specifying a status, Django automatically assigns "Todo".
    priority = models.CharField(max_length=100, choices= priority , default="Medium")
    due_date = models.DateField() # here balank because we need to add the date ad per user need.
    created_at = models.DateField(auto_now_add= True)
    updated_at = models.DateField(auto_now=True) # refresh the date in each save method 
    
    project = models.ForeignKey(Project , on_delete= models.CASCADE) # is used to connect the Task table with the Project table.
# project = # The field name in your Task model.
# models.ForeignKey() = # Creates a relationship between two database tables.
# Project = # The model we want to connect with. # Here, the Task model is connected to the Project model.
# # on_delete=models.CASCADE = # If a project is deleted, all tasks belonging to that project will also be deleted automatically.
    def __str__(self): # __str__() tells Django what name to display for an object when you view it as text.
           return  self.title
       
