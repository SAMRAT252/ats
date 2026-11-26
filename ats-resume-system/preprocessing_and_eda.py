"""
========================================================================================
AI-Powered ATS Resume Screening System
EDA (Exploratory Data Analysis) & NLP Preprocessing Pipeline Implementation
========================================================================================
Author: B.Tech CSE-AIML
Project: Obsidian AI - Career Intelligence & ATS Resume Screening
Modules Implemented:
  1. Data Ingestion & Integrity Auditing
  2. End-to-End NLP Preprocessing Pipeline (Cleaning, Tokenization, Stopwords, Lemmatization)
  3. Text Normalization Before-and-After Comparisons
  4. Exploratory Data Analysis (EDA) on Skills Taxonomy, Job Descriptions, and Resumes
  5. Vocabulary Distribution, Lexical Diversity & N-Gram Feature Extraction
  6. TF-IDF Matrix Vectorization & Cross-Document Cosine Similarity Heatmap
  7. Automated Visualizations Export (eda_plots/)
========================================================================================
"""

import os
import re
import sys
import pandas as pd
import numpy as np
from collections import Counter

# NLP & ML Libraries
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.util import ngrams
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Ensure NLTK data dependencies are downloaded
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
nltk.download('omw-1.4', quiet=True)

# Determine working directory and paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASETS_DIR = os.path.join(BASE_DIR, 'datasets')
PLOTS_DIR = os.path.join(BASE_DIR, 'eda_plots')
os.makedirs(PLOTS_DIR, exist_ok=True)

SKILLS_CSV = os.path.join(DATASETS_DIR, 'skills_taxonomy.csv')
JOBS_CSV = os.path.join(DATASETS_DIR, 'job_descriptions.csv')
RESUMES_CSV = os.path.join(DATASETS_DIR, 'sample_resumes.csv')


# ======================================================================================
# 1. DATA INGESTION & AUDIT
# ======================================================================================
def load_datasets():
    print("=" * 70)
    print(" 1. DATA INGESTION & INTEGRITY AUDIT")
    print("=" * 70)
    
    if not os.path.exists(SKILLS_CSV):
        raise FileNotFoundError(f"Missing dataset at {SKILLS_CSV}")
        
    skills_df = pd.read_csv(SKILLS_CSV)
    jobs_df = pd.read_csv(JOBS_CSV)
    resumes_df = pd.read_csv(RESUMES_CSV)
    
    print(f"[✓] Skills Taxonomy Loaded    : {skills_df.shape[0]} rows, {skills_df.shape[1]} columns")
    print(f"[✓] Job Descriptions Loaded   : {jobs_df.shape[0]} benchmark postings")
    print(f"[✓] Sample Resumes Loaded     : {resumes_df.shape[0]} benchmark profiles")
    print("\n--- Missing Value Audit ---")
    print("Skills Taxonomy Nulls  :\n", skills_df.isnull().sum().to_dict())
    print("Job Descriptions Nulls :\n", jobs_df.isnull().sum().to_dict())
    print("Sample Resumes Nulls   :\n", resumes_df.isnull().sum().to_dict())
    
    return skills_df, jobs_df, resumes_df


