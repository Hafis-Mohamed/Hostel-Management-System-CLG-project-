from django.shortcuts import render,redirect,HttpResponse,get_object_or_404
from .models import studentregister,parentregister,MessDetails,StudentFeedback,ParentFeedback,LeaveRequest
from django.contrib.auth import logout
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request,'index.html')
from django.db.models import F
from django.shortcuts import render, redirect
from .models import studentregister, StudentFeedback, ParentFeedback, Rooms, MatronRegister, LeaveRequest

def admindash(request):
    if 'us' in request.session:
        try:
            scount = studentregister.objects.count()
            sfcount = StudentFeedback.objects.count()
            pfcount = ParentFeedback.objects.count()
            rcount = Rooms.objects.count()
            mcount = MatronRegister.objects.count()
            lcount = LeaveRequest.objects.count()
            pcount = Payment.objects.count()
            vcount = VisitorRequest.objects.count()
            
            # Count of vacant rooms where student_count < max_capacity
            vacant_rooms_count = Rooms.objects.filter(student_count__lt=F('max_capacity')).count()

            return render(request, 'admindash.html', {
                'scount': scount,
                'sfcount': sfcount,
                'pfcount': pfcount,
                'rcount': rcount,
                'mcount': mcount,
                'lcount': lcount,
                'vacant_rooms_count': vacant_rooms_count,
                'pcount' : pcount,
                'vcount' : vcount
            })
        except:
            return redirect('adminlogin')
    else:
        return redirect('adminlogin')


def studentreg(request):
    if request.method=='POST':
        name=request.POST.get('sname')
        email=request.POST.get('email')
        phoneno=request.POST.get('phno')
        image=request.FILES.get('img')
        studentid=request.POST.get('stid')
        password=request.POST.get('paswrd')
        DOB=request.POST.get('dob')
        age=request.POST.get('age')
        fathername=request.POST.get('fname')
        mothername=request.POST.get('mname')
        parentno=request.POST.get('parentno')
        admissionno=request.POST.get('admno')
        joindate=request.POST.get('jdate')
        department=request.POST.get('dpt')
        bloodgroup=request.POST.get('bloodgrp')
        gender=request.POST.get('gender')
        address=request.POST.get('adrs')
        if studentregister.objects.filter(email=email,stid=studentid).exists(): 
            alert="<script>alert('This user already exists');window.location.href='/index/' ;</script>"  #change this when login page gets created(index)
            return HttpResponse(alert)
        object=studentregister(sname=name,
                               email=email,
                               phno=phoneno,
                               img=image,
                               stid=studentid,
                               paswrd=password,
                               dob=DOB,
                               adrs=address,
                               age=age,
                               fname=fathername,
                               mname=mothername,
                               admno=admissionno,
                               jdate=joindate,
                               dpt=department,
                               bloodgrp=bloodgroup,
                               gender=gender,
                               parentno=parentno,
                               )
        object.save()
        return redirect('parentregister',email)   #change index when login 
    return render(request,'studentregister.html')

def studentlog(request):
    if request.method == "POST":
        studentid=request.POST.get("stid")
        password=request.POST.get("paswrd")
        st=studentregister.objects.filter(stid=studentid,paswrd=password)
        if st:
            st1=studentregister.objects.get(stid=studentid,paswrd=password)
            id=st1.id
            studentid=st1.stid
            password=st1.paswrd
            request.session["id"]=id
            request.session["stid"]=studentid
            request.session["paswrd"]=password
            return redirect('studentdash') 
        return render(request,'studentlogin.html',{'error':'incorrect studentid or password'})
    return render(request,'studentlogin.html')

def adminlog(request):
    if request.method == 'POST':
        username=request.POST.get("usrn")
        password=request.POST.get("paswrd")
        u="admin"
        p="12345678"
        if username==u and password==p:
            request.session['us']=username
            request.session['pw']=password
            return redirect("admindash")
        return render(request,'adminlogin.html',{'error':'incorrect username or password'})
    return render(request,'adminlogin.html')
        
from django.http import Http404

from django.http import Http404

def parentreg(request, email):
    studen = studentregister.objects.get(email=email)
    print(studen.email)
    if request.method == 'POST':
        parentname = request.POST.get('pname')
        phoneno = request.POST.get('phno')
        address = request.POST.get('adrs')
        parentid = request.POST.get('pid')
        password = request.POST.get('pas')

        try:
            # Get the student object by email
            student = studentregister.objects.get(email=email)
        except studentregister.DoesNotExist:
            # Handle case where no student is found
            return render(request, 'parentregister.html', {'error': 'Student not found with this email'})
        except studentregister.MultipleObjectsReturned:
            # Handle case where multiple students are found with the same email
            return render(request, 'parentregister.html', {'error': 'Multiple students found with the same email'})

        # Create a new parentregister object and save
        object = parentregister(
            pname=parentname,
            svname=student,  # Pass the actual student instance here
            phno=phoneno,
            pid=parentid,
            pas=password,
            adrs=address,
            # Removed sname from here because it's not a valid field in parentregister
        )
        object.save()

        return redirect('studentlist')  # Redirect to the appropriate page after successful registration

    return render(request, 'parentregister.html',{'studen':studen})

