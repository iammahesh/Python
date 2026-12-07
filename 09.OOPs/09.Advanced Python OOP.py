"""Advanced Python OOP: concepts, design, and a mini project.

This file is designed to be read from top to bottom.  The examples begin
with the building blocks of OOP and finish with a small Student Management
System that combines the ideas into one application.

Python 3.10+
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import ClassVar, Iterable, Iterator


# ---------------------------------------------------------------------------
# 1-3. Classes, objects, __init__(), and self
# ---------------------------------------------------------------------------


class Person:
    """A class is a blueprint; each Person object stores its own data."""

    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age

    def introduce(self) -> str:
        return f"{self.name} is {self.age} years old."


person = Person("Alice", 21)
print(person.introduce())
# Alice is 21 years old.


# ---------------------------------------------------------------------------
# 4. Attributes: instance, class, and dynamic attributes
# ---------------------------------------------------------------------------


class Employee:
    company: ClassVar[str] = "Python Academy"  # class attribute

    def __init__(self, name: str, role: str) -> None:
        self.name = name  # instance attribute
        self.role = role


employee = Employee("Bob", "Developer")
employee.location = "London"  # dynamic attribute added to this object only
print(employee.company, employee.name, employee.location)
# Python Academy Bob London


# ---------------------------------------------------------------------------
# 5. Instance, class, and static methods
# ---------------------------------------------------------------------------


class Counter:
    total_created: ClassVar[int] = 0

    def __init__(self) -> None:
        self.value = 0
        Counter.total_created += 1

    def increment(self, amount: int = 1) -> None:  # instance method
        self.value += amount

    @classmethod
    def created_count(cls) -> int:  # class method
        return cls.total_created

    @staticmethod
    def is_valid_amount(amount: int) -> bool:  # static method
        return amount > 0


counter = Counter()
counter.increment(3)
print(counter.value)
# 3
print(Counter.created_count())
# 1
print(Counter.is_valid_amount(3))
# True


# ---------------------------------------------------------------------------
# 6-7. Encapsulation and properties
# ---------------------------------------------------------------------------


class Wallet:
    """The balance is protected from invalid direct changes."""

    def __init__(self, owner: str, balance: float = 0) -> None:
        self.owner = owner
        self._balance = 0.0
        self.deposit(balance)

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount


wallet = Wallet("Alice", 100)
wallet.deposit(25)
print(wallet.balance)
# 125.0


# ---------------------------------------------------------------------------
# 8. Abstraction with an abstract base class
# ---------------------------------------------------------------------------


class Exportable(ABC):
    @abstractmethod
    def export(self) -> str:
        """Return the object in an exportable format."""


class TextReport(Exportable):
    def __init__(self, title: str, body: str) -> None:
        self.title = title
        self.body = body

    def export(self) -> str:
        return f"{self.title}\n{self.body}"


report = TextReport("Progress", "Student is improving.")
print(report.export())
# Progress
# Student is improving.


# ---------------------------------------------------------------------------
# 9, 11, and 16. Inheritance, overriding, and super()
# ---------------------------------------------------------------------------


class Animal:
    def speak(self) -> str:
        return "The animal makes a sound."


class Dog(Animal):
    def speak(self) -> str:  # method overriding
        return "Woof!"


class ServiceDog(Dog):
    def speak(self) -> str:
        return f"{super().speak()} Ready to help."


print(ServiceDog().speak())
# Woof! Ready to help.


# ---------------------------------------------------------------------------
# 10. Polymorphism and duck typing
# ---------------------------------------------------------------------------


class EmailSender:
    def send(self, message: str) -> str:
        return f"Email: {message}"


class SmsSender:
    def send(self, message: str) -> str:
        return f"SMS: {message}"


def notify(sender: EmailSender | SmsSender, message: str) -> str:
    # Both objects support send(); their inheritance relationship is irrelevant.
    return sender.send(message)


print(notify(EmailSender(), "Welcome"))
# Email: Welcome
print(notify(SmsSender(), "Welcome"))
# SMS: Welcome


# ---------------------------------------------------------------------------
# 12. Method overloading: Python's approach
# ---------------------------------------------------------------------------


class Calculator:
    """Python uses defaults or *args instead of signature overloading."""

    def add(self, *numbers: float) -> float:
        return sum(numbers)


calculator = Calculator()
print(calculator.add(2, 3))
# 5
print(calculator.add(2, 3, 4, 5))
# 14


# ---------------------------------------------------------------------------
# 13-15. Composition, aggregation, and association
# ---------------------------------------------------------------------------


@dataclass
class Address:
    city: str
    country: str


class Profile:
    """Composition: Profile owns its Address as part of its state."""

    def __init__(self, name: str, city: str, country: str) -> None:
        self.name = name
        self.address = Address(city, country)


@dataclass
class Classroom:
    """Aggregation: the students can exist independently of the classroom."""

    name: str
    students: list[Person] = field(default_factory=list)

    def add_student(self, student: Person) -> None:
        self.students.append(student)


@dataclass
class Course:
    name: str


@dataclass
class Enrollment:
    """Association: connects two independently managed objects."""

    student: Person
    course: Course


profile = Profile("Alice", "London", "UK")
classroom = Classroom("Python 101")
classroom.add_student(person)
enrollment = Enrollment(person, Course("Object-Oriented Programming"))
print(profile.address.city, classroom.name, enrollment.course.name)
# London Python 101 Object-Oriented Programming


# ---------------------------------------------------------------------------
# 17-18. Multiple inheritance and MRO
# ---------------------------------------------------------------------------


class LoggerMixin:
    def log(self, message: str) -> str:
        return f"LOG: {message}"


class JsonMixin:
    def to_dict(self) -> dict[str, str]:
        return {"type": type(self).__name__}


class AuditedRecord(LoggerMixin, JsonMixin):
    pass


record = AuditedRecord()
print(record.log("created"), record.to_dict())
# LOG: created {'type': 'AuditedRecord'}
print([class_.__name__ for class_ in AuditedRecord.mro()])
# ['AuditedRecord', 'LoggerMixin', 'JsonMixin', 'object']


# ---------------------------------------------------------------------------
# 19. Magic methods
# ---------------------------------------------------------------------------


@dataclass
class Score:
    value: float

    def __add__(self, other: Score) -> Score:
        return Score(self.value + other.value)

    def __lt__(self, other: Score) -> bool:
        return self.value < other.value


score = Score(80) + Score(15)
print(score.value)
# 95
print(sorted([Score(70), Score(90), Score(80)]))
# [Score(value=70), Score(value=80), Score(value=90)]


class StudentCollection:
    def __init__(self, students: Iterable[Person] = ()) -> None:
        self._students = list(students)

    def __len__(self) -> int:
        return len(self._students)

    def __iter__(self) -> Iterator[Person]:
        return iter(self._students)

    def __contains__(self, student: Person) -> bool:
        return student in self._students


students = StudentCollection([person])
print(len(students), person in students)
# 1 True


# ---------------------------------------------------------------------------
# 20. dataclass
# ---------------------------------------------------------------------------


@dataclass
class Grade:
    subject: str
    score: float
    passing_score: ClassVar[float] = 50

    @property
    def passed(self) -> bool:
        return self.score >= self.passing_score


grade = Grade("Python", 92)
print(grade, grade.passed)
# Grade(subject='Python', score=92) True


# ---------------------------------------------------------------------------
# 21. Type hints
# ---------------------------------------------------------------------------


def average(values: Iterable[float]) -> float:
    values = list(values)
    return sum(values) / len(values) if values else 0.0


print(average([80, 90, 100]))
# 90.0


# ---------------------------------------------------------------------------
# 22. SOLID principles in this project
# ---------------------------------------------------------------------------
# S - Single Responsibility: Student stores student data; the system manages
#     operations; a report class formats reports.
# O - Open/Closed: add a new ReportFormatter without changing Student.
# L - Liskov Substitution: every concrete ReportFormatter can replace the
#     abstract formatter.
# I - Interface Segregation: small focused interfaces are easier to implement.
# D - Dependency Inversion: high-level services depend on abstractions such as
#     Exportable rather than on one concrete export format.


# ---------------------------------------------------------------------------
# 23. Mini project: Student Management System
# ---------------------------------------------------------------------------


class Student(Exportable):
    """A student with validated data and private scores."""

    _next_id: ClassVar[int] = 1

    def __init__(self, name: str, email: str) -> None:
        self.student_id = Student._next_id
        Student._next_id += 1
        self.name = name
        self.email = email
        self.__scores: dict[str, float] = {}

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value or value.startswith("@") or value.endswith("@"):
            raise ValueError("Email must contain a valid @ symbol")
        self.__email = value

    @property
    def scores(self) -> dict[str, float]:
        return self.__scores.copy()

    @property
    def average(self) -> float:
        return average(self.__scores.values())

    def add_score(self, subject: str, score: float) -> None:
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100")
        self.__scores[subject] = score

    def remove_score(self, subject: str) -> None:
        self.__scores.pop(subject, None)

    def export(self) -> str:
        return f"{self.student_id}: {self.name} ({self.average:.1f})"

    def __str__(self) -> str:
        return self.export()

    def __repr__(self) -> str:
        return f"Student(id={self.student_id!r}, name={self.name!r})"


class StudentRepository:
    """Stores students; this separate class keeps storage responsibility small."""

    def __init__(self) -> None:
        self._students: dict[int, Student] = {}

    def add(self, student: Student) -> Student:
        self._students[student.student_id] = student
        return student

    def get(self, student_id: int) -> Student:
        try:
            return self._students[student_id]
        except KeyError as error:
            raise LookupError(f"Student {student_id} was not found") from error

    def all(self) -> list[Student]:
        return list(self._students.values())


class StudentManagementSystem:
    """Application service composed with a StudentRepository."""

    def __init__(self, repository: StudentRepository | None = None) -> None:
        self.repository = repository or StudentRepository()
        self.courses: set[str] = set()
        self.enrollments: dict[int, set[str]] = {}

    def register(self, name: str, email: str) -> Student:
        return self.repository.add(Student(name, email))

    def add_course(self, course_name: str) -> None:
        self.courses.add(course_name)

    def enroll(self, student_id: int, course_name: str) -> None:
        if course_name not in self.courses:
            raise LookupError(f"Course {course_name!r} does not exist")
        self.repository.get(student_id)
        self.enrollments.setdefault(student_id, set()).add(course_name)

    def record_score(self, student_id: int, subject: str, score: float) -> None:
        self.repository.get(student_id).add_score(subject, score)

    def top_student(self) -> Student | None:
        students = self.repository.all()
        return max(students, key=lambda student: student.average, default=None)

    def report(self) -> str:
        lines = ["Student Report", "=" * 14]
        lines.extend(student.export() for student in self.repository.all())
        return "\n".join(lines)


def build_demo_system() -> StudentManagementSystem:
    system = StudentManagementSystem()
    system.add_course("Python")
    system.add_course("Databases")

    alice = system.register("Alice", "alice@example.com")
    bob = system.register("Bob", "bob@example.com")
    system.enroll(alice.student_id, "Python")
    system.enroll(bob.student_id, "Python")
    system.record_score(alice.student_id, "Python", 95)
    system.record_score(bob.student_id, "Python", 82)
    return system


demo_system = build_demo_system()
print(demo_system.report())
print(f"Top student: {demo_system.top_student().name}")
# Top student: Alice


# ---------------------------------------------------------------------------
# 24. Testing and extension
# ---------------------------------------------------------------------------


def run_self_tests() -> None:
    system = StudentManagementSystem()
    student = system.register("Test User", "test@example.com")
    assert student.name == "Test User"

    student.add_score("Python", 80)
    student.add_score("Testing", 100)
    assert student.average == 90
    assert student.scores == {"Python": 80, "Testing": 100}

    system.add_course("Python")
    system.enroll(student.student_id, "Python")
    assert system.enrollments[student.student_id] == {"Python"}

    try:
        student.add_score("Invalid", 101)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid scores must be rejected")


run_self_tests()
print("All self-tests passed.")
# All self-tests passed.

# Possible extensions:
# - Replace the in-memory repository with SQLite or a JSON file.
# - Add a CLI or web interface.
# - Add authentication and role-based permissions.
# - Add unittest or pytest test modules.
# - Add report formatters for CSV, JSON, and HTML.
