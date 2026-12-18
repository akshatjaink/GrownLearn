import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from core.models import Session, Semester, NewsAndEvents, ActivityLog
from course.models import Program, Course, CourseAllocation
from accounts.models import Student

User = get_user_model()

print("==> Starting Grow'n'Learn College Seeder...")

# 1. Academic Session & Semester
session, _ = Session.objects.get_or_create(session="2026/2027")
session.is_current_session = True
session.save()

sem_first, _ = Semester.objects.get_or_create(semester="First")
sem_first.is_current_semester = True
sem_first.session = session
sem_first.save()

sem_second, _ = Semester.objects.get_or_create(semester="Second")
sem_second.is_current_semester = False
sem_second.session = session
sem_second.save()
print(" [+] Active Academic Session and Semesters verified.")

# 2. Groups: Director, HODs, Professors
group_names = ["Director", "HODs", "Professors"]
for gname in group_names:
    grp, created = Group.objects.get_or_create(name=gname)
    if gname in ["Director", "HODs"]:
        # Grant broad permissions
        perms = Permission.objects.filter(
            content_type__app_label__in=["course", "quiz", "result", "core", "accounts"]
        )
        grp.permissions.set(perms)
    elif gname == "Professors":
        perms = Permission.objects.filter(
            content_type__app_label__in=["course", "quiz", "result"]
        )
        grp.permissions.set(perms)
    grp.save()
print(" [+] Groups verified: Director, HODs, Professors.")

# 3. Programs
prog_mca, _ = Program.objects.get_or_create(
    title="Master of Computer Applications (MCA)",
    defaults={
        "summary": "2-Year Autonomous Postgraduate Program focusing on Advanced Computing, Cloud Engineering, Artificial Intelligence and Enterprise Architectures."
    }
)
prog_mba, _ = Program.objects.get_or_create(
    title="Master of Business Administration (MBA)",
    defaults={
        "summary": "2-Year Postgraduate Management Program preparing industry-ready managers across Marketing, Finance, HR and Operations."
    }
)
prog_comp, _ = Program.objects.get_or_create(
    title="B.Tech Computer Engineering",
    defaults={
        "summary": "4-Year Undergraduate Engineering degree focusing on System Programming, High Performance Computing, and Software Engineering."
    }
)
prog_it, _ = Program.objects.get_or_create(
    title="B.Tech Information Technology",
    defaults={
        "summary": "4-Year Undergraduate Engineering degree covering Networking, Information Security, and Modern Web Applications."
    }
)
print(" [+] Programs verified (MCA, MBA, Computer Engineering, IT).")

# 4. Courses for MCA
mca_courses = [
    ("MCA-101", "Data Structures & Algorithms with Python", 4, 1, "First"),
    ("MCA-102", "Advanced Database Management Systems", 4, 1, "First"),
    ("MCA-103", "Full Stack Web Application Development", 4, 1, "First"),
    ("MCA-104", "Cloud Computing & DevOps", 3, 1, "First"),
    ("MCA-201", "Machine Learning & Deep Learning", 4, 2, "First"),
]

created_courses = []
for code, title, credit, year, sem in mca_courses:
    c, created = Course.objects.get_or_create(
        code=code,
        defaults={
            "title": title,
            "credit": credit,
            "program": prog_mca,
            "level": "Graduate",
            "year": year,
            "semester": sem,
            "summary": f"{title} curriculum prescribed under Grow'n'Learn autonomous syllabus.",
        }
    )
    created_courses.append(c)
print(f" [+] Verified {len(created_courses)} MCA Department Courses.")

# 5. Professors (Faculty)
prof_group = Group.objects.get(name="Professors")
hod_group = Group.objects.get(name="HODs")

professors_data = [
    ("rajesh.kulkarni", "Rajesh", "Kulkarni", "rajesh.kulkarni@grownlearn.org", "HOD Computer Applications", True),
    ("anita.deshmukh", "Anita", "Deshmukh", "anita.deshmukh@grownlearn.org", "Associate Professor, Cloud & Web", False),
    ("sandeep.patil", "Sandeep", "Patil", "sandeep.patil@grownlearn.org", "Assistant Professor, Algorithms & AI", False),
    ("meera.sharma", "Meera", "Sharma", "meera.sharma@grownlearn.org", "Assistant Professor, DBMS", False),
]

