from django.db import migrations


SOURCE_URL = "https://www.jntuacea.ac.in/academics/syllabus"

ELECTRICAL_FIRST_YEAR_I = [
    ("23A15501", "Communicative English"),
    ("23A15301", "Chemistry"),
    ("23A15101", "Linear Algebra & Calculus"),
    ("23A11301", "Basic Civil & Mechanical Engineering"),
    ("23A10501", "Introduction to Programming"),
    ("23A15502", "Communicative English Lab"),
    ("23A15302", "Chemistry Lab"),
    ("23A10302", "Engineering Workshop"),
    ("23A10502", "Computer Programming Lab"),
    ("23A15901", "Health and Wellness, Yoga and Sports"),
]

CIVIL_MECHANICAL_CHEMICAL_FIRST_YEAR_I = [
    ("23A15201", "Engineering Physics"),
    ("23A15101", "Linear Algebra & Calculus"),
    ("23A12401", "Basic Electrical and Electronics Engineering"),
    ("23A10301", "Engineering Graphics"),
    ("23A10501", "Introduction to Programming"),
    ("23A10503", "IT Workshop"),
    ("23A15202", "Engineering Physics Lab"),
    ("23A12402", "Electrical and Electronics Engineering Workshop"),
    ("23A10502", "Computer Programming Lab"),
    ("23A15902", "NSS/NCC/Scouts and Guides/Community Service"),
]