# ======================================================================================
# 2. NLP PREPROCESSING PIPELINE
# ======================================================================================
class NLPPreprocessor:
    """
    Production-grade text normalization and tokenization pipeline:
      Step 1: Lowercase & Regex Cleaning (Strip special symbols, formatting noise)
      Step 2: Tokenization (NLTK word_tokenize)
      Step 3: Stop-word Filtering (NLTK standard English corpus)
      Step 4: WordNet Lemmatization (Reduce to canonical root lemmas)
    """
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
        # Custom domain exclusions: preserve terms like 'c', 'r', 'go' if necessary
        self.lemmatizer = WordNetLemmatizer()

    def clean_raw_text(self, text: str) -> str:
        if not isinstance(text, str):
            return ""
        # Remove URLs and email patterns for raw body text normalization
        text = re.sub(r'https?://\S+|www\.\S+', ' ', text)
        text = re.sub(r'\S+@\S+', ' ', text)
        # Retain alphanumeric characters, hyphens, and whitespace
        text = re.sub(r'[^a-zA-Z0-9\s\+\#\.\-]', ' ', text)
        # Collapse multi-spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text

    def tokenize(self, text: str) -> list:
        return word_tokenize(text.lower())

    def remove_stopwords(self, tokens: list) -> list:
        # Keep tokens with length >= 2 or recognized programming symbols
        return [
            t for t in tokens 
            if t not in self.stop_words and (len(t) > 1 or t in {'c', 'r'})
        ]

    def lemmatize(self, tokens: list) -> list:
        # Lemmatize verbs, nouns, and adjectives
        return [self.lemmatizer.lemmatize(t, pos='v') for t in tokens]

    def full_pipeline(self, raw_text: str) -> dict:
        cleaned = self.clean_raw_text(raw_text)
        raw_tokens = self.tokenize(cleaned)
        filtered_tokens = self.remove_stopwords(raw_tokens)
        lemmatized_tokens = self.lemmatize(filtered_tokens)
        processed_text = " ".join(lemmatized_tokens)
        
        return {
            'cleaned_text': cleaned,
            'raw_tokens': raw_tokens,
            'filtered_tokens': filtered_tokens,
            'lemmatized_tokens': lemmatized_tokens,
            'processed_text': processed_text,
            'raw_count': len(raw_tokens),
            'processed_count': len(lemmatized_tokens),
            'reduction_ratio': round(1.0 - (len(lemmatized_tokens) / max(len(raw_tokens), 1)), 3)
        }


def demonstrate_preprocessing(preprocessor, sample_text):
    print("\n" + "=" * 70)
    print(" 2. NLP PREPROCESSING PIPELINE DEMONSTRATION")
    print("=" * 70)
    print("\n[Input Raw Text (Excerpt)]:\n", sample_text[:180] + "...")
    
    result = preprocessor.full_pipeline(sample_text)
    
    print("\n[Step 1: Cleaned Text]:\n", result['cleaned_text'][:160] + "...")
    print(f"\n[Step 2: Raw Tokens ({result['raw_count']} total)]:\n", result['raw_tokens'][:12])
    print(f"\n[Step 3: Filtered Stopwords ({len(result['filtered_tokens'])} remaining)]:\n", result['filtered_tokens'][:12])
    print(f"\n[Step 4: Lemmatized Canonical Roots ({result['processed_count']} tokens)]:\n", result['lemmatized_tokens'][:12])
    print(f"\n[Normalized Output String]:\n", result['processed_text'][:160] + "...")
    print(f"\n[Noise Reduction]: {result['reduction_ratio'] * 100:.1f}% reduction in token volume.")