def parentlog(request):
    if request.method == "POST":
        parentid=request.POST.get("parentid")
        password=request.POST.get("paswrd")
        p=parentregister.objects.filter(pid=parentid,pas=password)
        if p:
            p1=parentregister.objects.get(pid=parentid,pas=password)
            id=p1.id
            parentid=p1.pid
            password=p1.pas
            request.session["id"]=id
            request.session["pid"]=parentid
            request.session["pas"]=password
            return redirect('parentdash') 
        return render(request,'parentlogin.html',{'error':'incorrect parentid or password'})
    return render(request,'parentlogin.html')

from django.shortcuts import render
from .models import parentregister

def parentdash(request):
    if 'pid' in request.session:
        spid = request.session['pid']
        try:
            parent = parentregister.objects.get(pid=spid)
            student = parent.svname  # Assuming svname is the student linked to the parent
            
            # Pass the student (stid) to the template
            return render(request, 'parent_dash.html', {'student': student})
        except parentregister.DoesNotExist:
            return HttpResponse("<script>alert('Please log in');window.location.href = '/parentlogin/';</script>")
    else:
        return HttpResponse("<script>alert('Please log in');window.location.href = '/parentlogin/';</script>")


def matronlog(request):
    if request.method == 'POST':
        username=request.POST.get("usrn")
        password=request.POST.get("paswrd")
        u="warden"
        p="12345678"
        if username==u and password==p:
            request.session["u"]=username
            request.session["p"]=password
            return redirect("matrondash")
        return render(request,'matronlogin.html',{'error':'incorrect username or password'})
    return render(request,'matronlogin.html')
        
def liststudents(request):
    st=studentregister.objects.all()
    return render(request,'studentlist.html',{'std':st})

def delstudent(request,sid):
    try:
        dl=studentregister.objects.get(id=sid)
        dl.delete()
        alert="<script>alert('Student deleted successfully'); window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)
    except:
        alert="<script>alert('Unexpected error occured'); window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)

def editstudent(request,sid):
    try:
        dl=studentregister.objects.get(id=sid)
    except:
        alert="<script>alert('Unexpected error occured'); window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)
    if request.method=='POST':
        name=request.POST.get('sname')
        email=request.POST.get('email')
        phoneno=request.POST.get('phno')
        image=request.FILES.get('img')
        studentid=request.POST.get('stid')
        password=request.POST.get('paswrd')
        DOB=request.POST.get('dob')
        age=request.POST.get('age')
        fathername=request.POST.get('fname')
        mothername=request.POST.get('mname')
        parentno=request.POST.get('parentno')
        admissionno=request.POST.get('admno')
        joindate=request.POST.get('jdate')
        department=request.POST.get('dpt')
        bloodgroup=request.POST.get('bloodgrp')
        gender=request.POST.get('gender')
        address=request.POST.get('adrs')
        if email!=dl.email and  studentregister.objects.filter(email=email).exists(): 
            alert="<script>alert('This user already exists');window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
            return HttpResponse(alert)
        dl.sname=name
        dl.email=email
        dl.phno=phoneno
        if image:
            dl.img=image
        dl.stid=studentid
        dl.paswrd=password
        dl.dob=DOB
        dl.age=age
        dl.fname=fathername
        dl.mname=mothername
        dl.parentno=parentno
        dl.admno=admissionno
        dl.jdate=joindate
        dl.dpt=department
        dl.bloodgrp=bloodgroup
        dl.gender=gender
        dl.adrs=address
        dl.save()
        alert="<script>alert('Profile updated successfully');window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)
    else:
        return render(request,'editprofile.html',{'std':dl})

def editparent(request,pid):
    try:
        dl=parentregister.objects.get(id=pid)
    except:
        alert="<script>alert('Unexpected error occured'); window.location.href='/studentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)
    if request.method=='POST':
        parentname=request.POST.get('pname')
        phoneno=request.POST.get('phno')
        address=request.POST.get('adrs')
        parentid=request.POST.get('pid')
        password=request.POST.get('pas')

        
        dl.pname=parentname
        dl.phno=phoneno
        dl.adrs=address
        dl.pid=parentid
        dl.pas=password
        dl.save()
        alert="<script>alert('Parent updated successfully');window.location.href='/parentlist/' ;</script>"  #change this when login page gets created(index)
        return HttpResponse(alert)
    else:
        return render(request,'editparentprofile.html',{'std':dl})

def about(request):
    return render(request,'about.html')