saved_profs = []
for uname, fname, lname, email, dept, is_hod in professors_data:
    user, created = User.objects.get_or_create(
        username=uname,
        defaults={
            "first_name": fname,
            "last_name": lname,
            "email": email,
            "is_lecturer": True,
            "is_staff": True,
            "phone": "+91 98220 12345",
            "address": dept,
        }
    )
    if created:
        user.set_password("gnl@123")
        user.save()
    user.groups.add(prof_group)
    if is_hod:
        user.groups.add(hod_group)
    saved_profs.append(user)
print(" [+] Verified Professors & HOD faculty members.")

# 6. Course Allocation
# Prof Sandeep -> MCA-101, MCA-201
ca1, _ = CourseAllocation.objects.get_or_create(lecturer=saved_profs[2], session=session)
ca1.courses.set([created_courses[0], created_courses[4]])

# Prof Meera -> MCA-102
ca2, _ = CourseAllocation.objects.get_or_create(lecturer=saved_profs[3], session=session)
ca2.courses.set([created_courses[1]])

# Prof Anita -> MCA-103, MCA-104
ca3, _ = CourseAllocation.objects.get_or_create(lecturer=saved_profs[1], session=session)
ca3.courses.set([created_courses[2], created_courses[3]])
print(" [+] Allocated MCA courses to corresponding professors.")

# 7. Sample Students (distributed across 4 programs)
students_data = [
    ("MCA2026001", "Aditya", "Shinde", "aditya.shinde@grownlearn.org", prog_mca),
    ("MCA2026002", "Rohan", "Joshi", "rohan.joshi@grownlearn.org", prog_comp),
    ("MCA2026003", "Priya", "Patil", "priya.patil@grownlearn.org", prog_it),
    ("MCA2026004", "Sneha", "More", "sneha.more@grownlearn.org", prog_mba),
]

for roll, fname, lname, email, prog in students_data:
    u, created = User.objects.get_or_create(
        username=roll,
        defaults={
            "first_name": fname,
            "last_name": lname,
            "email": email,
            "is_student": True,
            "phone": "+91 91234 56789",
            "address": "Pune, Maharashtra",
        }
    )
    if created:
        u.set_password("gnl@123")
        u.save()
    Student.objects.get_or_create(student=u, defaults={"program": prog})
print(" [+] Verified sample enrolled students across programs.")

# 8. News & Events
news_items = [
    ("Autonomous Curriculum Framework Announced for 2026-2027 Batch", "News", "The Academic Council has approved the updated industry-aligned syllabus for all PG & UG departments focusing on hands-on practical laboratories and AI integration."),
    ("National Level Hackathon & Tech Symposium: Hack-A-LMS 2026", "Event", "Annual campus innovation marathon hosted by MCA & Computer Engineering departments. Registrations are open for all students until next Friday."),
    ("Guest Lecture: Enterprise Cloud Architectures by Industry Specialists", "Event", "Join the specialized 3-hour technical session on Kubernetes, Microservices and Scalable Cloud Systems on Saturday at the Central Auditorium."),
    ("Submission Deadline for MCA Mid-Term Project Synopsis and Internal Assessments", "News", "All MCA First Year and Second Year students must upload their project proposals and research synopsis through the Grow'n'Learn portal before 5:00 PM."),
]

for title, posted_as, summary in news_items:
    NewsAndEvents.objects.get_or_create(
        title=title,
        defaults={"posted_as": posted_as, "summary": summary}
    )
print(" [+] Verified News & Events announcements.")

# 9. Activity Logs
sample_logs = [
    "Annual Technical Symposium & Hackathon schedule.",
    "Internal Assessment and Mid-Term Quiz records published for First Semester students.",
]

for log in sample_logs:
    if not ActivityLog.objects.filter(message=log).exists():
        ActivityLog.objects.create(message=log)
print(" [+] Campus Activity Logs updated.")

print("==> Grow'n'Learn Seeding Completed Successfully!")
