from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.db.models.functions import Length

from app.models import *
from django.db.models import Q


def insert_dept(request):
    dno=int(input('Enter dept no'))
    dn=input('enter dname')
    loc=input('enter loc')
    TDO=Dept.objects.get_or_create(dept_no=dno, dname=dn, loc=loc)
    if TDO[1]:
        return HttpResponse('dept is created')
    else:
        return HttpResponse('Dept number is  already exist')

def insert_emp(request):
    dno=int(input('enter dno'))
    LDO=Dept.objects.filter(dept_no=dno)

    if LDO:
        eno=int(input('enter emp no'))
        en=input('enter ename')
        job=input('enter jobrole')
        hiredate=input('enter date')
        sal=int(input('enter salary'))
        comm=input('enter commission')
        if comm:
            comm=float(comm)
        else:
            comm=None
        mgr=input()
        if mgr:
            MO=Emp.objects.filter(emp_no=int(mgr))
        else:
            None
        TEO=Emp.objects.get_or_create(dept_no=LDO[0], emp_no=eno,ename=en,job=job, mgr=MO, hiredate=hiredate, sal=sal, comm=comm)
        if TEO[1]:
            return HttpResponse('Emp data created')
        else:
            return HttpResponse('emp data already exist')
       
    else:
        return HttpResponse('the given dept no does not exist')

def display_dept(request):
    QLDO=Dept.objects.all()
    QLDO=Dept.objects.all()[:2:]
    QLDO=Dept.objects.all().order_by('loc')
    QLDO=Dept.objects.all().order_by('-dname')
    QLDO=Dept.objects.all().order_by(Length('dname').desc())
    QLDO=Dept.objects.all()
    QLDO=Dept.objects.all().filter(dept_no__gte=105)


    d={'QLDO':QLDO}
    return render(request, 'display_dept.html', d)




def display_emp(request):
    QLEO=Emp.objects.all()

    QLEO=Emp.objects.all()
    QLEO=Emp.objects.all()[:2:]
    QLEO=Emp.objects.all().order_by('ename')
    QLEO=Emp.objects.all().order_by('-ename')
    QLEO=Emp.objects.all().order_by(Length('ename').desc())
    QLEO=Emp.objects.all()
    QLEO=Emp.objects.all().filter(ename__startswith='S')
    QLEO=Emp.objects.all().filter(emp_no__in=(101,105))
    QLEO=Emp.objects.all().filter(emp_no__gt=103)
    QLEO=Emp.objects.all().filter(emp_no__gte=103)
    QLEO=Emp.objects.all().filter(ename__endswith='n')
    QLEO=Emp.objects.all().filter(ename__contains='a')
    QLEO=Emp.objects.all().filter(ename__regex='^t\W*')
    QLEO=Emp.objects.all().filter(ename__isnull=False)
    QLEO=Emp.objects.all().filter(hiredate__month=10)
    QLEO=Emp.objects.all().filter(hiredate__year__gt=2010)
    QLEO=Emp.objects.all().filter(hiredate__day=12)
    QLEO=Emp.objects.all().filter(ename__startswith='S', sal__gte=15000)
    QLEO=Emp.objects.all().filter(Q(sal__gte=15420) | Q(comm=100))
    




    d={'QLEO':QLEO}
    return render(request, 'display_emp.html', d)



def EmptoDept(request):
    QLEDO=Emp.objects.all().select_related('dept_no')
    QLEDO=Emp.objects.select_related('dept_no').filter(sal=)
    d={'QLEDO':QLEDO}
    return render(request,'EmptoDept.html',d)