def matrondash(request):
    if 'u' in request.session:
        try:
            scount=studentregister.objects.count()
            sfcount=StudentFeedback.objects.count()
            pfcount=ParentFeedback.objects.count()
            rcount=Rooms.objects.count()
            mcount=MatronRegister.objects.count()
            lcount=LeaveRequest.objects.count()
            vacant_rooms_count = Rooms.objects.filter(student_count__lt=F('max_capacity')).count()
            pcount = Payment.objects.count()
            vcount = VisitorRequest.objects.count()
            print(scount)
            return render(request,'matrondash.html',{'scount':scount, 'rcount':rcount, 'lcount':lcount, 'sfcount':sfcount, 'pfcount':pfcount, 'mcount':mcount, 'vacant_rooms_count':vacant_rooms_count, 'pcount':pcount, 'vcount':vcount})
        except:
            return redirect('matronlogin')
    else:
        return redirect('matronlogin')

def liststudentsmatron(request):
    st=studentregister.objects.all()
    return render(request,'studentlistmatron.html',{'std':st})

def userlogout(request):
    return render(request,'logout.html')
def logout(request):
    request.session.flush()
    return redirect('index')

def listparents(request):
    st=parentregister.objects.all()
    return render(request,'parentlist.html',{'std':st})

def listparentsmatron(request):
    st=parentregister.objects.all()
    return render(request,'parentlistmatron.html',{'std':st})



def studentdash(request):
    if 'stid' in request.session:
        stid=request.session.get('stid')
        st=get_object_or_404(studentregister,stid=stid)
        st1={
            'name':st.sname,
            'image':st.img,
            'department':st.dpt,
        }
        return render(request,'studentdash.html',st1)
    else:
        return redirect('studentlogin')

def studentprofile(request):
    stid=request.session.get('stid')
    st=get_object_or_404(studentregister,stid=stid)
    st1={
        'name':st.sname,
        'email':st.email,
        'phoneno':st.phno,
        'image':st.img,
        'dob':st.dob,
        'address':st.adrs,
        'age':st.age,
        'fname':st. fname,
        'mname':st.mname,
        'admissionno':st.admno,
        'jdate':st.jdate,
        'department':st.dpt,
        'bloodgroup':st.bloodgrp,
        'gender':st.gender,
        'parentno':st.parentno,
    }
    return render(request,'studentprofile.html',st1)

def parentprofile(request):
    pid=request.session.get('pid')
    stu=get_object_or_404(studentregister,stid=pid)
    stu1={
        'name':stu.sname,
        'email':stu.email,
        'phoneno':stu.phno,
        'image':stu.img,
        'dob':stu.dob,
        'address':stu.adrs,
        'age':stu.age,
        'fname':stu. fname,
        'mname':stu.mname,
        'admissionno':stu.admno,
        'jdate':stu.jdate,
        'department':stu.dpt,
        'bloodgroup':stu.bloodgrp,
        'gender':stu.gender,
        'parentno':stu.parentno,
    }
    return render(request,'parentprofile.html',stu1)



# views.py
from django.shortcuts import render
from django.http import HttpResponse
from .models import MessDetails

# views.py
from django.shortcuts import render, redirect
from django import forms
from .models import MessDetails

# Custom form fields without using ModelForm
def mess(request):
    if request.method == 'POST':
        # Get data from the POST request
        weekday = request.POST.get('weekday')
        breakfast = request.POST.get('breakfast')
        lunch = request.POST.get('lunch')
        snack = request.POST.get('snack')
        dinner = request.POST.get('dinner')
        
        # Check if all required fields are filled
        if weekday and breakfast and lunch and snack and dinner:
            # Create a new MessDetails entry
            MessDetails.objects.create(
                weekday=weekday,
                breakfast=breakfast,
                lunch=lunch,
                snack=snack,
                dinner=dinner
            )
            return redirect('mess')  # Redirect to avoid resubmission

    return render(request, 'mess.html')

def mess_list(request):
    mess = MessDetails.objects.all()
    return render(request,'mess_list.html',{'mess':mess})

def mess_list_admin(request):
    mess1 = MessDetails.objects.all()
    return render(request,'mess_list_admin.html',{'mess1':mess1})

def messlist_view(request):
    mes = MessDetails.objects.all()
    return render(request,'messlist_view.html',{'mes':mes})


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import MessDetails

def mess_edit(request, id):
    # Fetch the mess entry by its ID
    mess_item = get_object_or_404(MessDetails, id=id)
    
    if request.method == 'POST':
        # Update the mess entry with the submitted form data
        mess_item.weekday = request.POST.get('weekday')
        mess_item.breakfast = request.POST.get('breakfast')
        mess_item.lunch = request.POST.get('lunch')
        mess_item.snack = request.POST.get('snack')
        mess_item.dinner = request.POST.get('dinner')
        
        # Save the updated mess item to the database
        mess_item.save()
        
        # Display a success message and redirect to the list of mess items
        messages.success(request, "Mess details updated successfully!")
        return redirect('/mess_list/')  # Redirect to the mess list page
    
    # Render the edit form with the current mess item details
    return render(request, 'mess_edit.html', {'mess_item': mess_item})



from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import StudentFeedback, studentregister