ECE_FIRST_YEAR_II = [
    ("23A25201", "Engineering Physics"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A22401", "Basic Electrical and Electronics Engineering"),
    ("23A20302", "Engineering Graphics"),
    ("23A20401", "Network Analysis"),
    ("23A25202", "Engineering Physics Lab"),
    ("23A20501", "IT Workshop"),
    ("23A22402", "Electrical and Electronics Engineering Workshop"),
    ("23A20402", "Network Analysis Lab"),
    ("23A25902", "NSS/NCC/Scouts and Guides/Community Service"),
]

EEE_FIRST_YEAR_II = [
    ("23A25201", "Engineering Physics"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A22401", "Basic Electrical and Electronics Engineering"),
    ("23A20302", "Engineering Graphics"),
    ("23A20201", "Electrical Circuit Analysis-I"),
    ("23A25202", "Engineering Physics Lab"),
    ("23A20501", "IT Workshop"),
    ("23A22402", "Electrical and Electronics Engineering Workshop"),
    ("23A20202", "Electrical Circuit Analysis-I Lab"),
    ("23A25902", "NSS/NCC/Scouts and Guides/Community Service"),
]

CSE_FIRST_YEAR_II = [
    ("23A25201", "Engineering Physics"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A22401", "Basic Electrical and Electronics Engineering"),
    ("23A20302", "Engineering Graphics"),
    ("23A20501", "Data Structures"),
    ("23A25202", "Engineering Physics Lab"),
    ("23A20501", "IT Workshop"),
    ("23A22402", "Electrical and Electronics Engineering Workshop"),
    ("23A20503", "Data Structures Lab"),
    ("23A25902", "NSS/NCC/Scouts and Guides/Community Service"),
]

CIVIL_FIRST_YEAR_II = [
    ("23A25501", "Communicative English"),
    ("23A25301", "Engineering Chemistry"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A21301", "Basic Civil and Mechanical Engineering"),
    ("23A21302", "Engineering Mechanics"),
    ("23A25502", "Communicative English Lab"),
    ("23A25302", "Engineering Chemistry Lab"),
    ("23A20301", "Engineering Workshop"),
    ("23A20101", "Building Practices Lab"),
    ("23A25901", "Health and Wellness, Yoga and Sports"),
]

MECHANICAL_FIRST_YEAR_II = [
    ("23A25501", "Communicative English"),
    ("23A25301", "Engineering Chemistry"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A21301", "Basic Civil and Mechanical Engineering"),
    ("23A21302", "Engineering Mechanics"),
    ("23A25502", "Communicative English Lab"),
    ("23A25302", "Engineering Chemistry Lab"),
    ("23A20301", "Engineering Workshop"),
    ("23A21303", "Engineering Mechanics Lab"),
    ("23A25901", "Health and Wellness, Yoga and Sports"),
]

CHEMICAL_FIRST_YEAR_II = [
    ("23A25501", "Communicative English"),
    ("23A25301", "Engineering Chemistry"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A21301", "Basic Civil and Mechanical Engineering"),
    ("23A20801", "Introduction to Chemical Engineering"),
    ("23A25502", "Communicative English Lab"),
    ("23A25302", "Engineering Chemistry Lab"),
    ("23A20301", "Engineering Workshop"),
    ("23A20802", "Elements of Chemical Engineering Lab"),
    ("23A25901", "Health and Wellness, Yoga and Sports"),
]

AIML_FIRST_YEAR_I = [
    ("23A15201", "Engineering Physics"),
    ("23A15101", "Linear Algebra & Calculus"),
    ("23A12401", "Basic Electrical and Electronics Engineering"),
    ("23A10301", "Engineering Graphics"),
    ("23A10501", "Introduction to Programming"),
    ("23A10503", "IT Workshop"),
    ("23A15202", "Engineering Physics Lab"),
    ("23A12402", "Electrical and Electronics Engineering Workshop"),
    ("23A10502", "Computer Programming Lab"),
    ("23A15902", "NSS/NCC/Scouts and Guides/Community Service"),
]

AIML_FIRST_YEAR_II = [
    ("23A25501", "Communicative English"),
    ("23A25303", "Chemistry"),
    ("23A25101", "Differential Equations and Vector Calculus"),
    ("23A21301", "Basic Civil and Mechanical Engineering"),
    ("23A20501", "Data Structures"),
    ("23A25502", "Communicative English Lab"),
    ("23A25304", "Chemistry Lab"),
    ("23A20301", "Engineering Workshop"),
    ("23A20503", "Data Structures Lab"),
    ("23A25901", "Health and Wellness, Yoga and Sports"),
]

CURRICULA = [
    {
        "name": "Civil Engineering",
        "slug": "civil-engineering",
        "semesters": {
            1: CIVIL_MECHANICAL_CHEMICAL_FIRST_YEAR_I,
            2: CIVIL_FIRST_YEAR_II,
            3: [
                ("23A35101", "Numerical and Statistical Methods"),
                ("23A39901", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A30101", "Surveying"),
                ("23A30102", "Strength of Materials"),
                ("23A30103", "Fluid Mechanics"),
                ("23A30104", "Surveying Lab"),
                ("23A30105", "Strength of Materials Lab"),
                ("23A30106", "Building Planning and Drawing"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A45401a", "Managerial Economics and Financial Analysis"),
                ("23A45401b", "Organizational Behavior"),
                ("23A45401c", "Business Environment"),
                ("23A40101", "Engineering Geology"),
                ("23A40102", "Concrete Technology"),
                ("23A40103", "Structural Analysis"),
                ("23A40104", "Hydraulics and Hydraulic Machinery"),
                ("23A40105", "Concrete Technology Lab"),
                ("23A40106", "Engineering Geology Lab"),
                ("23A45501", "Soft Skills"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Electrical & Electronics Engineering",
        "slug": "electrical-electronics-engineering",
        "semesters": {
            1: ELECTRICAL_FIRST_YEAR_I,
            2: EEE_FIRST_YEAR_II,
            3: [
                ("23A35102", "Complex Variables and Numerical Methods"),
                ("23A35401a", "Managerial Economics and Financial Analysis"),
                ("23A35401b", "Organizational Behavior"),
                ("23A35401c", "Business Environment"),
                ("23A30201", "Electromagnetic Field Theory"),
                ("23A30202", "Electrical Circuit Analysis-II"),
                ("23A30203", "DC Machines and Transformers"),
                ("23A30204", "Electrical Circuit Analysis-II Lab"),
                ("23A30205", "DC Machines and Transformers Lab"),
                ("23A30501", "Data Structures"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A49902", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A40201", "Analog Circuits"),
                ("23A40202", "Power Systems-I"),
                ("23A40203", "Induction and Synchronous Machines"),
                ("23A40204", "Control Systems"),
                ("23A40205", "Induction and Synchronous Machines Lab"),
                ("23A40206", "Control Systems Lab"),
                ("23A40207", "Scientific Programming Languages"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Mechanical Engineering",
        "slug": "mechanical-engineering",
        "semesters": {
            1: CIVIL_MECHANICAL_CHEMICAL_FIRST_YEAR_I,
            2: MECHANICAL_FIRST_YEAR_II,
            3: [
                ("23A35103", "Numerical Methods and Transform Techniques"),
                ("23A39901", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A30301", "Thermodynamics"),
                ("23A30302", "Mechanics of Solids"),
                ("23A30303", "Material Science and Metallurgy"),
                ("23A30304", "Mechanics of Solids and Materials Science Lab"),
                ("23A30305", "Computer-Aided Machine Drawing"),
                ("23A30401", "Embedded Systems and IoT"),
                ("23A30502", "Python Programming"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A40301", "Industrial Management"),
                ("23A45101", "Complex Variables, Probability and Statistics"),
                ("23A40302", "Manufacturing Processes"),
                ("23A40107", "Fluid Mechanics and Hydraulic Machines"),
                ("23A40304", "Theory of Machines"),
                ("23A40108", "Fluid Mechanics and Hydraulic Machines Lab"),
                ("23A40306", "Manufacturing Processes Lab"),
                ("23A45501", "Soft Skills"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Electronics & Communication Engineering",
        "slug": "electronics-communication-engineering",
        "semesters": {
            1: ELECTRICAL_FIRST_YEAR_I,
            2: ECE_FIRST_YEAR_II,
            3: [
                ("23A35104", "Probability and Complex Variables"),
                ("23A35401a", "Managerial Economics and Financial Analysis"),
                ("23A35401b", "Organizational Behavior"),
                ("23A35401c", "Business Environment"),
                ("23A30402", "Signals, Systems and Stochastic Processes"),
                ("23A30403", "Electronic Devices and Circuits"),
                ("23A30404", "Digital Circuit Design"),
                ("23A30405", "Electronic Devices and Circuits Lab"),
                ("23A30406", "Digital Circuits and Signal Simulation Lab"),
                ("23A30502", "Python Programming"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A40401", "Linear Control Systems"),
                ("23A40402", "Electromagnetic Waves and Transmission Lines"),
                ("23A40403", "Electronic Circuits Analysis"),
                ("23A40404", "Analog and Digital Communications"),
                ("23A40405", "Electronic Circuits Analysis Lab"),
                ("23A40406", "Analog and Digital Communications Lab"),
                ("23A45501", "Soft Skills"),
                ("23A49902", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Computer Science & Engineering",
        "slug": "computer-science-engineering",
        "semesters": {
            1: ELECTRICAL_FIRST_YEAR_I,
            2: CSE_FIRST_YEAR_II,
            3: [
                ("23A35105", "Discrete Mathematics and Graph Theory"),
                ("23A35401a", "Managerial Economics and Financial Analysis"),
                ("23A35401b", "Organizational Behavior"),
                ("23A35401c", "Business Environment"),
                ("23A30503", "Digital Logic and Computer Organization"),
                ("23A30504", "Advanced Data Structures and Algorithms Analysis"),
                ("23A30505", "Object-Oriented Programming Through Java"),
                ("23A30506", "Advanced Data Structures and Algorithms Analysis Lab"),
                ("23A30507", "Object-Oriented Programming Through Java Lab"),
                ("23A30502", "Python Programming"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A49902", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A45102", "Probability and Statistics"),
                ("23A40501", "Operating Systems"),
                ("23A40502", "Database Management Systems"),
                ("23A40503", "Software Engineering"),
                ("23A40504", "Operating Systems Lab"),
                ("23A40505", "Database Management Systems Lab"),
                ("23A40506", "Full Stack Development"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Chemical Engineering",
        "slug": "chemical-engineering",
        "semesters": {
            1: CIVIL_MECHANICAL_CHEMICAL_FIRST_YEAR_I,
            2: CHEMICAL_FIRST_YEAR_II,
            3: [
                ("23A35106", "Numerical Methods and Laplace Transforms"),
                ("23A39901", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A35301", "Organic Chemistry"),
                ("23A30801", "Chemical Process Calculations"),
                ("23A30802", "Momentum Transfer"),
                ("23A30803", "Mechanical Operations"),
                ("23A35302", "Organic Chemistry Lab"),
                ("23A30804", "Mechanical Operations Lab"),
                ("23A30502", "Python Programming"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A45401a", "Managerial Economics and Financial Analysis"),
                ("23A45401b", "Organizational Behavior"),
                ("23A45401c", "Business Environment"),
                ("23A40801", "Chemical Engineering Thermodynamics-I"),
                ("23A40802", "Process Heat Transfer"),
                ("23A40803", "Instrumentation and Process Control"),
                ("23A40804", "Momentum Transfer Lab"),
                ("23A40805", "Process Heat Transfer Lab"),
                ("23A40806", "Instrumentation and Process Control Lab"),
                ("23A45501", "Soft Skills"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
    {
        "name": "Artificial Intelligence & Machine Learning",
        "slug": "artificial-intelligence-machine-learning",
        "semesters": {
            1: AIML_FIRST_YEAR_I,
            2: AIML_FIRST_YEAR_II,
            3: [
                ("23A35105", "Discrete Mathematics and Graph Theory"),
                ("23A39901", "Universal Human Values - Understanding Harmony and Ethical Human Conduct"),
                ("23A33901", "Artificial Intelligence"),
                ("23A30504", "Advanced Data Structures and Algorithms Analysis"),
                ("23A30505", "Object-Oriented Programming Through Java"),
                ("23A30506", "Advanced Data Structures and Algorithms Analysis Lab"),
                ("23A30507", "Object-Oriented Programming Through Java Lab"),
                ("23A30502", "Python Programming"),
                ("23A39902", "Environmental Science"),
            ],
            4: [
                ("23A43901", "Optimization Techniques"),
                ("23A45102", "Probability and Statistics"),
                ("23A43902", "Machine Learning"),
                ("23A40502", "Database Management Systems"),
                ("23A43903", "Digital Logic and Computer Organization"),
                ("23A43904", "AI and ML Lab"),
                ("23A40505", "Database Management Systems Lab"),
                ("23A40506", "Full Stack Development - I"),
                ("23A49901", "Design Thinking and Innovation"),
            ],
        },
    },
]


def seed_curriculum(apps, schema_editor):
    Department = apps.get_model("btech_notes", "Department")
    Semester = apps.get_model("btech_notes", "Semester")
    Subject = apps.get_model("btech_notes", "Subject")

    for curriculum in CURRICULA:
        department, _ = Department.objects.get_or_create(
            slug=curriculum["slug"],
            defaults={
                "name": curriculum["name"],
                "curriculum_source_url": SOURCE_URL,
            },
        )
        for number in range(1, 9):
            semester, _ = Semester.objects.get_or_create(
                department=department,
                number=number,
            )
            for code, name in curriculum["semesters"].get(number, []):
                Subject.objects.get_or_create(
                    semester=semester,
                    code=code,
                    name=name,
                )


class Migration(migrations.Migration):

    dependencies = [
        ("btech_notes", "0002_department"),
    ]

    operations = [
        migrations.RunPython(seed_curriculum, migrations.RunPython.noop),
    ]
