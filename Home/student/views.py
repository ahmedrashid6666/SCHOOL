from django.shortcuts import render

# Create your views here.

def _student(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')   
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        religion = request.POST.get('religion')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        admission_number = request.POST.get('admission_number')
        section = request.POST.get('section')
        student_image = request.Files.get('student_image')


        # Retrieve parent data from the form
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        father_name = request.POST.get('father_name')       
        
        pass
    return render(request, 'students/-student.html')

def student_list(request):
    return render(request, 'students/students.html')

def edit_student(request, student_id):
    return render(request, 'students/edit-student.html', {'student_id': student_id})

def view_student(request, student_id):
    return render(request, 'students/student-details.html', {'student_id': student_id})