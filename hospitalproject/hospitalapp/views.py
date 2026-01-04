from django.shortcuts import render,HttpResponse,redirect
from . models import Doctor
from . models import Patient
from django.contrib import messages 

def home(request):
    return render(request,"home.html")
    


def all_doctor(request):
    doctors = Doctor.objects.all()
    return render(request, 'all_doctor.html', {'doctors': doctors})


def viewall_doctor(request):
    doctors = Doctor.objects.all()  #  all doctor records from the database
    return render(request, 'viewall_doctor.html', {'doctors': doctors})




def all_patient(request):
    patients = Patient.objects.all()
    return render(request, 'all_patient.html', {'patients': patients})


def viewall_patient(request):
    patients = Patient.objects.all()
    return render(request, 'viewall_patient.html', {'patients': patients})










from django.shortcuts import render, redirect
from .models import Doctor

def add_doctor(request):
    if request.method == 'POST':
        doctor_id = request.POST.get('doctor_id')
        doctor_name = request.POST.get('doctor_name')
        doctor_phone = request.POST.get('doctor_phone')
        specialization = request.POST.get('specialization')
        experience = request.POST.get('experience')
        consultation_fee = request.POST.get('consultation_fee')

        if not doctor_phone:
            return render(request, 'add_doctor.html', {'error': '.'})

        Doctor.objects.create(
            doctor_id=doctor_id,
            doctor_name=doctor_name,
            doctor_phone=doctor_phone,
            specialization=specialization,
            experience=experience,
            consultation_fee=consultation_fee
        )

        return redirect('viewall_doctor') 

    return render(request, 'add_doctor.html')


    


def add_patient(request):
    if request.method == 'POST':
        patient_id = request.POST['patient_id']
        patient_name = request.POST['patient_name']
        gender = request.POST.get('gender') 
        patient_phone=request.POST['patient_phone']
        Address = request.POST['Address']
        
        new_patient = Patient(patient_id=patient_id, patient_name=patient_name, gender=gender, patient_phone=patient_phone, Address=Address)
        new_patient.save() 
        messages.success(request,"patient has been added successfully")
        return redirect('viewall_patient') 

    elif request.method =='GET':
        return render(request,'add_patient.html')
    else:
        return HttpResponse("Exception Occured")




    
def search_doctor(request):
    if request.method == "POST":
        doctor_id = request.POST.get('doctor_id', '')
        doctor_name = request.POST.get('doctor_name', '')
        specialization = request.POST.get('doctor_specialization', '')

        doctors = Doctor.objects.filter(
            doctor_id__icontains=doctor_id,
            doctor_name__icontains=doctor_name,
            specialization__icontains=specialization,
        )

        return render(request, 'search_doctor.html', {
            'doctors': doctors,
            'doctor_id': doctor_id,
            'doctor_name': doctor_name,
            'specialization': specialization
        })

    return render(request, 'search_doctor.html')




    

def search_patient(request):
    if request.method == "POST":
        patient_id = request.POST.get('patient_id', '')
        patient_name = request.POST.get('patient_name', '')
       

        patients = Patient.objects.filter(
            patient_id__icontains=patient_id,
            patient_name__icontains=patient_name,
           
        )

        return render(request, 'search_patient.html', {
            'patients': patients,
            'patient_id': patient_id,
            'patient_name':patient_name,
            
        })

    return render(request, 'search_patient.html')





from django.shortcuts import get_object_or_404, redirect, render


def delete_doctor(request, id):  
    doctor = get_object_or_404(Doctor, id=id)
    if request.method == 'POST':
        doctor.delete()
        return redirect('all_doctor')  
    return render(request, 'delete_doctor.html', {'doctor': doctor})




def delete_patient(request,patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        patient.delete()
        return redirect('all_patient')  
    return render(request, 'delete_patient.html', {'patient': patient})


def update_doctor(request, doctor_id):  
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        doctor.doctor_name = request.POST.get('doctor_name')
        doctor.doctor_phone = request.POST.get('doctor_phone')
        doctor.specialization= request.POST.get('specialization')
        doctor.save()
        return redirect('all_doctor')
    return render(request, 'update_doctor.html', {'doctor': doctor})




def update_patient(request, patient_id):  
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':

         patient.patient_id = request.POST.get('patient_id')
         patient.patient_name = request.POST.get('patient_name')
        
         patient.save()
         return redirect('all_patient')
    return render(request, 'update_patient.html', {'patient': patient})



def HOSPITAL_UPDATE(request):
        if request.method == 'POST':

          doctor_id = request.POST.get('doctor_id')
          doctor_name = request.POST['doctor_name']
          specialization = request.POST['specialization']
          doctor_phone=request.POST['doctor_phone']
          experience = request.POST['experience']
          consultation_fee=request.POST['consultation_fee']
          


          doctor1 =Doctor.objects.get(id=doctor_id) 
          doctor1.doctor_name =doctor_name
          doctor1.doctor_id =doctor_id
          doctor1.specialization  =specialization
          doctor1.doctor_phone =doctor_phone
          doctor1.experience=experience
          doctor1.consultation_fee=consultation_fee
          
          doctor1.save()
          messages.success(request,"Your doctor profile has been updated successfully")
          return redirect('delete_doctor')

        return render(request, 'update_doctor.html')


def HOSPITALS_UPDATE(request):
        if request.method == 'POST':
          

          patient_name = request.POST['patient_name']
          patient_id = request.POST['patient_id']
          patient_phone = request.POST['patient_phone']
          gender = request.POST['gender']
          Address = request.POST['Address']

          patient1 = Patient.objects.get(id=patient_id) 
          patient1.patient_name =patient_name
          patient1.patient_id =patient_id
          patient1.patient_phone =patient_phone
          patient1.gender =gender
          patient1.Address =Address
          patient1.save() 
          messages.success(request,"Your patient profile has been updated successfully")
          return redirect('delete_patient')

        return render(request, 'update_patient.html')