def submit_feedback(request):
    # Check if email is present in the session
    stid = request.session.get('stid')

    if not stid:
        return HttpResponse("<script>alert('Please log in to submit feedback.');window.location.href = '/login/';</script>")

    try:
        # Fetch student by email
        student = studentregister.objects.get(stid=stid)
    except studentregister.DoesNotExist:
        return HttpResponse("<script>alert('Student not found. Please log in again.');window.location.href = '/login/';</script>")

    if request.method == 'POST':
        feedback_text = request.POST.get('feedback')
        rating = request.POST.get('rating')

        # Validate the input
        if feedback_text and rating:
            # Create and save the feedback
            feedback = StudentFeedback(student=student, feedback=feedback_text, rating=rating)
            feedback.save()
            return redirect('studentdash')  # Redirect to the student's dashboard or any other page
        else:
            error_message = "Please provide feedback and select a rating."
            return render(request, 'submit_feedback.html', {'error_message': error_message})

    return render(request, 'submit_feedback.html')


def view_feedback(request):
    feed=StudentFeedback.objects.all()
    feed1=ParentFeedback.objects.all()
    return render(request,'view_feedback.html',{'feed':feed,'feed1':feed1})


def viewfeedback_matron(request):
    feeds=StudentFeedback.objects.all()
    feeds1=ParentFeedback.objects.all()
    return render(request,'viewfeedback_matron.html',{'feeds':feeds,'feeds1':feeds1})


def parent_feedback(request):
    # Check if email is present in the session
    pid = request.session.get('pid')

    if not pid:
        return HttpResponse("<script>alert('Please log in to submit feedback.');window.location.href = '/login/';</script>")

    try:
        # Fetch student by email
        parent = parentregister.objects.get(pid=pid)
    except parentregister.DoesNotExist:
        return HttpResponse("<script>alert('Student not found. Please log in again.');window.location.href = '/login/';</script>")

    if request.method == 'POST':
        feedback_text = request.POST.get('feedback')
        rating = request.POST.get('rating')

        # Validate the input
        if feedback_text and rating:
            # Create and save the feedback
            feedback = ParentFeedback(parent=parent, feedback=feedback_text, rating=rating)
            feedback.save()
            return redirect('parent_dash')  # Redirect to the student's dashboard or any other page
        else:
            error_message = "Please provide feedback and select a rating."
            return render(request, 'parent_feedback.html', {'error_message': error_message})

    return render(request, 'parent_feedback.html')







from .import models


def billpayment(request,stid):
    if 'pid' in request.session:
        spid=request.session['pid']
        try:
            parent=models.parentregister.objects.get(pid=spid)
            st=get_object_or_404(studentregister,stid=stid)
            st1={
                'name':st.sname,
                'image':st.img,
                'department':st.dpt,
                'admissionno':st.admno,
                'stid': st.stid, 
            }
        except models.parentregister.DoesNotExist:
            return HttpResponse("<script>alert('Please log in');window.location.href = '/parentlogin/';</script>")
        return render(request,'billpayment.html',{'p':parent,'st':st1})
    return HttpResponse("<script>alert('Please log in');window.location.href = '/parentlogin/';</script>")







from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Notification,Pnotification

