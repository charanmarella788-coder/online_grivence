from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
import pymysql
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from datetime import date
from googletrans import Translator

global uname, logged_department
translator = Translator()

def UpdateStatus(request):
    if request.method == 'GET':
        global user
        tid = request.GET.get('tid', False)
        status = request.GET.get('status', False)
        if status == "0":
            status = "Under Processing"
        else:
            status = "Closed"
        db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        db_cursor = db_connection.cursor()
        student_sql_query = "update grievance set status='"+status+"' where ticket_no='"+tid+"'"
        db_cursor.execute(student_sql_query)
        db_connection.commit()
        output = "Grievance status sucessfully updated as "+status        
        context= {'data':output}
        return render(request, 'DepartmentScreen.html', context)

def GrievanceRequest(request):
    if request.method == 'GET':
        global uname, logged_department
        output='<table border=1 align=center width=100%><tr><th><font size="" color="black">Ticket No</th><th><font size="" color="black">Grievance Username/th>'
        output += '<th><font size="" color="black">Department Name</th><th><font size="" color="black">Original Grievance Language Text</th>'
        output += '<th><font size="" color="black">English Grieveance Text</th><th><font size="" color="black">Grievance Date</th>'
        output += '<th><font size="" color="black">Grievance Handling Status</th>'
        output += '<th><font size="" color="black">Under Processing</th>'
        output += '<th><font size="" color="black">Closed</th></tr>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * from grievance where department_name='"+logged_department+"' and status!='Closed'")
            rows = cur.fetchall()
            for row in rows:
                output += '<tr><td><font size="" color="black">'+str(row[0])+'</td><td><font size="" color="black">'+str(row[1])+'</td>'
                output += '<td><font size="" color="black">'+str(row[2])+'</td><td><font size="" color="black">'+str(row[3])+'</td>'
                output += '<td><font size="" color="black">'+str(row[4])+'</td><td><font size="" color="black">'+str(row[5])+'</td>'
                output += '<td><font size="" color="black">'+str(row[6])+'</td>'
                if row[6] == 'Pending':
                    output += '<td><a href=\'UpdateStatus?tid='+str(row[0])+'&status=0\'><font size=3 color=black>Click Here (Under Process)</font></a></td>'
                else:
                    output += '<td><font size="" color="black">--</td>'
                output += '<td><a href=\'UpdateStatus?tid='+str(row[0])+'&status=1\'><font size=3 color=black>Click Here (Closed)</font></a></td></tr>'                        
        output += "</table><br/><br/><br/><br/>"        
        context= {'data':output}
        return render(request, 'UserScreen.html', context)

def ViewGrievanceStatus(request):
    if request.method == 'GET':
        global uname
        output='<table border=1 align=center width=100%><tr><th><font size="" color="black">Ticket No</th><th><font size="" color="black">Grievance Username/th>'
        output += '<th><font size="" color="black">Department Name</th><th><font size="" color="black">Original Grievance Language Text</th>'
        output += '<th><font size="" color="black">English Grieveance Text</th><th><font size="" color="black">Grievance Date</th>'
        output += '<th><font size="" color="black">Grievance Handling Status</th></tr>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * from grievance where username='"+uname+"'")
            rows = cur.fetchall()
            for row in rows:
                output += '<tr><td><font size="" color="black">'+str(row[0])+'</td><td><font size="" color="black">'+str(row[1])+'</td>'
                output += '<td><font size="" color="black">'+str(row[2])+'</td><td><font size="" color="black">'+str(row[3])+'</td>'
                output += '<td><font size="" color="black">'+str(row[4])+'</td><td><font size="" color="black">'+str(row[5])+'</td>'
                output += '<td><font size="" color="black">'+str(row[6])+'</td></tr>'
        output += "</table><br/><br/><br/><br/>"        
        context= {'data':output}
        return render(request, 'UserScreen.html', context)

