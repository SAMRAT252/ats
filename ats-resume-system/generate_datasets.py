import os, json, csv

bases = [
    'C:/Users/gupta/.gemini/antigravity/scratch/ats-resume-system',
    'C:/Users/gupta/Downloads/ats-resume-system'
]

skills_data = [
    ('Programming Languages', 'Python', 'Technical', 0.95),
    ('Programming Languages', 'Java', 'Technical', 0.90),
    ('Programming Languages', 'JavaScript', 'Technical', 0.95),
    ('Programming Languages', 'TypeScript', 'Technical', 0.90),
    ('Programming Languages', 'C++', 'Technical', 0.85),
    ('Programming Languages', 'C#', 'Technical', 0.85),
    ('Programming Languages', 'Go', 'Technical', 0.85),
    ('Programming Languages', 'Rust', 'Technical', 0.80),
    ('Programming Languages', 'SQL', 'Technical', 0.95),
    ('Programming Languages', 'PHP', 'Technical', 0.75),
    ('Programming Languages', 'Ruby', 'Technical', 0.75),
    ('Programming Languages', 'Swift', 'Technical', 0.80),
    ('Programming Languages', 'Kotlin', 'Technical', 0.80),
    ('Programming Languages', 'R', 'Technical', 0.80),
    ('Programming Languages', 'Bash', 'Technical', 0.85),

    ('Web Technologies', 'React', 'Technical', 0.95),
    ('Web Technologies', 'Node.js', 'Technical', 0.90),
    ('Web Technologies', 'Next.js', 'Technical', 0.85),
    ('Web Technologies', 'Express', 'Technical', 0.85),
    ('Web Technologies', 'Django', 'Technical', 0.85),
    ('Web Technologies', 'Flask', 'Technical', 0.80),
    ('Web Technologies', 'FastAPI', 'Technical', 0.85),
    ('Web Technologies', 'Spring Boot', 'Technical', 0.85),
    ('Web Technologies', 'Angular', 'Technical', 0.80),
    ('Web Technologies', 'Vue.js', 'Technical', 0.80),
    ('Web Technologies', 'HTML5', 'Technical', 0.90),
    ('Web Technologies', 'CSS3', 'Technical', 0.90),
    ('Web Technologies', 'Tailwind CSS', 'Technical', 0.85),
    ('Web Technologies', 'REST API', 'Technical', 0.95),
    ('Web Technologies', 'GraphQL', 'Technical', 0.85),

    ('Data Science & ML', 'Machine Learning', 'Technical', 0.95),
    ('Data Science & ML', 'Deep Learning', 'Technical', 0.90),
    ('Data Science & ML', 'TensorFlow', 'Technical', 0.85),
    ('Data Science & ML', 'PyTorch', 'Technical', 0.90),
    ('Data Science & ML', 'Scikit-learn', 'Technical', 0.90),
    ('Data Science & ML', 'Pandas', 'Technical', 0.90),
    ('Data Science & ML', 'NumPy', 'Technical', 0.90),
    ('Data Science & ML', 'NLP', 'Technical', 0.90),
    ('Data Science & ML', 'Large Language Models (LLM)', 'Technical', 0.95),
    ('Data Science & ML', 'Computer Vision', 'Technical', 0.85),
    ('Data Science & ML', 'Data Visualization', 'Technical', 0.85),
    ('Data Science & ML', 'Tableau', 'Technical', 0.80),
    ('Data Science & ML', 'Power BI', 'Technical', 0.80),
    ('Data Science & ML', 'Statistics', 'Technical', 0.85),
    ('Data Science & ML', 'Feature Engineering', 'Technical', 0.85),

    ('Cloud & DevOps', 'AWS', 'Technical', 0.95),
    ('Cloud & DevOps', 'Azure', 'Technical', 0.85),
    ('Cloud & DevOps', 'Google Cloud Platform (GCP)', 'Technical', 0.85),
    ('Cloud & DevOps', 'Docker', 'Technical', 0.90),
    ('Cloud & DevOps', 'Kubernetes', 'Technical', 0.90),
    ('Cloud & DevOps', 'CI/CD Pipelines', 'Technical', 0.90),
    ('Cloud & DevOps', 'Terraform', 'Technical', 0.85),
    ('Cloud & DevOps', 'Git', 'Technical', 0.95),
    ('Cloud & DevOps', 'GitHub Actions', 'Technical', 0.85),
    ('Cloud & DevOps', 'Linux Administration', 'Technical', 0.85),

    ('Databases', 'PostgreSQL', 'Technical', 0.90),
    ('Databases', 'MySQL', 'Technical', 0.90),
    ('Databases', 'MongoDB', 'Technical', 0.85),
    ('Databases', 'Redis', 'Technical', 0.85),
    ('Databases', 'Elasticsearch', 'Technical', 0.80),
    ('Databases', 'SQLite', 'Technical', 0.80),

    ('UI/UX & Design', 'Figma', 'Technical', 0.95),
    ('UI/UX & Design', 'Adobe Photoshop', 'Technical', 0.90),
    ('UI/UX & Design', 'Adobe Illustrator', 'Technical', 0.90),
    ('UI/UX & Design', 'Adobe InDesign', 'Technical', 0.85),
    ('UI/UX & Design', 'Typography', 'Technical', 0.80),
    ('UI/UX & Design', 'Branding & Identity', 'Technical', 0.85),
    ('UI/UX & Design', 'Wireframing & Prototyping', 'Technical', 0.90),
    ('UI/UX & Design', 'User Research', 'Technical', 0.85),

    ('Soft Skills', 'Problem Solving', 'Soft', 0.95),
    ('Soft Skills', 'Communication', 'Soft', 0.95),
    ('Soft Skills', 'Team Collaboration', 'Soft', 0.90),
    ('Soft Skills', 'Agile / Scrum', 'Soft', 0.90),
    ('Soft Skills', 'Critical Thinking', 'Soft', 0.90),
    ('Soft Skills', 'Leadership', 'Soft', 0.85),
    ('Soft Skills', 'Time Management', 'Soft', 0.85),
    ('Soft Skills', 'Adaptability', 'Soft', 0.85)
]

