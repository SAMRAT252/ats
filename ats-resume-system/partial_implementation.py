"""
========================================================================================
PROJECT TITLE: AI-Powered ATS Resume Screening & Job Matching System
MODULE       : Partial Implementation (Core NLP & Machine Learning Engine)
AUTHOR       : B.Tech CSE (AIML)
========================================================================================
This standalone script implements the fundamental AI/ML pipeline:
  1. Data Ingestion & Preprocessing (Cleaning, Tokenization, Stopwords, Lemmatization)
  2. Feature Extraction via TF-IDF Vector Space Model (Scikit-Learn)
  3. Geometric Semantic Matching via Cosine Similarity
  4. Multi-Criteria Composite ATS Compatibility Scoring Engine
========================================================================================
"""

import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure required NLTK resources are available
for resource in ['punkt', 'punkt_tab', 'stopwords', 'wordnet']:
    try:
        nltk.download(resource, quiet=True)
    except Exception:
        pass


# ======================================================================================
# 1. PREPROCESSING PIPELINE
# ======================================================================================
class TextPreprocessor:
    """Handles raw text normalization, cleaning, tokenization, and lemmatization."""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()

    def clean_text(self, text: str) -> str:
        """Removes special characters, formatting noise, and URLs."""
        if not text:
            return ""
        text = re.sub(r'https?://\S+|www\.\S+', ' ', text)
        text = re.sub(r'\S+@\S+', ' ', text)
        text = re.sub(r'[^a-zA-Z0-9\s\+\#\.\-]', ' ', text)
        return re.sub(r'\s+', ' ', text).strip().lower()

    def preprocess(self, text: str) -> str:
        """Complete NLP pipeline: Clean -> Tokenize -> Stopword Removal -> Lemmatize."""
        cleaned = self.clean_text(text)
        tokens = word_tokenize(cleaned)
        
        # Remove common English stop-words while retaining meaningful tech terms
        filtered = [t for t in tokens if t not in self.stop_words and len(t) > 1]
        
        # Reduce inflected forms to root dictionary lemmas (e.g. developing -> develop)
        lemmatized = [self.lemmatizer.lemmatize(t, pos='v') for t in filtered]
        
        return " ".join(lemmatized)


# ======================================================================================
# 2. FEATURE EXTRACTION & COSINE SIMILARITY MATCHER
# ======================================================================================
class ATSMatcher:
    """Computes TF-IDF vector representations and geometric cosine similarity."""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))

    def compute_similarity(self, resume_text: str, jd_text: str) -> float:
        """Calculates cosine angle between resume and JD high-dimensional vectors."""
        tfidf_matrix = self.vectorizer.fit_transform([resume_text, jd_text])
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return float(similarity)

    def extract_top_keywords(self, text: str, top_n: int = 8) -> list:
        """Extracts most salient terms based on TF-IDF feature weights."""
        vec = TfidfVectorizer(max_features=top_n, stop_words='english')
        try:
            matrix = vec.fit_transform([text])
            feature_names = vec.get_feature_names_out()
            scores = matrix.toarray()[0]
            word_scores = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)
            return [word for word, score in word_scores]
        except ValueError:
            return []


# ======================================================================================
# 3. MULTI-CRITERIA ATS SCORING ENGINE
# ======================================================================================
def calculate_ats_composite_score(resume_text: str, jd_text: str, required_skills: list):
    """
    Computes weighted ATS score based on:
      • Keyword / Semantic Similarity : 40%
      • Technical Skill Overlap       : 40%
      • Resume Section Completeness   : 20%
    """
    preprocessor = TextPreprocessor()
    matcher = ATSMatcher()

    # Preprocess both documents
    clean_resume = preprocessor.preprocess(resume_text)
    clean_jd = preprocessor.preprocess(jd_text)

    # 1. Semantic Cosine Alignment (0-100%)
    similarity_score = matcher.compute_similarity(clean_resume, clean_jd) * 100.0

    # 2. Required Skill Overlap
    resume_lower = resume_text.lower()
    matched_skills = [s for s in required_skills if re.search(r'\b' + re.escape(s.lower()) + r'\b', resume_lower)]
    missing_skills = [s for s in required_skills if s not in matched_skills]
    skill_score = (len(matched_skills) / len(required_skills) * 100.0) if required_skills else 100.0

    # 3. Section Completeness Check
    expected_sections = ['education', 'skills', 'experience', 'projects']
    sections_found = [sec for sec in expected_sections if sec in resume_lower]
    structure_score = (len(sections_found) / len(expected_sections)) * 100.0

    # Weighted composite sum
    total_ats_score = (similarity_score * 0.40) + (skill_score * 0.40) + (structure_score * 0.20)

    return {
        'total_ats_score': round(total_ats_score, 1),
        'similarity_score': round(similarity_score, 1),
        'skill_score': round(skill_score, 1),
        'structure_score': round(structure_score, 1),
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'salient_keywords': matcher.extract_top_keywords(clean_resume, top_n=6)
    }


# ======================================================================================
# 4. DEMONSTRATION & TEST BENCHMARK
# ======================================================================================
if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("  AI-POWERED ATS RESUME SCREENING - PARTIAL IMPLEMENTATION ENGINE")
    print("=" * 70)

    sample_jd = """
    We are seeking a Machine Learning Engineer proficient in Python, PyTorch, TensorFlow,
    NLP, Scikit-learn, SQL, Docker, and Git. Experience building end-to-end ML pipelines,
    feature engineering, and deploying model REST APIs required.
    """
    required_skills = ['Python', 'PyTorch', 'TensorFlow', 'NLP', 'Docker', 'SQL', 'Git', 'Kubernetes']

    sample_resume = """
    Candidate: Samrat Gupta | Email: guptasamrat252@gmail.com
    EDUCATION:
    Bachelor of Technology in Computer Science & Engineering (AI/ML)
    
    SKILLS:
    Python, PyTorch, Scikit-learn, NLP, Computer Vision, SQL, Git, REST APIs, Pandas, NumPy
    
    EXPERIENCE:
    Machine Learning Intern - Developed text classification models using NLTK and TF-IDF.
    Built automated data preprocessing pipelines and trained deep learning algorithms.
    
    PROJECTS:
    AI-Powered ATS Resume Screening System with Cosine Similarity and Skill Extraction.
    """

    print("\n[Target Role]       : Machine Learning Engineer")
    print(f"[Required Skills]   : {', '.join(required_skills)}")
    print("\nRunning NLP Preprocessing and Vector Space Modeling...")

    results = calculate_ats_composite_score(sample_resume, sample_jd, required_skills)

    print("\n" + "-" * 70)
    print(f"  ★ FINAL ATS COMPATIBILITY SCORE : {results['total_ats_score']}%")
    print("-" * 70)
    print(f"  • Semantic Cosine Similarity   : {results['similarity_score']}% (Weight: 40%)")
    print(f"  • Skill Taxonomy Overlap       : {results['skill_score']}% (Weight: 40%)")
    print(f"  • Resume Structure Integrity   : {results['structure_score']}% (Weight: 20%)")
    print("-" * 70)
    print(f"  [✓] Matched Skills ({len(results['matched_skills'])})  : {', '.join(results['matched_skills'])}")
    print(f"  [!] Missing Skills ({len(results['missing_skills'])})  : {', '.join(results['missing_skills'])}")
    print(f"  [#] Salient Keywords    : {', '.join(results['salient_keywords'])}")
    print("=" * 70 + "\n")
