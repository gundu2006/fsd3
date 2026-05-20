from django.test import TestCase
from django.urls import reverse
from reg_page.models import student, course

class CourseRegistrationTests(TestCase):
    def setUp(self):
        self.course1 = course.objects.create(coursecode="21CS61", coursename="Software Engineering", credits=4)
        self.student1 = student.objects.create(usn="1MS21CS001", name="Sandhya R", sem=6)

    def test_homepage(self):
        response = self.client.get(reverse('home1'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'homepage.html')

    def test_studentlist(self):
        response = self.client.get(reverse('studentlist'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'studentlist.html')
        self.assertContains(response, "1MS21CS001")

    def test_courselist(self):
        response = self.client.get(reverse('courselist'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'courselist.html')
        self.assertContains(response, "21CS61")

    def test_register_get(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'register.html')

    def test_register_post(self):
        # Verify student is not enrolled yet
        self.assertNotIn(self.course1, self.student1.enrollment.all())
        
        # Perform registration POST request
        response = self.client.post(reverse('register'), {
            'student': self.student1.id,
            'course': self.course1.id
        })
        # Should redirect to enrolledlist
        self.assertRedirects(response, '/enrolledlist/')
        # Verify enrollment is saved to database
        self.student1.refresh_from_db()
        self.assertIn(self.course1, self.student1.enrollment.all())

    def test_enrolled_list_get(self):
        response = self.client.get(reverse('enrolledStudents'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'enrolledlist.html')

    def test_enrolled_list_post(self):
        self.student1.enrollment.add(self.course1)
        response = self.client.post(reverse('enrolledStudents'), {
            'course': self.course1.id
        })
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'enrolledlist.html')
        self.assertContains(response, "Sandhya R")

    def test_generic_student_list(self):
        response = self.client.get(reverse('student-list'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'GenericListViewStudent.html')
        self.assertContains(response, "1MS21CS001")

    def test_generic_student_detail(self):
        response = self.client.get(reverse('student-detail', args=[self.student1.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'GenericDetailedViewStudent.html')
        self.assertContains(response, "Sandhya R")