job_descriptions_data = [
    {
        'id': 1,
        'title': 'AI & Machine Learning Engineer',
        'company': 'Obsidian AI Labs',
        'experience_required': '2-4 years',
        'description': 'We are looking for a Machine Learning Engineer proficient in Python, PyTorch, TensorFlow, Scikit-learn, NLP, LLMs, computer vision, data analysis, SQL, Docker, and Git. Experience building and deploying machine learning pipelines, REST APIs, and model evaluation.',
        'required_skills': ['Python', 'PyTorch', 'TensorFlow', 'Scikit-learn', 'NLP', 'LLMs', 'Docker', 'SQL', 'Git']
    },
    {
        'id': 2,
        'title': 'Full-Stack Software Engineer',
        'company': 'Nexus Technologies',
        'experience_required': '3+ years',
        'description': 'Full-Stack Software Engineer with expertise in Python, JavaScript, TypeScript, React, Node.js, SQL, PostgreSQL, Docker, Git, REST APIs, and CI/CD pipelines. Strong problem solving, software architecture, and agile team collaboration.',
        'required_skills': ['JavaScript', 'TypeScript', 'React', 'Node.js', 'Python', 'PostgreSQL', 'Docker', 'REST API', 'Git']
    },
    {
        'id': 3,
        'title': 'Senior Graphic & UI/UX Specialist',
        'company': 'Creative Design Studio',
        'experience_required': '3-5 years',
        'description': 'Senior Graphic Designer and UI/UX Specialist with expertise in Adobe Creative Suite, Illustrator, Photoshop, InDesign, Figma, typography, branding, marketing collateral, presentation design, and web design (HTML, CSS). Strong creative direction, concept development, client presentation, and collaboration skills.',
        'required_skills': ['Figma', 'Photoshop', 'Illustrator', 'InDesign', 'Typography', 'Branding', 'HTML', 'CSS']
    },
    {
        'id': 4,
        'title': 'Data Scientist & Analytics Specialist',
        'company': 'Quantum Analytics',
        'experience_required': '2-5 years',
        'description': 'Looking for a Data Scientist skilled in Python, SQL, Pandas, NumPy, statistical modeling, data visualization with Tableau and Matplotlib, exploratory data analysis, and predictive machine learning models.',
        'required_skills': ['Python', 'SQL', 'Pandas', 'NumPy', 'Tableau', 'Machine Learning', 'Statistics']
    },
    {
        'id': 5,
        'title': 'DevOps & Cloud Infrastructure Engineer',
        'company': 'CloudScale Systems',
        'experience_required': '3-6 years',
        'description': 'DevOps Engineer proficient in AWS, Docker, Kubernetes, Terraform, Linux, CI/CD pipeline automation, GitHub Actions, monitoring, and infrastructure security.',
        'required_skills': ['AWS', 'Docker', 'Kubernetes', 'Terraform', 'CI/CD', 'Linux', 'Git']
    }
]

