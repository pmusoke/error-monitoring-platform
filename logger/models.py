from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class User(AbstractUser):
    pass


class Project(models.Model):
    name = models.CharField()
    creator = models.ForeignKey(User, on_delete=models.CASCADE)
    platform = models.CharField()
    timing = models.DateTimeField(auto_now_add=True)

    def serialise(self):
        return {
            "id": self.id,
            "name": self.name,
            "platform": self.platform,
            "creator": self.creator,
            "timing": self.timing.strftime("%d %b %Y, %I:%M %p")
        }
    

class Error(models.Model):
    related_project = models.ForeignKey(Project, on_delete=models.CASCADE)
    error_type = models.CharField()
    error_value = models.CharField()
    error_traceback = models.CharField()
    file_name = models.CharField()
    line_number = models.CharField()
    name = models.CharField()
    line = models.CharField()
    timing = models.DateTimeField(auto_now_add=True)
    viewed = models.BooleanField(default=False)
    addressed = models.BooleanField(default=False)

    def serialise(self):
        return {
            "id": self.id,
            "project_id": self.related_project.id,
            "project_name": self.related_project.name,
            "type": self.error_type,
            "value": self.error_value,
            "traceback": self.error_traceback,
            "file_name": self.file_name,
            "line_number": self.line_number,
            "name": self.name,
            "line": self.line,
            "timing": self.timing.strftime("%d %b %Y, %I:%M %p"),
            "viewed": self.viewed,
            "addressed": self.addressed
        }




class Error_Line(models.Model):
    related_error = models.ForeignKey(Error, on_delete=models.CASCADE)
    individual_line = models.CharField()

    
    def serialise(self):
        return {
            "id": self.id,
            "related_error": self.related_error.id,
            "individual_line": self.individual_line,
        }

    
    def __str__(self):
        return f"{self.related_error}, {self.individual_line}"

    





