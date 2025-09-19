import pandas as pd
import random

# Step 1: Define ~200 symptoms
symptoms = [
    "fever", "chills", "cough", "sore_throat", "runny_nose", "shortness_of_breath", "chest_pain", "fatigue",
    "headache", "dizziness", "nausea", "vomiting", "diarrhea", "loss_of_appetite", "weight_loss", "weight_gain",
    "muscle_aches", "joint_pain", "swelling", "rash", "itching", "skin_discoloration", "night_sweats", "sleep_disturbance",
    "increased_thirst", "frequent_urination", "blurred_vision", "loss_of_smell", "loss_of_taste", "confusion",
    "sweating", "abdominal_pain", "bloating", "constipation", "back_pain", "neck_pain", "eye_pain", "ear_pain",
    "hearing_loss", "nosebleed", "bleeding_gums", "bruising_easily", "palpitations", "fast_heartbeat", "slow_heartbeat",
    "swollen_lymph_nodes", "difficulty_swallowing", "hoarseness", "persistent_cough", "dry_cough", "productive_cough",
    "blood_in_cough", "wheezing", "chest_tightness", "painful_urination", "urinary_frequency", "urinary_urgency",
    "blood_in_urine", "pelvic_pain", "abnormal_vaginal_discharge", "menstrual_irregularities", "erectile_dysfunction",
    "hair_loss", "skin_lesions", "oral_ulcers", "indigestion", "reflux", "joint_stiffness", "tremors", "muscle_weakness",
    "seizures", "memory_loss", "depression", "anxiety", "panic_attacks", "numbness", "tingling", "leg_swelling", "pallor",
    "jaundice", "dry_skin", "excessive_sweating", "persistent_symptom", "loss_of_balance", "speech_difficulty",
    "vision_loss", "hearing_changes", "difficulty_concentrating", "hallucinations", "agitation", "irritability",
    "sensitivity_to_light", "sensitivity_to_sound", "difficulty_walking", "paralysis", "stiff_neck", "rapid_breathing",
    "slow_breathing", "blood_in_stool", "dark_urine", "yellow_skin", "swollen_abdomen", "lump", "difficulty_sleeping",
    "weak_pulse", "rapid_weight_loss", "frequent_infections", "unexplained_bleeding", "frequent_fractures",
    "swelling_of_face", "abdominal_swelling", "difficulty_breathing", "cramps", "difficulty_focusing",
    "difficulty_speaking", "numb_face", "slurred_speech", "shaking", "choking", "swallowing_pain"
]

# Step 2: Define ~200 real diseases (mixture common + rare)
diseases = [
    "Influenza", "Common Cold", "COVID-19", "Tuberculosis", "Pneumonia", "Asthma", "Diabetes", "Hypertension",
    "Migraine", "Malaria", "Dengue", "Typhoid", "Hepatitis A", "Hepatitis B", "Hepatitis C", "Chickenpox",
    "Measles", "Mumps", "Rubella", "Whooping Cough", "Bronchitis", "COPD", "Coronary Artery Disease", "Stroke",
    "Epilepsy", "Parkinson's Disease", "Alzheimer's Disease", "Multiple Sclerosis", "Lupus", "Rheumatoid Arthritis",
    "Osteoarthritis", "Psoriasis", "Celiac Disease", "Crohn's Disease", "Ulcerative Colitis", "GERD", "Peptic Ulcer",
    "Irritable Bowel Syndrome", "Kidney Stones", "Chronic Kidney Disease", "Liver Cirrhosis", "Fatty Liver Disease",
    "Gout", "Anemia", "Leukemia", "Lymphoma", "Breast Cancer", "Lung Cancer", "Prostate Cancer", "Colon Cancer",
    "Cervical Cancer", "Ovarian Cancer", "Skin Cancer", "Pancreatic Cancer", "Brain Tumor", "Thyroid Cancer",
    "Endometriosis", "Polycystic Ovary Syndrome", "Erectile Dysfunction", "Glaucoma", "Cataract", "Conjunctivitis",
    "Sinusitis", "Tonsillitis", "Otitis Media", "Ear Infection", "Appendicitis", "Gallstones", "Pancreatitis",
    "Sepsis", "HIV/AIDS", "Rabies", "Tetanus", "Polio", "Huntington's Disease", "ALS", "Marfan Syndrome",
    "Sickle Cell Anemia", "Hemophilia", "Wilson's Disease", "Addison's Disease", "Cushing's Syndrome",
    "Hypothyroidism", "Hyperthyroidism", "Goiter", "Obesity", "Depression", "Anxiety Disorder", "Bipolar Disorder",
    "Schizophrenia", "PTSD", "OCD", "Panic Disorder", "Insomnia", "Sleep Apnea", "Chronic Fatigue Syndrome",
    "Fibromyalgia", "Lyme Disease", "Chikungunya", "Zika Virus", "Ebola", "Plague", "Leprosy", "Cholera",
    "Syphilis", "Gonorrhea", "Chlamydia", "Trichomoniasis", "Herpes", "HPV", "Shingles", "Mononucleosis",
    "Diphtheria", "Scarlet Fever", "Meningitis", "Encephalitis", "Hand Foot Mouth Disease", "Norovirus",
    "Rotavirus", "Giardiasis", "Amoebiasis", "Toxoplasmosis", "Ringworm", "Athlete's Foot", "Candidiasis",
    "Scabies", "Lice Infestation", "Bedbug Infestation", "Malnutrition", "Vitamin D Deficiency",
    "Vitamin B12 Deficiency", "Iron Deficiency", "Rickets", "Osteoporosis", "Astigmatism", "Myopia",
    "Hyperopia", "Strabismus", "Vertigo", "Heat Stroke", "Hypothermia", "Dehydration", "Sunburn",
    "Frostbite", "Snake Bite", "Dog Bite", "Allergic Rhinitis", "Food Allergy", "Drug Allergy",
    "Anaphylaxis", "Eczema", "Atopic Dermatitis", "Urticaria", "Contact Dermatitis", "Acne", "Rosacea",
    "Melanoma", "Vitiligo", "Alopecia", "Hair Loss Disorder", "Pernicious Anemia", "Thalassemia",
    "Tubal Infertility", "Male Infertility", "Premature Ejaculation", "Chronic Sinusitis", "Asthmatic Bronchitis",
    "Endocarditis", "Myocarditis", "Pericarditis", "Arrhythmia", "Heart Failure", "Peripheral Artery Disease",
    "Varicose Veins", "Deep Vein Thrombosis", "Pulmonary Embolism", "Hypertrophic Cardiomyopathy",
    "Dilated Cardiomyopathy", "Mitral Valve Prolapse", "Aortic Stenosis"
]

# Step 3: Generate synthetic dataset (100,000 rows)
rows = []
for _ in range(100000):
    disease = random.choice(diseases)
    row = {"Disease": disease}
    for symptom in symptoms:
        row[symptom] = random.choice(["Yes", "No"])
    rows.append(row)

# Convert to DataFrame
df = pd.DataFrame(rows)

# Save to CSV
df.to_csv('data.csv', index=False)

#import ace_tools as tools; tools.display_dataframe_to_user("Disease-Symptom Dataset (100k rows)", df.head(20))