sample_resumes_data = [
    {
        'candidate_name': 'Aparna Khatri',
        'target_role': 'Senior Graphic & UI/UX Specialist',
        'email': 'aparna.khatri@gmail.com',
        'phone': '(212) 256-1414',
        'skills': ['Photoshop', 'Illustrator', 'InDesign', 'Figma', 'Branding', 'Typography', 'HTML', 'CSS', 'Creative Suite'],
        'experience_summary': '6+ years managing end-to-end design processes from concept to delivery. Expert in Adobe Creative Suite and brand visual systems.',
        'education': 'Bachelor of Fine Arts (B.F.A.) in Graphic Design'
    },
    {
        'candidate_name': 'Samrat Gupta',
        'target_role': 'AI & Machine Learning Engineer',
        'email': 'guptasamrat252@gmail.com',
        'phone': '(555) 342-9810',
        'skills': ['Python', 'PyTorch', 'TensorFlow', 'Scikit-learn', 'NLP', 'Computer Vision', 'SQL', 'Docker', 'Git'],
        'experience_summary': '3+ years building and deploying deep learning computer vision and NLP models. Experienced with ML pipelines and cloud integration.',
        'education': 'Bachelor of Technology in Computer Science & Engineering (AI/ML)'
    },
    {
        'candidate_name': 'Alex Chen',
        'target_role': 'Full-Stack Software Engineer',
        'email': 'alex.chen@devmail.io',
        'phone': '(415) 890-1234',
        'skills': ['JavaScript', 'TypeScript', 'React', 'Node.js', 'PostgreSQL', 'REST API', 'Docker', 'Git', 'Tailwind CSS'],
        'experience_summary': '4+ years developing scalable SaaS web applications, microservices, and interactive UI dashboards with React and Node.js.',
        'education': 'B.S. in Computer Science'
    }
]

for base in bases:
    os.makedirs(f'{base}/datasets', exist_ok=True)
    os.makedirs(f'{base}/database', exist_ok=True)

    # 1. Skills CSV & JSON
    with open(f'{base}/datasets/skills_taxonomy.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Category', 'Skill_Name', 'Skill_Type', 'Importance_Weight'])
        writer.writerows(skills_data)

    with open(f'{base}/datasets/skills_taxonomy.json', 'w', encoding='utf-8') as f:
        json.dump([{'category': r[0], 'skill_name': r[1], 'type': r[2], 'weight': r[3]} for r in skills_data], f, indent=2)

    # 2. Job Descriptions CSV & JSON
    with open(f'{base}/datasets/job_descriptions.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Title', 'Company', 'Experience_Required', 'Required_Skills', 'Description'])
        for jd in job_descriptions_data:
            writer.writerow([jd['id'], jd['title'], jd['company'], jd['experience_required'], ', '.join(jd['required_skills']), jd['description']])

    with open(f'{base}/datasets/job_descriptions.json', 'w', encoding='utf-8') as f:
        json.dump(job_descriptions_data, f, indent=2)

    # 3. Sample Resumes CSV & JSON
    with open(f'{base}/datasets/sample_resumes.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Candidate_Name', 'Target_Role', 'Email', 'Phone', 'Skills', 'Education', 'Experience_Summary'])
        for r in sample_resumes_data:
            writer.writerow([r['candidate_name'], r['target_role'], r['email'], r['phone'], ', '.join(r['skills']), r['education'], r['experience_summary']])

    with open(f'{base}/datasets/sample_resumes.json', 'w', encoding='utf-8') as f:
        json.dump(sample_resumes_data, f, indent=2)

    # 4. In database/ folder
    with open(f'{base}/database/dataset_skills.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Category', 'Skill_Name', 'Skill_Type', 'Importance_Weight'])
        writer.writerows(skills_data)

    with open(f'{base}/database/dataset_jobs.json', 'w', encoding='utf-8') as f:
        json.dump(job_descriptions_data, f, indent=2)

    with open(f'{base}/database/seed_data.sql', 'w', encoding='utf-8') as f:
        f.write('-- Pre-seeded benchmark job descriptions\n')
        for jd in job_descriptions_data:
            desc_escaped = jd['description'].replace("'", "''")
            f.write(f"INSERT OR IGNORE INTO job_descriptions (user_id, title, company, experience_required, description, parsed_data) VALUES (1, '{jd['title']}', '{jd['company']}', '{jd['experience_required']}', '{desc_escaped}', '{{}}');\n")

print("All dataset files successfully created.")
