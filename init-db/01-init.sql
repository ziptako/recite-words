-- 背单词应用数据库初始化脚本
-- 该脚本在MySQL容器首次启动时自动执行

-- 设置数据库编码和时区
SET NAMES utf8mb4;
SET time_zone = '+00:00';
SET sql_mode = 'STRICT_TRANS_TABLES,NO_ZERO_DATE,NO_ZERO_IN_DATE,ERROR_FOR_DIVISION_BY_ZERO';

-- 使用数据库
USE recite_words_db;

-- 创建用户表
CREATE TABLE IF NOT EXISTS users (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    full_name VARCHAR(100),
    hashed_password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    is_superuser BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    last_login TIMESTAMP NULL,
    avatar_url VARCHAR(255),
    bio TEXT,
    study_streak INTEGER DEFAULT 0,
    total_words_learned INTEGER DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建单词表
CREATE TABLE IF NOT EXISTS words (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    word VARCHAR(100) NOT NULL,
    pronunciation VARCHAR(200),
    definition TEXT NOT NULL,
    chinese_meaning VARCHAR(500),
    part_of_speech VARCHAR(20),
    difficulty_level INTEGER DEFAULT 1 CHECK (difficulty_level BETWEEN 1 AND 5),
    frequency_rank INTEGER,
    example_sentence TEXT,
    example_translation TEXT,
    audio_url VARCHAR(255),
    image_url VARCHAR(255),
    tags JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    created_by CHAR(36),
    FOREIGN KEY (created_by) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建学习记录表
CREATE TABLE IF NOT EXISTS study_records (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    user_id CHAR(36) NOT NULL,
    word_id CHAR(36) NOT NULL,
    study_type ENUM('learn', 'review', 'test') NOT NULL,
    is_correct BOOLEAN NOT NULL,
    response_time INTEGER, -- 响应时间（毫秒）
    study_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    session_id CHAR(36),
    difficulty_before INTEGER,
    difficulty_after INTEGER,
    notes TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建学习进度表
CREATE TABLE IF NOT EXISTS study_progress (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    user_id CHAR(36) NOT NULL,
    word_id CHAR(36) NOT NULL,
    mastery_level INTEGER DEFAULT 0 CHECK (mastery_level BETWEEN 0 AND 5),
    correct_count INTEGER DEFAULT 0,
    incorrect_count INTEGER DEFAULT 0,
    last_studied TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    next_review TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    study_interval INTEGER DEFAULT 1, -- 复习间隔（天）
    ease_factor DECIMAL(3,2) DEFAULT 2.50, -- 记忆曲线因子
    is_mastered BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    UNIQUE KEY unique_user_word (user_id, word_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建学习会话表
CREATE TABLE IF NOT EXISTS study_sessions (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    user_id CHAR(36) NOT NULL,
    session_type ENUM('daily', 'review', 'test', 'custom') NOT NULL,
    start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP NULL,
    total_words INTEGER DEFAULT 0,
    correct_answers INTEGER DEFAULT 0,
    incorrect_answers INTEGER DEFAULT 0,
    accuracy_rate DECIMAL(5,2),
    duration_seconds INTEGER,
    is_completed BOOLEAN DEFAULT FALSE,
    notes TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建单词收藏表
CREATE TABLE IF NOT EXISTS word_favorites (
    id CHAR(36) PRIMARY KEY DEFAULT (UUID()),
    user_id CHAR(36) NOT NULL,
    word_id CHAR(36) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    UNIQUE KEY unique_user_word_favorite (user_id, word_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (word_id) REFERENCES words(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- 创建索引
CREATE INDEX idx_users_username ON users(username);
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_active ON users(is_active);

CREATE INDEX idx_words_word ON words(word);
CREATE INDEX idx_words_difficulty ON words(difficulty_level);
CREATE INDEX idx_words_part_of_speech ON words(part_of_speech);
CREATE INDEX idx_words_frequency ON words(frequency_rank);
CREATE INDEX idx_words_search ON words(word, definition(100));

CREATE INDEX idx_study_records_user_id ON study_records(user_id);
CREATE INDEX idx_study_records_word_id ON study_records(word_id);
CREATE INDEX idx_study_records_date ON study_records(study_date);
CREATE INDEX idx_study_records_type ON study_records(study_type);
CREATE INDEX idx_study_records_session ON study_records(session_id);

CREATE INDEX idx_study_progress_user_id ON study_progress(user_id);
CREATE INDEX idx_study_progress_word_id ON study_progress(word_id);
CREATE INDEX idx_study_progress_next_review ON study_progress(next_review);
CREATE INDEX idx_study_progress_mastery ON study_progress(mastery_level);
CREATE INDEX idx_study_progress_mastered ON study_progress(is_mastered);

CREATE INDEX idx_study_sessions_user_id ON study_sessions(user_id);
CREATE INDEX idx_study_sessions_start_time ON study_sessions(start_time);
CREATE INDEX idx_study_sessions_type ON study_sessions(session_type);

CREATE INDEX idx_word_favorites_user_id ON word_favorites(user_id);
CREATE INDEX idx_word_favorites_word_id ON word_favorites(word_id);

-- MySQL中使用ON UPDATE CURRENT_TIMESTAMP自动更新时间戳
-- 已在表定义中设置，无需额外触发器

-- 插入示例数据（可选）
INSERT IGNORE INTO words (word, pronunciation, definition, chinese_meaning, part_of_speech, difficulty_level, example_sentence, example_translation) VALUES
('hello', '/həˈloʊ/', 'A greeting used when meeting someone', '你好', 'interjection', 1, 'Hello, how are you?', '你好，你好吗？'),
('world', '/wɜːrld/', 'The earth and all the people and things on it', '世界', 'noun', 1, 'Welcome to the world!', '欢迎来到这个世界！'),
('study', '/ˈstʌdi/', 'To learn about something by reading, going to school, etc.', '学习', 'verb', 2, 'I study English every day.', '我每天学习英语。'),
('knowledge', '/ˈnɑːlɪdʒ/', 'Information and understanding about a subject', '知识', 'noun', 3, 'Knowledge is power.', '知识就是力量。'),
('perseverance', '/ˌpɜːrsəˈvɪrəns/', 'The quality of continuing to try to achieve something', '坚持不懈', 'noun', 4, 'Success requires perseverance.', '成功需要坚持不懈。');

-- 创建视图：用户学习统计
CREATE OR REPLACE VIEW user_study_stats AS
SELECT 
    u.id,
    u.username,
    u.email,
    COUNT(DISTINCT sp.word_id) as words_studied,
    COUNT(DISTINCT CASE WHEN sp.is_mastered = 1 THEN sp.word_id END) as words_mastered,
    COALESCE(AVG(CASE WHEN sr.is_correct = 1 THEN 1.0 ELSE 0.0 END), 0) as overall_accuracy,
    COUNT(DISTINCT DATE(sr.study_date)) as study_days,
    u.study_streak,
    u.total_words_learned
FROM users u
LEFT JOIN study_progress sp ON u.id = sp.user_id
LEFT JOIN study_records sr ON u.id = sr.user_id
GROUP BY u.id, u.username, u.email, u.study_streak, u.total_words_learned;

-- 创建视图：单词学习统计
CREATE OR REPLACE VIEW word_study_stats AS
SELECT 
    w.id,
    w.word,
    w.difficulty_level,
    COUNT(DISTINCT sp.user_id) as learners_count,
    COUNT(DISTINCT CASE WHEN sp.is_mastered = 1 THEN sp.user_id END) as mastered_count,
    COALESCE(AVG(CASE WHEN sr.is_correct = 1 THEN 1.0 ELSE 0.0 END), 0) as success_rate,
    COUNT(sr.id) as total_attempts
FROM words w
LEFT JOIN study_progress sp ON w.id = sp.word_id
LEFT JOIN study_records sr ON w.id = sr.word_id
GROUP BY w.id, w.word, w.difficulty_level;

-- 授予权限（MySQL中用户权限在docker-compose中配置）
-- GRANT ALL PRIVILEGES ON recite_words_db.* TO 'recite_user'@'%';

-- 输出初始化完成信息
SELECT '数据库初始化完成！' as message;
SELECT '创建了以下表：users, words, study_records, study_progress, study_sessions, word_favorites' as tables_created;
SELECT '创建了索引以优化性能' as indexes_created;
SELECT '插入了示例单词数据' as sample_data;
SELECT '创建了统计视图：user_study_stats, word_study_stats' as views_created;