def notifications(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Notification.objects.create(
                message=message
            )
            messages.success(request, "Notification added successfully!")
            return redirect('nlist') 
        else:
            messages.error(request, "Message field cannot be empty.")
            return redirect('notifications')
    else:
        return render(request, 'notifications.html')


def nlist(request):
    n=models.Notification.objects.all()
    return render(request,'nlist.html',{'n':n})

def view_latest_noti(request):
    latest_entry = Notification.objects.latest('created_at')  # Get latest by created_at field
    return render(request, 'latest_noti.html', {'latest_entry': latest_entry})

def all_notifications(request):
    noti=models.Notification.objects.all()
    return render(request,'all_notifications.html',{'noti':noti})



def pnotifications(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Pnotification.objects.create(
                message=message
            )
            messages.success(request, "Notification added successfully!")
            return redirect('pnlist') 
        else:
            messages.error(request, "Message field cannot be empty.")
            return redirect('pnotifications')
    else:
        return render(request, 'pnotifications.html')

def pnlist(request):
    p=models.Pnotification.objects.all()
    return render(request,'pnlist.html',{'p':p})

def view_latest_pnoti(request):
    latest_entry = Pnotification.objects.latest('created_at')  # Get latest by created_at field
    return render(request, 'latest_pnoti.html', {'latest_entry': latest_entry})

def all_pnotifications(request):
    noti=models.Pnotification.objects.all()
    return render(request,'all_pnotifications.html',{'noti':noti})

def notices(request):
    return render(request,'notices.html')

def feestructure(request):
    return render(request,'feestructure.html')


from django.shortcuts import render
from .models import MessDetails

def mess_menu(request):
    mess_details = MessDetails.objects.all()  # Fetch all mess details from the database
    return render(request, 'mess_menu.html', {'mess_details': mess_details})


def rulesregulations(request):
    return render(request,'rulesregulations.html')





# Room Allocation
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Rooms, studentregister, parentregister

# Add Room View (unchanged)
def add_room(request):
    if request.method == 'POST':
        room_no = request.POST.get('room_no')
        gender = request.POST.get('gender')
        fees = request.POST.get('fees')
        
        room = Rooms(
            room_no=room_no,
            gender=gender,
            fees=fees
        )
        room.save()
        messages.success(request, 'Room added successfully!')
        return redirect('view_rooms')
    
    return render(request, 'add_room.html')

# View Rooms (Updated to reflect parents)
def view_rooms(request):
    rooms = Rooms.objects.all()
    
    # Apply filters if provided
    gender_filter = request.GET.get('gender')
    status_filter = request.GET.get('status')
    capacity_filter = request.GET.get('capacity')
    
    if gender_filter:
        rooms = rooms.filter(gender=gender_filter)
    
    if status_filter:
        if status_filter == 'occupied':
            rooms = rooms.filter(status=True)
        elif status_filter == 'vacant':
            rooms = rooms.filter(status=False)
    
    if capacity_filter:
        if capacity_filter == 'available':
            rooms = rooms.filter(student_count__lt=models.F('max_capacity'))
        elif capacity_filter == 'full':
            rooms = rooms.filter(student_count=models.F('max_capacity'))
    
    context = {
        'rooms': rooms,
    }
    return render(request, 'view_rooms.html', context)

# Allocate Students and Parents
def allocate_students(request, room_id):
    room = get_object_or_404(Rooms, id=room_id)
    
    # Debug print - check what gender the room has
    print(f"Room gender: {room.gender}")
    
    # Note the change here: We're not using .lower() since your model choices are ('Male', 'male')
    # We also change rooms=None to exclude rooms to handle case where rooms relationship might not be initialized
    students = studentregister.objects.filter(
        gender=room.gender,  # Match exactly what's in the room's gender field
    ).exclude(
        rooms__isnull=False  # Exclude students who are already allocated to a room
    )
    
    # Debug print - check if we found any students
    print(f"Found {students.count()} unallocated students of {room.gender} gender")
    
    # List a few student details to debug
    for student in students[:5]:  # Just check the first 5 for debugging
        print(f"Student: {student.sname}, Gender: {student.gender}")
    
    if request.method == 'POST':
        student_id = request.POST.get('student')  # Get single student ID from dropdown
        
        if student_id:  # Check if a student was selected
            if room.student_count < room.max_capacity:  # Check capacity
                student = get_object_or_404(studentregister, id=student_id)
                # Double-check student isn't already in any room
                if not hasattr(student, 'rooms') or not student.rooms.exists():  # Ensure student is unallocated
                    room.students.add(student)
                    # Add the student's parent to the room dynamically
                    parents = parentregister.objects.filter(svname=student)
                    for parent in parents:
                        if parent not in room.parents.all():
                            room.parents.add(parent)
                    
                    room.student_count = room.students.count()
                    room.status = room.student_count > 0
                    room.save()
                    
                    parent_names = ", ".join([p.pname for p in parents]) if parents else "N/A"
                    messages.success(request, f'Student {student.sname} and parent(s) {parent_names} allocated successfully!')
                else:
                    messages.error(request, f'Student {student.sname} is already allocated to another room!')
            else:
                messages.error(request, 'Room capacity exceeded!')
        else:
            messages.error(request, 'Please select a student!')
        return redirect('allocate_students', room_id=room_id)  # Stay on same page to add more students
    
    # Get available students (not in any room) for this room's gender
    context = {
        'room': room,
        'available_students': students,
        'allocated_students': room.students.all()
    }
    return render(request, 'allocate_students.html', context)

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Rooms, studentregister, parentregister

def deallocate_student(request, room_id, student_id):
    room = get_object_or_404(Rooms, id=room_id)
    student = get_object_or_404(studentregister, id=student_id)

    # Remove student from the room
    room.students.remove(student)
    room.student_count -= 1
    room.save()


    messages.success(request, f"{student.sname} has been removed from Room {room.room_no}.")
    return redirect('view_rooms')  # Redirect to the room list or another relevant page

    

from django.shortcuts import render, redirect
from .models import parentregister, Rooms

def allocated_rooms(request):
    if "id" in request.session:
        parent = parentregister.objects.get(id=request.session["id"])
        allocated_rooms = parent.rooms.all()  
        return render(request, 'allocated_rooms.html', {'parent': parent, 'allocated_rooms': allocated_rooms})
    return redirect('parentlogin') 

from datetime import datetime

def visitor(request):
    if 'id' in request.session:
        email = request.session['id']
        parent = parentregister.objects.get(id=email)

        if request.method=='POST':
            date=request.POST.get('date')
            relation=request.POST.get('relation')
            message=request.POST.get('message')

            models.VisitorRequest(parent=parent, date=date,relation=relation, message=message).save()
            return redirect('parentdash')
        else:
            return render(request,'visitor.html')
    return redirect('parentlogin')

def view_visitors(request):
    visit=models.VisitorRequest.objects.all()
    return render(request,'view_visitor.html',{'visit':visit})

from django.shortcuts import render, redirect, get_object_or_404
from .models import VisitorRequest

def update_visitor_status(request, visitor_id):
    visitor = get_object_or_404(VisitorRequest, id=visitor_id)
    
    if request.method == "POST":
        new_status = request.POST.get('status')
        visitor.status = new_status
        visitor.save()
        return redirect('view_visitors')

    return render(request, 'update_visitor_status.html', {'visitor': visitor})

def view_request(request):
    if 'id' in request.session:
        email = request.session['id']
        visit=models.VisitorRequest.objects.filter(parent=email)
        return render(request,'view_request.html',{'visit':visit})
    return redirect('parentlogin')

def requests(request):
    return render(request,'requests.html')



# Payment
import json
import razorpay
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import Rooms, parentregister, Payment

# Configure Razorpay client
razorpay_client = razorpay.Client(
    auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
)

@csrf_exempt
def initiate_payment(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            room_id = data.get('room_id')
            amount = data.get('amount')
            
            # Get the parent and room objects
            parent = parentregister.objects.get(id=request.session["id"])
            room = Rooms.objects.get(id=room_id)
            
            # Convert amount to paisa (Razorpay requires amount in smallest currency unit)
            amount_in_paisa = int(float(amount) * 100)
            
            # Create a Razorpay Order
            razorpay_order = razorpay_client.order.create({
                'amount': amount_in_paisa,
                'currency': 'INR',
                'receipt': f'room_{room_id}_parent_{parent.id}',
                'payment_capture': 1  # Auto-capture
            })
            
            # Save the order details in your database
            payment = Payment(
                parent=parent,
                room=room,
                amount=amount,
                order_id=razorpay_order['id'],
                status='pending'
            )
            payment.save()
            
            return JsonResponse({
                'status': 'success',
                'order_id': razorpay_order['id'],
                'amount': amount_in_paisa,
                'key_id': settings.RAZORPAY_KEY_ID
            })
        
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=400)
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)

@csrf_exempt
def confirm_payment(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            payment_id = data.get('payment_id')
            order_id = data.get('order_id')
            signature = data.get('signature')
            room_id = data.get('room_id')
            
            # Verify the payment signature
            params_dict = {
                'razorpay_payment_id': payment_id,
                'razorpay_order_id': order_id,
                'razorpay_signature': signature
            }
            
            # Verify signature
            is_valid = razorpay_client.utility.verify_payment_signature(params_dict)
            
            if is_valid:
                # Update payment status in the database
                payment = Payment.objects.get(order_id=order_id)
                payment.payment_id = payment_id
                payment.signature = signature
                payment.status = 'completed'
                payment.save()
                
                # Optional: Update room payment status if needed
                # room = Rooms.objects.get(id=room_id)
                # room.payment_status = True
                # room.save()
                
                return JsonResponse({'status': 'success'})
            else:
                payment = Payment.objects.get(order_id=order_id)
                payment.status = 'failed'
                payment.save()
                
                return JsonResponse({'status': 'error', 'message': 'Payment verification failed'}, status=400)
        
        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            }, status=400)
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request method'}, status=405)

