-- 1. View all students
SELECT * FROM students;

-- 2. Top CSE students
SELECT name, marks
FROM students
WHERE branch = 'CSE'
ORDER BY marks DESC;

-- 3. Average marks per branch
SELECT branch, ROUND(AVG(marks), 1) AS avg_marks
FROM students
GROUP BY branch;