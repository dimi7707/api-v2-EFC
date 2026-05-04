-- 1. USERS (Auth)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    password_hash VARCHAR NOT NULL,
    is_approved BOOLEAN DEFAULT FALSE,
    
    current_cohort_id INT DEFAULT 1,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- 2. WORDBANK (Banco global de palabras)
CREATE TABLE wordbank (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    english_word VARCHAR(100) UNIQUE NOT NULL,
    spanish_translations JSONB NOT NULL, -- ["traducción1", "traducción2"]
    note VARCHAR(500),
    audio_url TEXT,
    audio_generated_at TIMESTAMP,
    
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_wordbank_english ON wordbank(english_word);

-- 3. USERWORD (Vinculación: qué palabras tiene cada usuario)
CREATE TABLE userword (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    wordbank_id UUID REFERENCES wordbank(id) ON DELETE CASCADE,
    
    cohort_id INT NOT NULL,
    status VARCHAR DEFAULT 'new', -- 'new', 'learning', 'reinforcing', 'mastered'
    
    learning_session_completed BOOLEAN DEFAULT FALSE,
    reinforcement_session_completed BOOLEAN DEFAULT FALSE,
    
    last_reviewed_at TIMESTAMP,
    accuracy FLOAT, -- Promedio de aciertos (0-100)
    attempts INT DEFAULT 0,
    correct_answers INT DEFAULT 0,
    
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    
    UNIQUE(user_id, wordbank_id),
    INDEX idx_user_cohort (user_id, cohort_id, status)
);

-- 4. LEARNING_SESSION (Sesiones de aprendizaje)
CREATE TABLE learning_session (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    cohort_id INT NOT NULL,
    session_type VARCHAR NOT NULL, -- 'learning', 'reinforcement', 'mastery'
    
    completed_at TIMESTAMP,
    accuracy FLOAT,
    xp_earned INT DEFAULT 0,
    
    created_at TIMESTAMP DEFAULT NOW()
);

-- 5. ACTIVITY (Actividades dentro de sesiones)
CREATE TABLE activity (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES learning_session(id) ON DELETE CASCADE,
    wordbank_id UUID REFERENCES wordbank(id) ON DELETE CASCADE,
    
    type VARCHAR NOT NULL, -- 'word-arsenal', 'flashcards', 'fill-in-blank', 'multiple-choice', 'listen-complete', 'speaking', 'sentence-builder'
    exercise JSONB NOT NULL, -- {"sentence": "...", "answer": "...", "options": [...]}
    user_answer VARCHAR,
    is_correct BOOLEAN,
    feedback VARCHAR,
    
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW()
);

-- 6. USER_PROGRESS (Tracking general)
CREATE TABLE user_progress (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    
    total_words INT DEFAULT 0,
    current_streak INT DEFAULT 0,
    sessions_completed INT DEFAULT 0,
    total_xp INT DEFAULT 0,
    
    last_session_date DATE,
    updated_at TIMESTAMP DEFAULT NOW()
);