# ======================================================================================
# 3. EXPLORATORY DATA ANALYSIS (EDA) & STATISTICS
# ======================================================================================
def perform_eda(skills_df, jobs_df, resumes_df, preprocessor):
    print("\n" + "=" * 70)
    print(" 3. EXPLORATORY DATA ANALYSIS (EDA) & TEXT METRICS")
    print("=" * 70)
    
    # --- A. Skills Taxonomy Breakdown ---
    category_counts = skills_df['Category'].value_counts()
    type_counts = skills_df['Skill_Type'].value_counts()
    
    print("\n[A] Skills Taxonomy Distribution by Category:")
    for cat, count in category_counts.items():
        print(f"  • {cat:<25}: {count:>3} skills ({count/len(skills_df)*100:.1f}%)")
    
    print(f"\n[B] Technical vs. Soft Skills:")
    for stype, count in type_counts.items():
        print(f"  • {stype:<12}: {count:>3} skills ({count/len(skills_df)*100:.1f}%)")
        
    print(f"\n[C] Skills Importance Weight Summary:")
    print(skills_df['Importance_Weight'].describe().to_string())

    # --- B. Job Descriptions Lexical Analysis ---
    jobs_df['processed_desc'] = jobs_df['Description'].apply(lambda x: preprocessor.full_pipeline(x)['processed_text'])
    jobs_df['raw_word_count'] = jobs_df['Description'].apply(lambda x: len(x.split()))
    jobs_df['clean_word_count'] = jobs_df['processed_desc'].apply(lambda x: len(x.split()))
    jobs_df['vocab_size'] = jobs_df['processed_desc'].apply(lambda x: len(set(x.split())))
    jobs_df['lexical_diversity'] = round(jobs_df['vocab_size'] / jobs_df['clean_word_count'], 3)
    
    print("\n[D] Job Description Complexity & Lexical Diversity:")
    metrics_table = jobs_df[['Title', 'raw_word_count', 'clean_word_count', 'vocab_size', 'lexical_diversity']]
    print(metrics_table.to_string(index=False))

    # --- C. Sample Resumes Feature Analysis ---
    resumes_df['combined_text'] = resumes_df['Skills'] + " " + resumes_df['Education'] + " " + resumes_df['Experience_Summary']
    resumes_df['processed_resume'] = resumes_df['combined_text'].apply(lambda x: preprocessor.full_pipeline(x)['processed_text'])
    resumes_df['resume_words'] = resumes_df['processed_resume'].apply(lambda x: len(x.split()))
    
    print("\n[E] Resume Candidate Profiles Overview:")
    print(resumes_df[['Candidate_Name', 'Target_Role', 'resume_words']].to_string(index=False))

    return jobs_df, resumes_df


# ======================================================================================
# 4. N-GRAM & TF-IDF FEATURE EXTRACTION
# ======================================================================================
def extract_ngram_features(jobs_df, resumes_df):
    print("\n" + "=" * 70)
    print(" 4. N-GRAM & KEYWORD IMPORTANCE EXTRACTION")
    print("=" * 70)
    
    all_corpus = list(jobs_df['processed_desc']) + list(resumes_df['processed_resume'])
    all_words = " ".join(all_corpus).split()
    
    # Unigram, Bigram, and Trigram extraction
    bigrams = list(ngrams(all_words, 2))
    trigrams = list(ngrams(all_words, 3))
    
    top_bigrams = Counter([" ".join(bg) for bg in bigrams]).most_common(8)
    top_trigrams = Counter([" ".join(tg) for tg in trigrams]).most_common(5)
    
    print("\n[A] Top Technical Bigrams in Corpus:")
    for bg, freq in top_bigrams:
        print(f"  • {bg:<30}: {freq} occurrences")
        
    print("\n[B] Top Technical Trigrams in Corpus:")
    for tg, freq in top_trigrams:
        print(f"  • {tg:<35}: {freq} occurrences")

    # Fit TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(max_features=50, ngram_range=(1, 2))
    tfidf_matrix = vectorizer.fit_transform(all_corpus)
    feature_names = np.array(vectorizer.get_feature_names_out())
    mean_tfidf = tfidf_matrix.mean(axis=0).A1
    
    top_tfidf_idx = mean_tfidf.argsort()[::-1][:10]
    print("\n[C] Top 10 Corpus Keywords by Average TF-IDF Importance:")
    for rank, idx in enumerate(top_tfidf_idx, 1):
        print(f"  {rank:>2}. {feature_names[idx]:<25} (TF-IDF Weight: {mean_tfidf[idx]:.4f})")
        
    return vectorizer, feature_names, mean_tfidf


