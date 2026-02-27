CREATE DATABASE cv;
USE cv;

CREATE TABLE personal_details(pid int primary_key AUTO_INCREMENT, phone_number int not null, full_name varchar(50) not null, email varchar(50 not null);
CREATE TABLE education(pid int primary_key AUTO_INCREMENT, degree varchar(100) not null, school/university varchar(100) not null, year date not null);
CREATE TABLE working_experience(pid int primary_key AUTO_INCREMENT, company_name varchar(100) not null, post varchar(50) not null, years_experience int not null);
CREATE TABLE employ_post(pid int not null, post varchar(50) not null);
