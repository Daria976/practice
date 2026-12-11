PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS clients (
    client_id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    contact_person TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    segment TEXT CHECK (segment IN ('B2B', 'B2C', 'Enterprise', 'Startup')) NOT NULL
);

CREATE TABLE IF NOT EXISTS services (
    service_id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    base_hours REAL NOT NULL CHECK (base_hours > 0),
    hourly_rate REAL NOT NULL CHECK (hourly_rate > 0),
    complexity_coef REAL NOT NULL DEFAULT 1.0 CHECK (complexity_coef >= 1.0)
);

CREATE TABLE IF NOT EXISTS designers (
    designer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    grade TEXT CHECK (grade IN ('Junior', 'Middle', 'Senior', 'Art Director')) NOT NULL,
    specialization TEXT NOT NULL,
    max_capacity_hrs REAL NOT NULL DEFAULT 160.0,
    hourly_cost REAL NOT NULL CHECK (hourly_cost > 0)
);

CREATE TABLE IF NOT EXISTS projects (
    project_id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INTEGER NOT NULL,
    service_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    deadline DATE NOT NULL,
    budget REAL NOT NULL CHECK (budget >= 0),
    status TEXT CHECK (status IN ('NEW', 'IN_PROGRESS', 'REVIEW', 'COMPLETED', 'CANCELLED')) NOT NULL,
    FOREIGN KEY (client_id) REFERENCES clients(client_id) ON DELETE RESTRICT,
    FOREIGN KEY (service_id) REFERENCES services(service_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    designer_id INTEGER NOT NULL,
    stage_name TEXT NOT NULL,
    planned_hours REAL NOT NULL CHECK (planned_hours > 0),
    actual_hours REAL DEFAULT 0.0 CHECK (actual_hours >= 0),
    revision_count INTEGER DEFAULT 0 CHECK (revision_count >= 0),
    FOREIGN KEY (project_id) REFERENCES projects(project_id) ON DELETE CASCADE,
    FOREIGN KEY (designer_id) REFERENCES designers(designer_id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS asset_files (
    asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_id INTEGER NOT NULL,
    version_num TEXT NOT NULL,
    file_format TEXT CHECK (file_format IN ('FIG', 'AI', 'PSD', 'PDF', 'SVG', 'PNG')) NOT NULL,
    storage_url TEXT NOT NULL,
    uploaded_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (task_id) REFERENCES tasks(task_id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status);
CREATE INDEX IF NOT EXISTS idx_tasks_designer ON tasks(designer_id);

INSERT INTO clients (company_name, contact_person, email, segment) VALUES
('ООО «ТехноСфера»', 'Кравцов Д.И.', 'kravtsov@technosphera.ru', 'B2B'),
('АО «ФинПлатформа»', 'Белова Е.С.', 'belova@finplat.ru', 'Enterprise'),
('ООО «ЭкоФуд»', 'Громов А.Н.', 'gromov@ecofood.ru', 'B2C');

INSERT INTO services (code, name, base_hours, hourly_rate, complexity_coef) VALUES
('branding', 'Разработка фирменного стиля и брендбука', 40.0, 3200.0, 1.25),
('ui_ux', 'Проектирование UI/UX веб-сервиса', 60.0, 3800.0, 1.40),
('packaging', 'Дизайн потребительской упаковки', 35.0, 3000.0, 1.15);

INSERT INTO designers (full_name, grade, specialization, max_capacity_hrs, hourly_cost) VALUES
('Соколова Анна Викторовна', 'Senior', 'branding', 160.0, 1800.0),
('Морозов Игорь Сергеевич', 'Middle', 'branding', 160.0, 1300.0),
('Лебедева Мария Константиновна', 'Senior', 'ui_ux', 160.0, 2100.0),
('Волков Дмитрий Андреевич', 'Middle', 'packaging', 140.0, 1250.0);

INSERT INTO projects (client_id, service_id, title, deadline, budget, status) VALUES
(1, 1, 'Ребрендинг и гайдлайн ТехноСфера', '2026-10-30', 236800.0, 'IN_PROGRESS'),
(2, 2, 'Дизайн-система личного кабинета', '2026-11-15', 456000.0, 'REVIEW'),
(3, 3, 'Линейка упаковки органических снеков', '2026-10-20', 130410.0, 'COMPLETED');

INSERT INTO tasks (project_id, designer_id, stage_name, planned_hours, actual_hours, revision_count) VALUES
(1, 2, 'Концепция логотипа и цветовой палитры', 34.0, 32.0, 1),
(1, 2, 'Вёрстка брендбука (30 полос)', 40.0, 38.5, 0),
(2, 3, 'Интерактивный прототип и UI-кит', 96.0, 102.0, 2),
(3, 4, 'Развёртка упаковки и допечатная подготовка', 43.47, 41.0, 1);

INSERT INTO asset_files (task_id, version_num, file_format, storage_url) VALUES
(1, 'v1.2', 'AI', 's3://studio-assets/prj101/logo_concepts_v1.2.ai'),
(2, 'v1.0', 'PDF', 's3://studio-assets/prj101/brandbook_final.pdf'),
(3, 'v2.1', 'FIG', 'https://figma.com/file/finplatform-ui-kit-v21'),
(4, 'v1.0', 'PDF', 's3://studio-assets/prj103/ecofood_prepress.pdf');