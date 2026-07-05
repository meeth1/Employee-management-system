# Employee Management System - SQL Documentation

## Overview

This project uses a MySQL database to store employee records. The database is designed to demonstrate basic SQL operations and integrates with a Python Flask application that allows users to view and add employee information through a web interface.

---

# Database Name

```sql
employees
```

---

# Table Structure

Table Name:

```sql
employee
```

### Columns

| Column Name | Data Type | Description |
|------------|-----------|-------------|
| employee_id | INT | Unique employee ID (Primary Key) |
| name | VARCHAR(100) | Employee name |
| location | VARCHAR(100) | Employee's work location |
| salary | DECIMAL(10,2) | Employee salary |
| job_title | VARCHAR(100) | Employee job title |

---

# SQL Commands

## Create Database

```sql
CREATE DATABASE employees;
```

---

## Select Database

```sql
USE employees;
```

---

## Create Table

```sql
CREATE TABLE employee (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    location VARCHAR(100),
    salary DECIMAL(10,2),
    job_title VARCHAR(100)
);
```

### Explanation

- `AUTO_INCREMENT` automatically generates a unique employee ID.
- `PRIMARY KEY` ensures every employee has a unique identifier.
- `VARCHAR(100)` allows text up to 100 characters.
- `DECIMAL(10,2)` stores salary values with two decimal places.

---

## Insert Sample Data

```sql
INSERT INTO employee(name, location, salary, job_title)
VALUES
("Alice","New York",65000,"Software Engineer"),
("Bob","London",72000,"Manager"),
("Charlie","Bangalore",58000,"Analyst");
```

---

## Display All Employees

```sql
SELECT * FROM employee;
```

Example Output

| employee_id | name | location | salary | job_title |
|-------------|------|----------|---------|---------------------|
| 1 | Alice | New York | 65000.00 | Software Engineer |
| 2 | Bob | London | 72000.00 | Manager |
| 3 | Charlie | Bangalore | 58000.00 | Analyst |

---

# How AUTO_INCREMENT Works

The `employee_id` column is generated automatically by MySQL.

For example:

```sql
INSERT INTO employee(name, location, salary, job_title)
VALUES
("Emma","Tokyo",91000,"Data Scientist");
```

Results in:

| employee_id | name | location | salary | job_title |
|-------------|------|----------|---------|---------------------|
| 4 | Emma | Tokyo | 91000.00 | Data Scientist |

Notice that the employee ID does not need to be entered manually.

---

# CRUD Operations Used

The project demonstrates the following SQL operations:

### Create

Adds a new employee.

```sql
INSERT INTO employee(name, location, salary, job_title)
VALUES (%s, %s, %s, %s);
```

---

### Read

Retrieves all employee records.

```sql
SELECT * FROM employee;
```

---

### Update

(Not implemented in this version)

Example:

```sql
UPDATE employee
SET salary = 70000
WHERE employee_id = 1;
```

---

### Delete

(Not implemented in this version)

Example:

```sql
DELETE FROM employee
WHERE employee_id = 1;
```

---

# Input Validation

To maintain data integrity, validation is performed before data is inserted into the database.

## Client-side Validation

Implemented using HTML form attributes such as:

- `required`
- `maxlength`
- `type="number"`

These prevent many invalid inputs before the form is submitted.

## Server-side Validation

Implemented in Python using Flask.

The application checks:

- Name length
- Location length
- Job title length
- Salary is numeric
- Salary is non-negative

Database operations are enclosed within a `try-except` block to handle unexpected database errors gracefully.

---

# Technologies Used

- MySQL 8.x
- MySQL Workbench
- Python 3.x
- Flask
- mysql-connector-python
- HTML5
- Jinja2 Templates

---

# Running the SQL

1. Open MySQL Workbench.
2. Execute:

```sql
CREATE DATABASE employees;
```

3. Select the database.

```sql
USE employees;
```

4. Create the table.

5. Insert the sample records.

6. Verify the setup.

```sql
SELECT * FROM employee;
```

The table should now contain the sample employee data and be ready to connect to the Flask application.

---

# Notes

This database schema is intentionally simple for educational purposes and demonstrates the core concepts of relational databases, SQL queries, and integration with a Flask web application. In larger applications, related information such as office locations or job titles would typically be normalized into separate tables to reduce data duplication and improve maintainability.