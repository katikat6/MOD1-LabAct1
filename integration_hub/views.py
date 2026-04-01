import requests
from django.http import JsonResponse
from rest_framework.decorators import api_view

@api_view(['GET'])
def get_student_report(request, student_id):

    student_url = f'http://127.0.0.1:8000/api/student/students/{student_id}/'
    library_url = f'http://127.0.0.1:8000/api/library/library/?student_id={student_id}'
    payment_url = f'http://127.0.0.1:8000/api/payment/payments/?student_id={student_id}'

    student_res = requests.get(student_url).json()
    library_res = requests.get(library_url).json()
    payment_res = requests.get(payment_url).json()

    report = {
        'student_info': student_res,
        'library_record': library_res,
        'payment_history': payment_res,
        'status': 'Consolidated Data Retrieved Successfully'
    }
    
    return JsonResponse(report)