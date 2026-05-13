/*!40101 SET NAMES utf8 */;
SET SQL_MODE='';

SET FOREIGN_KEY_CHECKS=0;

-- ✅ FIXED DATABASE NAME
CREATE DATABASE IF NOT EXISTS `online_exam`;
USE `online_exam`;

-- =========================
-- Table: exam_paper
-- =========================
DROP TABLE IF EXISTS `exam_paper`;
CREATE TABLE `exam_paper` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `a` varchar(100),
  `b` text,
  `c` text,
  `d` text,
  `e` text,
  `f` text,
  `g` text,
  `hh` text,
  `i` varchar(100),
  `exam_name` varchar(100),
  `exam_date` varchar(100),
  `username` varchar(100),
  PRIMARY KEY (`id`)
);

-- =========================
-- Table: faculty_registration
-- =========================
DROP TABLE IF EXISTS `faculty_registration`;
CREATE TABLE `faculty_registration` (
  `otp` varchar(250),
  'name' varchar(250),
  `username` varchar(250),
  `email` varchar(250),
  `department` varchar(250),
  `emp_id` varchar(250),
  `pwd` varchar(250),
  `mobile` varchar(50),
  `date` date
);

-- =========================
-- Table: finalresults
-- =========================
DROP TABLE IF EXISTS `finalresults`;
CREATE TABLE `finalresults` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` text,
  `semail` text,
  `ename` text,
  `edate` text,
  `ca` text,
  `ua` text,
  `status` varchar(100),
  `head_status` varchar(100),
  PRIMARY KEY (`id`)
);

-- =========================
-- Table: qsn_ans
-- =========================
DROP TABLE IF EXISTS `qsn_ans`;
CREATE TABLE `qsn_ans` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `qsn` varchar(100),
  `opt1` varchar(100),
  `opt2` varchar(100),
  `opt3` varchar(100),
  `opt4` varchar(100),
  `ans` varchar(100),
  `username` varchar(100),
  `subject` varchar(100),
  PRIMARY KEY (`id`)
);

-- =========================
-- Table: results
-- =========================
DROP TABLE IF EXISTS `results`;
CREATE TABLE `results` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` text,
  `sname` text,
  `semail` text,
  `ename` text,
  `edate` text,
  `ca` text,
  `ua` text,
  `status` text,
  `head_status` text,
  PRIMARY KEY (`id`)
);

-- =========================
-- Table: user_registration
-- =========================
DROP TABLE IF EXISTS `user_registration`;
CREATE TABLE `user_registration` (
  `id` int(10) NOT NULL AUTO_INCREMENT,
  `sid` int(100),
  `name` varchar(100),
  `email` varchar(100),
  `uname` varchar(100),
  `pwd` varchar(100),
  `pno` varchar(100),
  `addr` varchar(100),
  `d1` varchar(100),
  PRIMARY KEY (`id`)
);

SET FOREIGN_KEY_CHECKS=1;