def view_allocated_room(request):
    if 'id' in request.session:
        email = request.session['id']
        student = studentregister.objects.get(id=email)
        allocated_rooms = student.rooms.all()
        return render(request, 'view_allocated_room.html', {'student': student, 'allocated_rooms': allocated_rooms})
    return redirect('studentlogin')

def admin_view_rooms(request):
    rooms = Rooms.objects.all()
    return render(request, 'admin_view_rooms.html', {'rooms': rooms})



# Attendance

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from django.http import HttpResponseRedirect
from django.urls import reverse

from .models import Rooms, Attendance, StudentAttendance
from .models import studentregister  

def room_list_for_attendance(request):
    """View to list all rooms for attendance taking"""
    rooms = Rooms.objects.all()
    return render(request, 'room_list_for_attendance.html', {'rooms': rooms})



def take_attendance(request, room_id):
    """View to take attendance for a specific room"""
    room = get_object_or_404(Rooms, id=room_id)
    students = room.students.all()
    
 
    today = timezone.now().date()
    attendance, created = Attendance.objects.get_or_create(room=room, date=today)
    
    if request.method == 'POST':
    
        for student in students:
            is_present = request.POST.get(f'attendance_{student.id}') == 'present'
            remarks = request.POST.get(f'remarks_{student.id}', '')
            
            
            student_attendance, _ = StudentAttendance.objects.update_or_create(
                attendance=attendance,
                student=student,
                defaults={'is_present': is_present, 'remarks': remarks}
            )
        
        messages.success(request, f'Attendance for Room {room.room_no} recorded successfully.')
        return redirect('room_list_for_attendance')
    
    
    for student in students:
        try:
            record = StudentAttendance.objects.get(attendance=attendance, student=student)
            student.is_present = record.is_present
            student.remarks = record.remarks
        except StudentAttendance.DoesNotExist:
            student.is_present = False
            student.remarks = ''
    
    context = {
        'room': room,
        'students': students,
        'date': today
    }
    return render(request, 'take_attendance.html', context)