def ReportGrievanceAction(request):
    if request.method == 'POST':
        global uname, translator
        dept = request.POST.get('t1', False)
        language = request.POST.get('t2', False)
        data = request.POST.get('t3', False)
        data = data.strip()
        translated = data
        ticket = 0
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select max(ticket_no) from grievance")
            rows = cur.fetchall()
            for row in rows:
                ticket = row[0]
                break
        if ticket is not None:
            ticket += 1
        else:
            ticket = 1
        if language != 'English':
            translated = translator.translate(data).text
        status = "Error in logging your Grievance. Please try after sometime"   
        db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        db_cursor = db_connection.cursor()
        student_sql_query = "INSERT INTO grievance(ticket_no,username,department_name,original_complaint,english_complaint,complaint_date,status) VALUES('"+str(ticket)+"','"+uname+"','"+dept+"','"+data+"','"+translated+"','"+str(date.today())+"','Pending')"
        db_cursor.execute(student_sql_query)
        db_connection.commit()
        print(db_cursor.rowcount, "Record Inserted")
        if db_cursor.rowcount == 1:
            status = 'Your Grievance Successfully registered with ticket no = '+str(ticket)+"<br/><br/><br/>"
        context= {'data':status}
        return render(request, 'UserScreen.html', context)

def ReportGrievance(request):
    if request.method == 'GET':
        output = '<tr><td><font size="" color="black">Department&nbsp;Name</b></td><td><select name="t1">'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select department_name from department")
            rows = cur.fetchall()
            for row in rows:
                output += '<option value="'+row[0]+'">'+row[0]+'</option>'
        output += "</select></td></tr>"
        context= {'data1':output}
        return render(request, 'ReportGrievance.html', context)

def ViewUserGrievance(request):
    if request.method == 'GET':
        output='<table border=1 align=center width=100%><tr><th><font size="" color="black">Ticket No</th><th><font size="" color="black">Grievance Username</th>'
        output += '<th><font size="" color="black">Department Name</th><th><font size="" color="black">Original Grievance Language Text</th>'
        output += '<th><font size="" color="black">English Grieveance Text</th><th><font size="" color="black">Grievance Date</th>'
        output += '<th><font size="" color="black">Grievance Handling Status</th></tr>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * from grievance")
            rows = cur.fetchall()
            for row in rows:
                output += '<tr><td><font size="" color="black">'+str(row[0])+'</td><td><font size="" color="black">'+str(row[1])+'</td>'
                output += '<td><font size="" color="black">'+str(row[2])+'</td><td><font size="" color="black">'+str(row[3])+'</td>'
                output += '<td><font size="" color="black">'+str(row[4])+'</td><td><font size="" color="black">'+str(row[5])+'</td>'
                output += '<td><font size="" color="black">'+str(row[6])+'</td></tr>'
        output += "</table><br/><br/><br/><br/>"        
        context= {'data':output}
        return render(request, 'GovernmentScreen.html', context)

def ViewDepartment(request):
    if request.method == 'GET':
        output='<table border=1 align=center width=100%><tr><th><font size="" color="black">Department Name</th><th><font size="" color="black">Employee Name</th>'
        output += '<th><font size="" color="black">Department Contact No</th><th><font size="" color="black">Employee Contact No</th>'
        output += '<th><font size="" color="black">Username</th><th><font size="" color="black">Password</th><th><font size="" color="black">Department Description</th></tr>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * from department")
            rows = cur.fetchall()
            for row in rows:
                output += '<tr><td><font size="" color="black">'+str(row[0])+'</td><td><font size="" color="black">'+str(row[1])+'</td>'
                output += '<td><font size="" color="black">'+str(row[2])+'</td><td><font size="" color="black">'+str(row[3])+'</td>'
                output += '<td><font size="" color="black">'+str(row[4])+'</td><td><font size="" color="black">'+str(row[5])+'</td>'
                output += '<td><font size="" color="black">'+str(row[6])+'</td></tr>'
        output += "</table><br/><br/><br/><br/>"        
        context= {'data':output}
        return render(request, 'GovernmentScreen.html', context)

def ViewDepartment(request):
    if request.method == 'GET':
        output='<table border=1 align=center width=100%><tr><th><font size="" color="black">Department Name</th><th><font size="" color="black">Employee Name</th>'
        output += '<th><font size="" color="black">Department Contact No</th><th><font size="" color="black">Employee Contact No</th>'
        output += '<th><font size="" color="black">Username</th><th><font size="" color="black">Password</th><th><font size="" color="black">Department Description</th></tr>'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * from department")
            rows = cur.fetchall()
            for row in rows:
                output += '<tr><td><font size="" color="black">'+str(row[0])+'</td><td><font size="" color="black">'+str(row[1])+'</td>'
                output += '<td><font size="" color="black">'+str(row[2])+'</td><td><font size="" color="black">'+str(row[3])+'</td>'
                output += '<td><font size="" color="black">'+str(row[4])+'</td><td><font size="" color="black">'+str(row[5])+'</td>'
                output += '<td><font size="" color="black">'+str(row[6])+'</td><</tr>'
        output += "</table><br/><br/><br/><br/>"        
        context= {'data':output}
        return render(request, 'GovernmentScreen.html', context)

