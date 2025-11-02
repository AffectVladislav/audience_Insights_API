-- Создание таблицы с учетом структуры CSV
CREATE TABLE IF NOT EXISTS respondent_data (
    row_num INTEGER,        -- первый столбец с номерами строк
    date INTEGER NOT NULL,
    respondent VARCHAR(50) NOT NULL,
    sex INTEGER NOT NULL,
    age INTEGER NOT NULL,
    weight DECIMAL(10, 6) NOT NULL
);

-- Создание индексов для производительности
CREATE INDEX IF NOT EXISTS idx_respondent_data_respondent ON respondent_data(respondent);
CREATE INDEX IF NOT EXISTS idx_respondent_data_sex_age ON respondent_data(sex, age);
CREATE INDEX IF NOT EXISTS idx_respondent_data_age ON respondent_data(age);

-- Загрузка данных с учетом ВСЕХ столбцов из CSV
COPY respondent_data(row_num, date, respondent, sex, age, weight)
FROM '/tmp/data.csv'
DELIMITER ';'
CSV HEADER;

-- Проверяем что данные загрузились
SELECT COUNT(*) as total_rows FROM respondent_data;