from django.shortcuts import render, get_object_or_404
from django.utils import timezone

def view_attendance_history(request, room_id):
    """View to see attendance history for a room"""
    room = get_object_or_404(Rooms, id=room_id)
    attendance_records = Attendance.objects.filter(room=room).order_by('-date')
    
    
    attendance_data = []
    for record in attendance_records:
        present = record.student_records.filter(is_present=True).count()
        total = record.student_records.count()
        absent = total - present
        percentage = (present / total * 100) if total > 0 else 0
        
        attendance_data.append({
            'record': record,
            'present': present,
            'absent': absent,
            'total': total,
            'percentage': int(percentage)  
        })

    return render(request, 'attendance_history.html', {
        'room': room,
        'attendance_data': attendance_data,
        'today': timezone.now().date()
    })

def attendance_detail(request, attendance_id):
    """View to see details of a specific attendance record"""
    attendance = get_object_or_404(Attendance, id=attendance_id)
    student_records = StudentAttendance.objects.filter(attendance=attendance)
    
    
    total_students = student_records.count()
    present_count = student_records.filter(is_present=True).count()
    absent_count = total_students - present_count
    
    attendance_percentage = (present_count / total_students * 100) if total_students > 0 else 0
    
    context = {
        'attendance': attendance,
        'student_records': student_records,
        'total_students': total_students,
        'present_count': present_count,
        'absent_count': absent_count,
        'attendance_percentage': attendance_percentage
    }
    
    return render(request, 'attendance_detail.html', context)



# Admin Attendance View
def admin_room_list_for_attendance(request):
    """View to list all rooms for attendance taking"""
    rooms = Rooms.objects.all()
    return render(request, 'admin_room_list_for_attendance.html', {'rooms': rooms})

def admin_view_attendance_history(request, room_id):
    """View to see attendance history for a room"""
    room = get_object_or_404(Rooms, id=room_id)
    attendance_records = Attendance.objects.filter(room=room).order_by('-date')
    
    
    attendance_data = []
    for record in attendance_records:
        present = record.student_records.filter(is_present=True).count()
        total = record.student_records.count()
        absent = total - present
        percentage = (present / total * 100) if total > 0 else 0
        
        attendance_data.append({
            'record': record,
            'present': present,
            'absent': absent,
            'total': total,
            'percentage': int(percentage)  
        })

    return render(request, 'admin_attendance_history.html', {
        'room': room,
        'attendance_data': attendance_data,
        'today': timezone.now().date()
    })

def admin_attendance_detail(request, attendance_id):
    """View to see details of a specific attendance record"""
    attendance = get_object_or_404(Attendance, id=attendance_id)
    student_records = StudentAttendance.objects.filter(attendance=attendance)
    
    
    total_students = student_records.count()
    present_count = student_records.filter(is_present=True).count()
    absent_count = total_students - present_count
    
    attendance_percentage = (present_count / total_students * 100) if total_students > 0 else 0
    
    context = {
        'attendance': attendance,
        'student_records': student_records,
        'total_students': total_students,
        'present_count': present_count,
        'absent_count': absent_count,
        'attendance_percentage': attendance_percentage
    }
    
    return render(request, 'admin_attendance_detail.html', context)


# Parent Attendance View

def parent_view_attendance_history(request, room_id):
    """View to see attendance history for a room"""
    room = get_object_or_404(Rooms, id=room_id)
    attendance_records = Attendance.objects.filter(room=room).order_by('-date')
    
    
    attendance_data = []
    for record in attendance_records:
        present = record.student_records.filter(is_present=True).count()
        total = record.student_records.count()
        absent = total - present
        percentage = (present / total * 100) if total > 0 else 0
        
        attendance_data.append({
            'record': record,
            'present': present,
            'absent': absent,
            'total': total,
            'percentage': int(percentage)  
        })

    return render(request, 'parent_attendance_history.html', {
        'room': room,
        'attendance_data': attendance_data,
        'today': timezone.now().date()
    })

def parent_attendance_detail(request, attendance_id):
    """View to see details of a specific attendance record"""
    attendance = get_object_or_404(Attendance, id=attendance_id)
    student_records = StudentAttendance.objects.filter(attendance=attendance)
    
    
    total_students = student_records.count()
    present_count = student_records.filter(is_present=True).count()
    absent_count = total_students - present_count
    
    attendance_percentage = (present_count / total_students * 100) if total_students > 0 else 0
    
    context = {
        'attendance': attendance,
        'student_records': student_records,
        'total_students': total_students,
        'present_count': present_count,
        'absent_count': absent_count,
        'attendance_percentage': attendance_percentage
    }
    
    return render(request, 'parent_attendance_detail.html', context)