def AddDepartmentAction(request):
    if request.method == 'POST':
        dept = request.POST.get('t1', False)
        ename = request.POST.get('t2', False)
        dept_contact = request.POST.get('t3', False)
        emp_contact = request.POST.get('t4', False)
        user = request.POST.get('t5', False)
        password = request.POST.get('t6', False)
        desc = request.POST.get('t7', False) 
        status = 'none'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username from department where username = '"+user+"' or department_name='"+dept+"'")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == email:
                    status = 'Given Username/department already exists'
                    break
        if status == 'none':
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO department(department_name,employee_name,department_contact_no,employee_contact_no,username,password,department_desc) VALUES('"+dept+"','"+ename+"','"+dept_contact+"','"+emp_contact+"','"+user+"','"+password+"','"+desc+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            print(db_cursor.rowcount, "Record Inserted")
            if db_cursor.rowcount == 1:
                status = 'Deparment Registration Completed'
        context= {'data':status}
        return render(request, 'AddDepartment.html', context)

def AddDepartment(request):
    if request.method == 'GET':
        return render(request, 'AddDepartment.html', {})

def DeptLoginAction(request):
    if request.method == 'POST':
        global uname, logged_department
        option = 0
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username, password, department_name FROM department")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == username and row[1] == password:
                    uname = username
                    logged_department = row[2]
                    option = 1
                    break
        if option == 1:
            context= {'data':'welcome '+username}
            return render(request, 'DepartmentScreen.html', context)
        else:
            context= {'data':'Invalid login details'}
            return render(request, 'DeptLogin.html', context)

def DeptLogin(request):
    if request.method == 'GET':
        return render(request, 'DeptLogin.html', {})

def GovernmentLoginAction(request):
    if request.method == 'POST':
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        if username == 'admin' and password == 'admin':
            context= {'data':'welcome '+username}
            return render(request, 'GovernmentScreen.html', context)
        else:
            context= {'data':'Invalid login details'}
            return render(request, 'GovernmentLogin.html', context)

def GovernmentLogin(request):
    if request.method == 'GET':
        return render(request, 'GovernmentLogin.html', {})

def UserLogin(request):
    if request.method == 'GET':
        return render(request, 'UserLogin.html', {})

def index(request):
    if request.method == 'GET':
        return render(request, 'index.html', {})

def Register(request):
    if request.method == 'GET':
       return render(request, 'Register.html', {})

def RegisterAction(request):
    if request.method == 'POST':
        username = request.POST.get('t1', False)
        password = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        email = request.POST.get('t4', False)
        address = request.POST.get('t5', False)        
        status = 'none'
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select username from signup where username = '"+username+"'")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == email:
                    status = 'Given Username already exists'
                    break
        if status == 'none':
            db_connection = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
            db_cursor = db_connection.cursor()
            student_sql_query = "INSERT INTO signup(username,password,contact_no,email_id,address) VALUES('"+username+"','"+password+"','"+contact+"','"+email+"','"+address+"')"
            db_cursor.execute(student_sql_query)
            db_connection.commit()
            print(db_cursor.rowcount, "Record Inserted")
            if db_cursor.rowcount == 1:
                status = 'Signup Process Completed'
        context= {'data':status}
        return render(request, 'Register.html', context)

def UserLoginAction(request):
    if request.method == 'POST':
        global uname
        option = 0
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        con = pymysql.connect(host='127.0.0.1',port = 3306,user = 'root', password = 'root', database = 'grievance',charset='utf8')
        with con:
            cur = con.cursor()
            cur.execute("select * FROM signup")
            rows = cur.fetchall()
            for row in rows:
                if row[0] == username and row[1] == password:
                    uname = username
                    option = 1
                    break
        if option == 1:
            context= {'data':'welcome '+username}
            return render(request, 'UserScreen.html', context)
        else:
            context= {'data':'Invalid login details'}
            return render(request, 'UserLogin.html', context)