# ======================================================================================
# 5. COSINE SIMILARITY CROSS-EVALUATION
# ======================================================================================
def compute_similarity_matrix(jobs_df, resumes_df):
    print("\n" + "=" * 70)
    print(" 5. CROSS-DOCUMENT COSINE SIMILARITY MATRIX")
    print("=" * 70)
    
    vectorizer = TfidfVectorizer(stop_words='english')
    
    jd_texts = jobs_df['processed_desc'].tolist()
    resume_texts = resumes_df['processed_resume'].tolist()
    
    # Combined vocabulary space
    all_texts = resume_texts + jd_texts
    tfidf_all = vectorizer.fit_transform(all_texts)
    
    num_resumes = len(resume_texts)
    resume_vecs = tfidf_all[:num_resumes]
    jd_vecs = tfidf_all[num_resumes:]
    
    similarity_matrix = cosine_similarity(resume_vecs, jd_vecs)
    
    sim_df = pd.DataFrame(
        similarity_matrix,
        index=[f"{name} ({role[:12]}..)" for name, role in zip(resumes_df['Candidate_Name'], resumes_df['Target_Role'])],
        columns=[f"JD: {title[:15]}.." for title in jobs_df['Title']]
    )
    
    print("\n[Cosine Similarity Matrix (% Alignment)]:")
    print((sim_df * 100).round(2).to_string())
    
    return sim_df, similarity_matrix