def send_leave_application(request):
    if 'id' in request.session:
        email=request.session['id']
        student=studentregister.objects.get(id=email)
        if request.method == 'POST':
            start_date = request.POST.get('start_date')
            end_date = request.POST.get('end_date')
            no_days = request.POST.get('no_days')
            reason = request.POST.get('reason')

            models.LeaveRequest(student=student,start_date=start_date, end_date=end_date, no_days=no_days, reason=reason).save()
            alert="<Script>alert('Leave application send Successfully');window.location.href='/studentdash/';</Script>"
            return HttpResponse(alert)
        return render(request, 'leave_application.html')
    return redirect('studentlogin')

def application_status(request):
    if 'id' in request.session:
        email=request.session['id']
        student=studentregister.objects.get(id=email)
        status=models.LeaveRequest.objects.filter(student=student)
        return render(request, 'application_status.html',{'status':status})
    return redirect('studentlogin')

def view_leave_application(request):
    leave=models.LeaveRequest.objects.all()
    return render(request, 'view_leave_application.html',{'leave':leave})

def update_leave_status(request):
    if request.method == 'POST':
        leave_id = request.POST.get('leave_id')
        status = request.POST.get('status')
        
        leave = models.LeaveRequest.objects.get(id=leave_id)
        leave.status = status
        leave.save()
        
        return redirect('view_leave_application')
    return redirect('view_leave_application')


# Matron Notification

def mnotifications(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Notification.objects.create(
                message=message
            )
            messages.success(request, "Notification added successfully!")
            return redirect('mnlist') 
        else:
            messages.error(request, "Message field cannot be empty.")
            return redirect('mnotifications')
    else:
        return render(request, 'mnotifications.html')


def mnlist(request):
    n=models.Notification.objects.all()
    return render(request,'mnlist.html',{'n':n})




def mpnotifications(request):
    if request.method == 'POST':
        message = request.POST.get('message')
        if message:
            Pnotification.objects.create(
                message=message
            )
            messages.success(request, "Notification added successfully!")
            return redirect('mpnlist') 
        else:
            messages.error(request, "Message field cannot be empty.")
            return redirect('mpnotifications')
    else:
        return render(request, 'mpnotifications.html')

def mpnlist(request):
    p=models.Pnotification.objects.all()
    return render(request,'mpnlist.html',{'p':p})


def mnotices(request):
    return render(request,'mnotices.html')

def view_details(request, sid):
    student=studentregister.objects.get(id=sid)
    return render(request,'view_details.html',{'student':student})

def matron_view_details(request, sid):
    student=studentregister.objects.get(id=sid)
    return render(request,'matron_view_details.html',{'student':student})

from django.shortcuts import render
from .models import MatronRegister

def view_matron(request):
    matrons = MatronRegister.objects.all()
    return render(request, 'view_matron.html', {'matrons': matrons})

def viewmatron(request):
    matrons = MatronRegister.objects.all()
    return render(request, 'viewmatron.html', {'matrons': matrons})

def view_matron_details(request):
    matron = MatronRegister.objects.all()
    return render(request, 'view_matron_details.html', {'matron': matron})

# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import MatronRegister

def add_matron(request):
    if request.method == 'POST':
        matron_name = request.POST.get('matron_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        face_image = request.FILES.get('face_image')
        
        matron = MatronRegister(
            matron_name=matron_name,
            phone=phone,
            address=address,
            face_image=face_image
        )
        matron.save()
        return redirect('matron_list')
    
    return render(request, 'add_matron.html')

def matron_list(request):
    matrons = MatronRegister.objects.all()
    return render(request, 'matron_list.html', {'matrons': matrons})

def delete_matron(request, pk):
    # Simply find the matron and delete it, then redirect
    matron = get_object_or_404(MatronRegister, pk=pk)
    matron.delete()
    return redirect('matron_list')

from django.shortcuts import render, get_object_or_404
from .models import Payment

def payment_details(request):
    payments = Payment.objects.all()  # Get all payments
    return render(request, 'payment_details.html', {'payments': payments})

def payement_dtls(request):
    payments = Payment.objects.all()  # Get all payments
    return render(request, 'payment_dtls.html', {'payments': payments})

from django.shortcuts import render, get_object_or_404
from .models import LeaveRequest

def leave_request_list(request):
    leave_requests = LeaveRequest.objects.all()
    return render(request, 'leave_request_list.html', {'leave_requests': leave_requests})

def leave_request_detail(request, pk):
    leave_request = get_object_or_404(LeaveRequest, pk=pk)
    return render(request, 'leave_request_detail.html', {'leave_request': leave_request})

from django.shortcuts import render
from .models import VisitorRequest

def visitor_requests(request):
    if 'us' in request.session:
        requests = VisitorRequest.objects.all().order_by('-date')
        return render(request, 'visitor_requests.html', {'requests': requests})
    else:
        return redirect('adminlogin')

