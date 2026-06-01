ROLE_SKILLS={
    "Python Developer":[
        "python",
        "flask",
        "sql",
        "git",
        "rest api"
    ],
    "Backend Developer":[
        "python",
        "flask",
        "sql",
       "postgresql",
       "git",
       "api" 
    ],
    "Data Analyst":[
        "python",
        "sql",
        "excel",
        "power bi",
        "statistics"
    ],
    "Machine Learning":[
        "python",
        "machine learning",
        "tensorflow",
        "pytorch",
        "numpy"
    ]
}
from flask import Flask,render_template,request
from pypdf import PdfReader
import os
app=Flask(__name__)
UPLOAD_FOLDER="uploads"
app.config['UPLOAD_FOLDER']=UPLOAD_FOLDER
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/analyzer',methods=['POST'])
def analyzer():
    file=request.files['resume']
    if file.filename=='':
        return "No file selected"
    save_path=os.path.join(app.config['UPLOAD_FOLDER'],file.filename)
    file.save(save_path)
    reader=PdfReader(save_path)
    resume_text=""
    for page in reader.pages:
        text=page.extract_text()
        if text:
            resume_text+=text+"\n"
    resume_text=resume_text.lower()
    detected_skills=set()
    all_skills=set()
    for skills in ROLE_SKILLS.values():
        for skill in skills:
            all_skills.add(skill)
    role_results={}
    for role,role_skills in ROLE_SKILLS.items():
        found=[]
        missing=[]
        for skill in role_skills:
            if skill in resume_text:
                found.append(skill)
            else:
                missing.append(skill)
        score=round(
            (len(found)/len(role_skills))*100
        )
        role_results[role]={
            "score":score,
            "missing":missing
        }
        return render_template(
            "result.html",
            detected_skills=sorted(detected_skills),
            role_results=role_results
        )


    
if __name__=="__main__":
    app.run(debug=True)