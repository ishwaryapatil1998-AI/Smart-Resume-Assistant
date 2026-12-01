import re
from rag_engine import ResumeRAG

SKILLS = ["python","java","c++","sql","mysql","pandas","numpy","scikit-learn",
"machine learning","deep learning","tensorflow","pytorch","keras","nlp",
"natural language processing","computer vision","generative ai","llm","langchain",
"rag","streamlit","flask","django","html","css","javascript","react","git",
"github","docker","aws","azure","power bi","tableau","excel","data analysis",
"data visualization","statistics","communication","problem solving"]

def has_term(text, term):
    return re.search(r"(?<![a-zA-Z0-9+#])"+re.escape(term)+r"(?![a-zA-Z0-9+#])", text, re.I) is not None

class ResumeAnalyzer:
    def __init__(self): self.rag = ResumeRAG()

    def analyze(self, resume, job=""):
        resume_skills = [x for x in SKILLS if has_term(resume, x)]
        job_skills = [x for x in SKILLS if has_term(job, x)]
        matched = [x for x in job_skills if x in resume_skills]
        missing = [x for x in job_skills if x not in resume_skills]
        score = round(100*len(matched)/len(job_skills)) if job_skills else None
        self.rag.build_index(resume)
        sentences = re.split(r"(?<=[.!?])\s+", re.sub(r"\s+"," ",resume))
        summary = " ".join([x for x in sentences if len(x)>30][:3]) or "Resume text extracted successfully."
        strengths = []
        if resume_skills: strengths.append("Detected skills: "+", ".join(resume_skills)+".")
        if re.search(r"project|developed|built", resume, re.I): strengths.append("Project or development experience is mentioned.")
        if re.search(r"experience|internship|worked", resume, re.I): strengths.append("Work experience or internship details are mentioned.")
        if not strengths: strengths.append("Add clear Skills, Education, Projects, and Experience sections.")
        improvements = ["Add measurable achievements where possible (numbers, percentages, time saved, or project scale)."]
        if len(resume.split()) < 150: improvements.append("The resume text is short; add relevant details if sections are missing.")
        if not re.search(r"project", resume, re.I): improvements.append("Consider adding a Projects section describing your role, tools, and outcomes.")
        if missing: improvements.append("Job-description skills not detected: "+", ".join(missing)+". Include them only if you genuinely have them.")
        ats = [f"Approximate extracted word count: {len(resume.split())}.",
               f"Recognized resume skills: {len(resume_skills)}.",
               f"Job-description skills matched: {len(matched)} of {len(job_skills)}.",
               "Use standard headings and simple formatting. This is not an official ATS score."]
        questions = ["Tell me about yourself and your most relevant experience.",
                     "Describe a project, your contribution, and its result.",
                     "What was a difficult problem you solved?"]
        if "python" in resume_skills: questions.append("How have you used Python in a project?")
        if "machine learning" in resume_skills: questions.append("Explain a machine-learning model you have used.")
        return {"summary":"### Resume overview\n\n"+summary,
                "strengths":"### Potential strengths\n\n"+"\n".join("- "+x for x in strengths),
                "improvements":"### Suggested improvements\n\n"+"\n".join("- "+x for x in improvements),
                "ats":"### ATS-style review\n\n"+"\n".join("- "+x for x in ats),
                "questions":"### Practice interview questions\n\n"+"\n".join(f"{i}. {x}" for i,x in enumerate(questions,1)),
                "skills":{"score":score,"resume_skills":resume_skills,"matched":matched,"missing":missing}}

    def chat(self, question, resume_text):
        if not self.rag.chunks: self.rag.build_index(resume_text)
        passages = self.rag.retrieve(question)
        if not passages:
            return "I could not find a closely related section. Try asking about a skill, project, education, or experience in the resume."
        return "Relevant resume text:\n\n" + "\n\n".join("- "+p for p in passages) + "\n\nThis response is based on retrieved resume text; verify it against the original."
