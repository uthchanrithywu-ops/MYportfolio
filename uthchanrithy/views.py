from django.shortcuts import render

def cv(request):

    context = {
        "personal": {
            "name": "Uth Chanrithy",
            "email": "uchanrithy@gmail.com",
            "phone": "010405003",
            "birthday": "10 Jan 2005",
            "gender": "Male",
            "location": "Thmor Kol Village, Choam Chao Commune, Phnom Penh, Cambodia",
            "photo": "uthchanrithy/images/Rithy.jpg"
        },

        "education": [
            {
                "school": "Milky Way School",
                "description_lines": [
                    "2013–2024: Graduated Grade 12 Khmer Literature.",
                    "2013-2034: Graduated Grade 12 English Department."
                ]
            },
            {
                "school": "Western University",
                "major": "Computer Science",
                "year": "Year 3 Semester 1",
                "gpa": "3.39"
            }
        ],

        "technical_skills": [
            "HTML",
            "CSS",
            "Python",
            "Django",
            "PHP",
            "Boostrap",
            "JavaScript",
            "ReactJS",
            "TailwindCSS",

        ],

        "soft_skills": [
            "Communication",
            "Teamwork",
            "Problem Solving",
            "Leadership",
            "Research"
        ],

        "experience": [
            {
                "type": "Internship",
                "company": "Spring Education Center",
                "role": "Marketing Intern",
                "year": "2025"
            },
            {
                "type": "Project",
                "About": "Personal CV Website",
                "role": "Built using HTML, CSS, and Django",
                "year": "2/1/2026"
            },
            {
                "type": "Project",
                "About": "Library Management System",
                "role": "Built using PHP and SQLServer",
                "year": "20/10/2026",
                "link": "https://rithy.infinityfree.me/"
            },
            {
                "type": "Project",
                "About": "School Frontend Website",
                "role": "Built using ReactJS and TailwindCSS",
                "year": "20/5/2026",
                "link": "https://scholl-fronted-website-react.vercel.app/"
            },
            {
                "type": "Project",
                "About": "BACILL Calculator Website",
                "role": "Built using PHP and SQLServer",
                "year": "14/6/2026",
                "link": "http://bacillcalculate.infinityfree.me/Login_signup/login.php"
            },
        ],
        "contact_info": {
            "email": "uchanrithy@gmail.com",
            "phone": "+855 10405003",
            "Telegram": "@UC_RITHY",
            "github": "https://github.com/uthchanrithywu-ops",
        },

        "hobbies": [
            "Coding",
            "Gaming",
            "Reading",
            "Football",
            "Music"
        ]
    }

    return render(request, "uthchanrithy/rithy.html", context)
