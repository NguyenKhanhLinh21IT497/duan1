-- phpMyAdmin SQL Dump
-- version 5.1.1
-- https://www.phpmyadmin.net/
--
-- Máy chủ: 127.0.0.1
-- Thời gian đã tạo: Th5 03, 2024 lúc 03:16 AM
-- Phiên bản máy phục vụ: 10.4.22-MariaDB
-- Phiên bản PHP: 7.4.27

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Cơ sở dữ liệu: `face_recognition`
--

-- --------------------------------------------------------

--
-- Cấu trúc bảng cho bảng `student`
--

CREATE TABLE `student` (
  `dep` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `cource` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `year` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `semester` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `student_id` int(50) NOT NULL,
  `name` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `division` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `roll` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `gender` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `dob` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(10) COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `teacher` varchar(50) COLLATE utf8mb4_unicode_ci NOT NULL,
  `photo` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Đang đổ dữ liệu cho bảng `student`
--

INSERT INTO `student` (`dep`, `cource`, `year`, `semester`, `student_id`, `name`, `division`, `roll`, `gender`, `dob`, `email`, `phone`, `address`, `teacher`, `photo`) VALUES
('Computer', 'SE', '2020-2021', 'Semester-1', 4, 'rdgr', 'B', 'dfgtrhtrs', 'Female', 'gtrg', 'grg', 'hbtg', 'rgrg', 'htrhr', ''),
('Computer', 'SE', '2023-2024', 'Semester-2', 21, 'Nguyen Thanh Hien', 'B', '123', 'Female', '12/12/2012', 'hienntt.2it@vku.udn.vn', '918273645', 'Ha Tinh', 'Blackpink', ''),
('Computer', 'SE', '2023-2024', 'Semester-2', 447, 'Le Thu Thao', 'C', '123456', 'Female', '11/1/2011', 'thaolt@vku.udn.vn', '182739657', 'Ha Noi', 'Blackpin', 'yes'),
('IT', 'SE', '2021-2022', 'Semester-1', 465, 'r4sfsfs', '23', '23', 'Female', '13/12/2003', '2423fsfsb@gmail.com', '1323254', 'ha noi', 'dvfd', ''),
('IT', 'SE', '2023-2024', 'Semester-2', 2153, 'thhien', '21se4', '41', 'Male', '12/12/122', 'hien@gmail.com', '5342', 'ha tinh', 'green', ''),
('Computer', 'FE', '2022-2023', 'Semester-2', 3543, 'Hein', 'B', '12345', 'Female', '12/12/2000', 'ghtheb@gmai.com', '012983743', 'ha giang', 'blackpi', 'yes');

--
-- Chỉ mục cho các bảng đã đổ
--

--
-- Chỉ mục cho bảng `student`
--
ALTER TABLE `student`
  ADD PRIMARY KEY (`student_id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
