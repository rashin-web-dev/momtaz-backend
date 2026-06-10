from apps.accounts.models import CustomUser
from apps.main.models import Branch
from apps.course.models import Language, Course, Book
from apps.teacher.models import Teacher
from apps.education.models import Term
from apps.student.models import Student

branch, _ = Branch.objects.get_or_create(
    branch_name='Berlin Center',
    defaults={
        'branch_address': 'Alexanderplatz 1',
        'branch_manager': 'John Smith',
        'manager_mobile': '09120000000',
        'is_active': True,
    }
)

languages_data = ['English', 'German', 'French', 'Spanish']
languages = []

for lang_name in languages_data:
    lang, _ = Language.objects.get_or_create(
        language_name=lang_name,
        defaults={
            'slug': lang_name.lower()
        }
    )
    languages.append(lang)

books_data = [
    ('English File Beginner', languages[0]),
    ('English File Intermediate', languages[0]),
    ('Menschen A1', languages[1]),
    ('Menschen A2', languages[1]),
    ('Alter Ego 1', languages[2]),
    ('Alter Ego 2', languages[2]),
    ('Aula Internacional', languages[3]),
]

books = []

for idx, (title, lang) in enumerate(books_data):
    book, _ = Book.objects.get_or_create(
        book_name=title,
        defaults={
            'language': lang,
            'term_number': f'Term {idx+1}',
            'slug': title.lower().replace(' ', '-'),
        }
    )
    books.append(book)

courses_data = [
    ('English A1', languages[0]),
    ('English A2', languages[0]),
    ('German A1', languages[1]),
    ('German A2', languages[1]),
    ('French Beginner', languages[2]),
    ('French Intermediate', languages[2]),
    ('Spanish A1', languages[3]),
    ('Spanish Conversation', languages[3]),
]

courses = []

for idx, (title, lang) in enumerate(courses_data):
    course, _ = Course.objects.get_or_create(
        course_name=title,
        defaults={
            'language': lang,
            'slug': title.lower().replace(' ', '-'),
            'is_active': True,
            'students': 0,
            'level': f'Level {idx+1}',
        }
    )

    course.book.add(books[idx % len(books)])
    courses.append(course)

teacher_names = [
    ('Emma', 'Brown'),
    ('Oliver', 'Smith'),
    ('Sophia', 'Johnson'),
    ('Liam', 'Williams'),
    ('Mia', 'Jones'),
    ('Noah', 'Davis'),
    ('Charlotte', 'Miller'),
    ('James', 'Wilson'),
    ('Amelia', 'Moore'),
    ('Benjamin', 'Taylor'),
]

teachers = []

for idx, (name, family) in enumerate(teacher_names):

    user, _ = CustomUser.objects.get_or_create(
        mobile_number=f'09130000{idx:03d}',
        defaults={
            'name': name,
            'family': family,
            'rank': 'Teacher',
            'branch': branch,
            'is_active': True,
        }
    )

    teacher, _ = Teacher.objects.get_or_create(
        user=user,
        defaults={
            'slug': f'{name.lower()}-{family.lower()}',
            'is_active': True,
            'education': 'Master Degree',
            'work_experience': '5 Years',
            'Skills': 'Communication',
        }
    )

    teacher.language.add(languages[idx % len(languages)])
    teachers.append(teacher)

terms = []

for idx in range(8):

    term, _ = Term.objects.get_or_create(
        course=courses[idx],
        teacher=teachers[idx],
        branch=branch,
        defaults={
            'book_ed': 1,
            'meeting_ed': 12,
            'term_condition': 'registering',
        }
    )

    terms.append(term)

for idx in range(25):

    user, _ = CustomUser.objects.get_or_create(
        mobile_number=f'09220000{idx:03d}',
        defaults={
            'name': f'Student{idx+1}',
            'family': 'Demo',
            'rank': 'Student',
            'branch': branch,
            'is_active': True,
        }
    )

    Student.objects.get_or_create(
        user=user,
        term=terms[idx % len(terms)],
        defaults={
            'placement': False,
            'price_paid': 0,
            'remaining_cost': 0,
            'score_active': True,
        }
    )

print('DONE')
