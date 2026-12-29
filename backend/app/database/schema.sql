CREATE DATABASE IF NOT EXISTS intellihire_db;

USE intellihire_db;


CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(255) NOT NULL UNIQUE,

    password_hash VARCHAR(255) NOT NULL,

    role ENUM('admin', 'recruiter') NOT NULL DEFAULT 'recruiter',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP
);



CREATE TABLE IF NOT EXISTS jobs (
    id INT AUTO_INCREMENT PRIMARY KEY,

    user_id INT NOT NULL,

    title VARCHAR(150) NOT NULL,

    department VARCHAR(100),

    description TEXT NOT NULL,

    required_skills TEXT,

    experience_required DECIMAL(4,1) DEFAULT 0,

    location VARCHAR(150),

    employment_type VARCHAR(50),

    status ENUM('open', 'closed', 'draft') DEFAULT 'draft',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_jobs_user
    FOREIGN KEY (user_id) REFERENCES users(id)
    ON DELETE RESTRICT,

    INDEX idx_jobs_user_id (user_id),

    INDEX idx_jobs_status (status)
);



CREATE TABLE IF NOT EXISTS candidates (
    id INT AUTO_INCREMENT PRIMARY KEY,

    full_name VARCHAR(150) NOT NULL,

    email VARCHAR(255),

    phone VARCHAR(30),

    resume_path VARCHAR(500),

    resume_text LONGTEXT,

    extracted_skills TEXT,

    total_experience DECIMAL(4,1),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    INDEX idx_candidates_email (email)
);



CREATE TABLE IF NOT EXISTS applications (
    id INT AUTO_INCREMENT PRIMARY KEY,

    candidate_id INT NOT NULL,

    job_id INT NOT NULL,

    status ENUM(
        'applied',
        'under_review',
        'shortlisted',
        'rejected',
        'interview',
        'hired'
    ) DEFAULT 'applied',

    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP,

    CONSTRAINT fk_applications_candidate
        FOREIGN KEY (candidate_id)
        REFERENCES candidates(id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_applications_job
        FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE RESTRICT,

    CONSTRAINT unique_candidate_job
        UNIQUE (candidate_id, job_id),

    INDEX idx_applications_job_id (job_id),

    INDEX idx_applications_status (status)
);


CREATE TABLE IF NOT EXISTS match_results (
    id INT AUTO_INCREMENT PRIMARY KEY,

    application_id INT NOT NULL,

    similarity_score DECIMAL(6,3) NOT NULL,

    matched_skills JSON,

    missing_skills JSON,

    model_name VARCHAR(100),

    model_version VARCHAR(50),

    evaluated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_match_application
        FOREIGN KEY (application_id)
        REFERENCES applications(id)
        ON DELETE RESTRICT,

    INDEX idx_match_application_id (application_id)
);


CREATE TABLE IF NOT EXISTS audit_logs (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    
    user_id INT,

    action VARCHAR(100) NOT NULL,

    entity_type VARCHAR(100),

    entity_id INT,

    details JSON,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_audit_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE SET NULL,

    INDEX idx_audit_user_id (user_id),

    INDEX idx_audit_created_at (created_at)
);