# ======================================================================================
# 6. AUTOMATED VISUALIZATION GENERATION (eda_plots/)
# ======================================================================================
def generate_visualizations(skills_df, jobs_df, resumes_df, sim_df, feature_names, mean_tfidf):
    print("\n" + "=" * 70)
    print(" 6. EXPORTING EDA VISUALIZATIONS TO 'eda_plots/'")
    print("=" * 70)
    
    try:
        import matplotlib
        matplotlib.use('Agg') # Headless backend for server/script generation
        import matplotlib.pyplot as plt
        import seaborn as sns
    except ImportError:
        print("[!] Matplotlib/Seaborn not installed. Skipping plot generation.")
        return

    # Palette definition matching Obsidian Dark System
    bg_color = '#0B0D0C'
    card_color = '#141815'
    text_color = '#F4F1E8'
    accent_lime = '#C8FF3D'
    accent_muted = '#4E5A4B'

    plt.rcParams.update({
        'figure.facecolor': bg_color,
        'axes.facecolor': card_color,
        'axes.edgecolor': '#2B332E',
        'axes.labelcolor': text_color,
        'xtick.color': text_color,
        'ytick.color': text_color,
        'text.color': text_color,
        'font.sans-serif': 'sans-serif'
    })

    # Plot 1: Skills by Category
    fig, ax = plt.subplots(figsize=(10, 5))
    cat_counts = skills_df['Category'].value_counts()
    bars = ax.barh(cat_counts.index, cat_counts.values, color=accent_lime, edgecolor='#2B332E')
    ax.set_title("Skills Taxonomy Distribution by Domain", fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Number of Categorized Skills")
    for bar in bars:
        ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2, f"{int(bar.get_width())}", 
                va='center', color=text_color, fontweight='bold')
    plt.tight_layout()
    plot1_path = os.path.join(PLOTS_DIR, '01_skills_by_category.png')
    plt.savefig(plot1_path, dpi=200)
    plt.close()
    print(f"[✓] Saved Plot 1: {plot1_path}")

    # Plot 2: Technical vs Soft Skills
    fig, ax = plt.subplots(figsize=(6, 6))
    type_counts = skills_df['Skill_Type'].value_counts()
    colors = [accent_lime, '#FFAE33']
    wedges, texts, autotexts = ax.pie(
        type_counts.values, 
        labels=type_counts.index, 
        autopct='%1.1f%%', 
        colors=colors,
        startangle=140,
        wedgeprops=dict(width=0.45, edgecolor=bg_color, linewidth=2)
    )
    for text in texts + autotexts:
        text.set_color(text_color)
        text.set_fontweight('bold')
    ax.set_title("Skill Type Composition (Technical vs. Soft)", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plot2_path = os.path.join(PLOTS_DIR, '02_skill_type_distribution.png')
    plt.savefig(plot2_path, dpi=200)
    plt.close()
    print(f"[✓] Saved Plot 2: {plot2_path}")

    # Plot 3: Job Description Token Statistics
    fig, ax = plt.subplots(figsize=(11, 5))
    x = np.arange(len(jobs_df))
    width = 0.35
    ax.bar(x - width/2, jobs_df['raw_word_count'], width, label='Raw Word Count', color='#4A5568')
    ax.bar(x + width/2, jobs_df['clean_word_count'], width, label='Preprocessed Tokens', color=accent_lime)
    ax.set_xticks(x)
    ax.set_xticklabels([t[:16] + '..' for t in jobs_df['Title']], rotation=15, ha='right')
    ax.set_ylabel("Token Volume")
    ax.set_title("Job Description Token Volumes: Raw vs. Normalized", fontsize=13, fontweight='bold', pad=15)
    ax.legend(facecolor=card_color, edgecolor='#2B332E')
    plt.tight_layout()
    plot3_path = os.path.join(PLOTS_DIR, '03_jd_word_counts.png')
    plt.savefig(plot3_path, dpi=200)
    plt.close()
    print(f"[✓] Saved Plot 3: {plot3_path}")

    # Plot 4: Cosine Similarity Heatmap
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.heatmap(
        sim_df * 100, 
        annot=True, 
        fmt=".1f", 
        cmap='viridis', 
        cbar_kws={'label': 'Match Percentage (%)'}, 
        ax=ax,
        linewidths=0.5,
        linecolor='#2B332E'
    )
    ax.set_title("Cross-Document Semantic Cosine Similarity Matrix", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plot4_path = os.path.join(PLOTS_DIR, '04_cosine_similarity_heatmap.png')
    plt.savefig(plot4_path, dpi=200)
    plt.close()
    print(f"[✓] Saved Plot 4: {plot4_path}")

    # Plot 5: Top TF-IDF Features
    fig, ax = plt.subplots(figsize=(10, 5))
    top_indices = mean_tfidf.argsort()[::-1][:12]
    top_names = [feature_names[i] for i in top_indices]
    top_weights = [mean_tfidf[i] for i in top_indices]
    bars = ax.bar(top_names, top_weights, color=accent_lime, edgecolor='#2B332E')
    ax.set_xticklabels(top_names, rotation=35, ha='right')
    ax.set_ylabel("Mean TF-IDF Weight")
    ax.set_title("Top Salient Keywords by TF-IDF Feature Importance", fontsize=13, fontweight='bold', pad=15)
    plt.tight_layout()
    plot5_path = os.path.join(PLOTS_DIR, '05_top_keywords_tfidf.png')
    plt.savefig(plot5_path, dpi=200)
    plt.close()
    print(f"[✓] Saved Plot 5: {plot5_path}")


# ======================================================================================
# MAIN EXECUTION DISPATCHER
# ======================================================================================
def main():
    print("""
    ╔══════════════════════════════════════════════════════════════════════╗
    ║       OBSIDIAN AI ATS RESUME SCREENING & JOB MATCHING SYSTEM         ║
    ║       NLP Preprocessing Pipeline & Exploratory Data Analysis (EDA)    ║
    ╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # 1. Load Data
    skills_df, jobs_df, resumes_df = load_datasets()
    
    # 2. Preprocessing
    preprocessor = NLPPreprocessor()
    sample_text = jobs_df.iloc[0]['Description']
    demonstrate_preprocessing(preprocessor, sample_text)
    
    # 3. EDA
    jobs_df, resumes_df = perform_eda(skills_df, jobs_df, resumes_df, preprocessor)
    
    # 4. Feature Extraction & TF-IDF
    vectorizer, feature_names, mean_tfidf = extract_ngram_features(jobs_df, resumes_df)
    
    # 5. Cosine Similarity Matrix
    sim_df, sim_matrix = compute_similarity_matrix(jobs_df, resumes_df)
    
    # 6. Export Visualizations
    generate_visualizations(skills_df, jobs_df, resumes_df, sim_df, feature_names, mean_tfidf)
    
    print("\n" + "=" * 70)
    print(" [✓] PREPROCESSING & EDA PIPELINE EXECUTION COMPLETED")
    print("=" * 70)
    print(f"All generated charts and matrices are saved in: {PLOTS_DIR}\n")


if __name__ == '__main__':
    main()
