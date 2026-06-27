from django.shortcuts import render


def index(request):
    return render(request, 'main_app/index.html')


def index2(request):
    return render(request, 'main_app/index2.html')


def about(request):
    return render(request, 'main_app/about.html')


def course(request):
    return render(request, 'main_app/course.html')


def course_details(request):
    return render(request, 'main_app/course_details.html')


def instructor(request):
    return render(request, 'main_app/instructor.html')


def ins_details(request):
    return render(request, 'main_app/ins_details.html')


def pricing(request):
    return render(request, 'main_app/pricing.html')


def faq(request):
    return render(request, 'main_app/faq.html')


def blog(request):
    return render(request, 'main_app/blog.html')


def blog_single(request):
    return render(request, 'main_app/blog_single.html')


def contact(request):
    return render(request, 'main_app/contact.html')


def error_404(request):
    return render(request, 'main_app/404.html')


def thank_you(request):
    return render(request, 'main_app/thank-you.html')
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return redirect('thank_you')

    return render(request, 'main_app/contact.html')