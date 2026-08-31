"""1.ASSIGNMENT: HOSPITAL PATIENT RECORD MANAGEMENT SYSTEM:--
A multi-specialty hospital is currently maintaining patient records manually in registers. As the number of patients is increasing, it has become difficult to search, update, and manage records efficiently.
The hospital management has decided to develop a simple Patient Record Management System using Python. The system should store patient information in a nested dictionary where:
Key → Patient ID
Value → Dictionary containing patient details
Each patient record should contain:
Patient Name
Age
Gender
Disease
Doctor Name
Sample Data Structure
{
101:{
    "name":"Ajay",
    "age":35,
    "gender":"Male",
    "disease":"Fever",
    "doctor":"Dr. Sharma"
},
102:{
    "name":"Ravi",
    "age":42,
    "gender":"Male",
    "disease":"Diabetes",
    "doctor":"Dr. Gupta"
}
}
Menu Driven Program
Display the following menu repeatedly until the user chooses Exit.
=====================================
 HOSPITAL PATIENT MANAGEMENT SYSTEM
=====================================
1. Add New Patient
2. Search Patient
3. Update Patient Disease
4. Delete Patient Record
5. Display All Patients
6. Count Total Patients
7. Display Patients By Disease
8. Display Oldest Patient
9. Display Youngest Patient
10. Exit
Functional Requirements
1. Add New Patient
Accept the following information from the user:
Patient ID
Patient Name
Age
Gender
Disease
Doctor Name
Store the record in the nested dictionary.
Validation:
If the Patient ID already exists, display:
Patient ID already exists.
2. Search Patient
Accept Patient ID from the user.
If the patient exists, display complete information.
Sample Output
Patient ID : 101
Name       : Ajay
Age        : 35
Gender     : Male
Disease    : Fever
Doctor     : Dr. Sharma
If Patient ID is not found:
Patient Record Not Found
3. Update Patient Disease
Accept Patient ID.
If found:
Ask for new disease.
Update the disease information.
Sample Output
Disease Updated Successfully
4. Delete Patient Record
Accept Patient ID.
If found:
Remove the patient record.
Sample Output
Patient Record Deleted Successfully
Otherwise:
Patient Not Found
5. Display All Patients
Display all patient records in a formatted manner.
Sample Output
--------------------------------
Patient ID : 101
Name       : Ajay
Age        : 35
Disease    : Fever
Doctor     : Dr. Sharma
--------------------------------
Patient ID : 102
Name       : Ravi
Age        : 42
Disease    : Diabetes
Doctor     : Dr. Gupta
6. Count Total Patients
Display the total number of patients currently stored.
Sample Output
Total Patients : 25
7. Display Patients By Disease
Accept a disease name from the user.
Display all patients suffering from that disease.
Sample Output
Enter Disease : Fever
101  Ajay
108  Aman
115  Neha
If no patient is found:
No Patient Found
8. Display Oldest Patient
Find and display the patient having the highest age.
Sample Output
Oldest Patient Details
Patient ID : 110
Name       : Ravi
Age        : 68
Disease    : Diabetes
Doctor     : Dr. Gupta
9. Display Youngest Patient
Find and display the patient having the minimum age.
Sample Output
Youngest Patient Details
Patient ID : 121
Name       : Riya
Age        : 4
Disease    : Viral Fever
Doctor     : Dr. Mehta
10. Exit
Terminate the application.
Sample Output
Thank You For Using Hospital Patient Management System"""
#_________________________________________________________________________________________
print("MENU\n")
print("""
=====================================
 HOSPITAL PATIENT MANAGEMENT SYSTEM
=====================================
1. Add New Patient
2. Search Patient
3. Update Patient Disease
4. Delete Patient Record
5. Display All Patients
6. Count Total Patients
7. Display Patients By Disease
8. Display Oldest Patient
9. Display Youngest Patient
10. Exit
     """)
patient={
101:{
    "name":"Ajay",
    "age":35,
    "gender":"Male",
    "disease":"Fever",
    "doctor":"Dr. Sharma"
},
102:{
    "name":"Ravi",
    "age":42,
    "gender":"Male",
    "disease":"Diabetes",
    "doctor":"Dr. Gupta"
}
}


n=int(input("Enter Your Choice = "))
match n:
    case 1:
        name=input("Enter Name : ")    
        age=int(input("Enter Age : "))
        gen=input("Enter Gender : ")
        dis=input("Enter Diseases : ")
        doc=input("Enter Doctor : ")
        id=int(input("Enter ID : "))
        patient[id] = {"name":name,"age":age,"gender":gen,"diseases":dis,"doctor":doc}
    case 2:
        id = int(input("Enter Patient ID : "))
        for k,v in patient[id].items():
            print(k," : ",v)
    case 3:
        id=int(input("Enter Patient ID : "))
        dis=input("Enter New Diseases : ")
        patient[id["diseases"]]=dis
    case 4:
        id = int(input("Enter Patient ID : "))
        del Patient[id]
    case 5:
        for k,v in patient.items():
            print("-------------------------------------------")
            print(k,":",v)
            print("--------------------------------------------")
    case 6:
        count = 0
        for i in patient:
            count+=1
        print("Total Patients : ",count)
    case 7:
        dis=input("Enter Diseases : ")        
        for k,v in patient.items():
            if patient[k["diseases"]]==dis:
                print(patient[k["id"]]," : ",patient[k[name]])
    case 8:
        print("Oldest Patient Details")
        m=0
        for k,v in patient.items():
            if m<patient[0["age"]]:
                m=k
        for k,v in patient[m]:
            print(k," : ",v)
    case 9:
        print("youngest Patient Details")
        m=0
        for k,v in patient.items():
            if m>patient[0["age"]]:
                m=k
        for k,v in patient[m]:
            print(k," : ",v)
    case 10:
        print("Thank you")


         



