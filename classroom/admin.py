from django.contrib import admin
from .models import Teacher,Student,QuizResult
from .models import Mark

admin.site.register(Teacher)
admin.site.register(Student)
admin.site.register(QuizResult)
admin.site.register(Mark)
