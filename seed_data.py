import os
import django

# Set up django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'registration_project.settings')
django.setup()

from reg_page.models import student, course

def seed():
    # Clear existing data
    student.objects.all().delete()
    course.objects.all().delete()

    print("Seeding courses...")
    c1 = course.objects.create(coursecode="21CS61", coursename="Software Engineering", credits=4)
    c2 = course.objects.create(coursecode="21CS62", coursename="Full Stack Development", credits=4)
    c3 = course.objects.create(coursecode="21CS63", coursename="Computer Networks", credits=3)
    c4 = course.objects.create(coursecode="21CS64", coursename="Artificial Intelligence", credits=3)
    c5 = course.objects.create(coursecode="21CS65", coursename="Cloud Computing", credits=3)

    print("Seeding students...")
    s1 = student.objects.create(usn="1MS21CS001", name="Sandhya R", sem=6)
    s2 = student.objects.create(usn="1MS21CS002", name="Vijay Kumar", sem=6)
    s3 = student.objects.create(usn="1MS21CS003", name="Ananya Patel", sem=6)
    s4 = student.objects.create(usn="1MS21CS004", name="Rohan Sharma", sem=6)

    # Add some initial enrollments
    s1.enrollment.add(c1, c2)
    s2.enrollment.add(c2, c3)
    s3.enrollment.add(c1, c4)

    print("Database seeding completed successfully!")

if __name__ == "__main__":
    seed()
