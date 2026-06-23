from django.db import models
from django.utils.text import slugify
from django.conf import settings
from django.db import IntegrityError, transaction
from django.core.validators import RegexValidator

validate_phoneNumber= RegexValidator(
    regex= r'^\d{10}$',
    message= "Phone Number should be 10 digit"
)
# Create your models here.
class Parent(models.Model):
    father_name= models.CharField(max_length= 100)
    father_occupation= models.CharField(max_length= 100, null= True, blank= True)
    father_mobile= models.CharField(max_length= 15, validators= [validate_phoneNumber])
    father_email= models.EmailField(max_length= 100, null= True, blank= True)
    mother_name= models.CharField(max_length= 100)
    mother_occupation= models.CharField(max_length= 100, null= True, blank= True)
    mother_mobile= models.CharField(max_length= 15, validators= [validate_phoneNumber])
    mother_email= models.EmailField(max_length= 100, null= True, blank= True)
    present_address= models.TextField()
    permanent_address= models.TextField()

    def __str__(self):
        return f"{self.father_name} & {self.mother_name}"

class Student(models.Model):
    first_name= models.CharField(max_length=100)
    last_name= models.CharField(max_length=100)
    student_id= models.CharField(max_length=100, unique= True)
    gender= models.CharField(max_length=100, choices=[('', 'Select Gender'),('Male', 'Male'), ('Female', 'Female'), ("Other", 'Other')]) #(' '': Stored in Database', 'Select Gender: Shown in Forms/Admin)
    date_of_birth= models.DateField()
    student_class= models.CharField(max_length=100)
    religion= models.CharField(max_length=100, null= True, blank= True)
    joining_date= models.DateField()
    student_email= models.EmailField(max_length= 100)
    student_number= models.CharField(max_length= 15, validators= [validate_phoneNumber])
    admission_number= models.CharField(max_length=100)
    section= models.CharField(max_length=10)
    student_image= models.ImageField(upload_to='students/')
    parent = models.OneToOneField(Parent, on_delete=models.CASCADE)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, related_name='student_profile')
    slug= models.SlugField(max_length= 255, unique= True, blank= True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def save(self, *args, **kwargs):
        if self.slug:
            return super().save(*args, **kwargs)

        base_slug = slugify(
            f"{self.first_name}-{self.last_name}-{self.student_id}"
        )
        unique_slug = base_slug
        num = 1

        while True:
            try:
                self.slug = unique_slug

                with transaction.atomic():
                    return super().save(*args, **kwargs)

            except IntegrityError:
                unique_slug = f"{base_slug}-{num}"
                num += 1
                
# def save(self, *args, **kwargs):
#     if not self.slug:
#         base_slug = slugify(f"{self.first_name}-{self.last_name}-{self.student_id}")
#         unique_slug = base_slug
#         num = 1

#         while Student.objects.filter(slug=unique_slug).exists():
#             unique_slug = f"{base_slug}-{num}"
#             num += 1

#         self.slug = unique_slug

#     super().save(*args, **kwargs)
