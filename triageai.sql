-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 24, 2026 at 09:07 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.1.25

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `triageai`
--

-- --------------------------------------------------------

--
-- Table structure for table `doctor_actions`
--

CREATE TABLE `doctor_actions` (
  `id` int(11) NOT NULL,
  `doctor_id` int(11) NOT NULL,
  `patient_id` int(11) NOT NULL,
  `action_type` varchar(100) NOT NULL,
  `notes` text DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `doctor_patient_history`
--

CREATE TABLE `doctor_patient_history` (
  `id` int(11) NOT NULL,
  `doctor_id` int(11) NOT NULL,
  `patient_id` int(11) NOT NULL,
  `case_code` varchar(20) DEFAULT NULL,
  `case_type` varchar(20) DEFAULT NULL,
  `ai_risk_score` int(11) DEFAULT NULL,
  `outcome` varchar(50) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `doctor_patient_history`
--

INSERT INTO `doctor_patient_history` (`id`, `doctor_id`, `patient_id`, `case_code`, `case_type`, `ai_risk_score`, `outcome`, `created_at`) VALUES
(1, 4, 1, 'T001', 'CRITICAL', 90, 'DISCHARGED', '2026-02-26 10:44:15'),
(2, 4, 2, 'T002', 'CRITICAL', 95, 'DISCHARGED', '2026-02-26 10:53:32'),
(3, 4, 6, 'T006', 'CRITICAL', 95, 'DISCHARGED', '2026-02-26 15:07:12'),
(4, 7, 14, 'T014', 'CRITICAL', 100, 'DISCHARGED', '2026-02-28 13:46:28'),
(5, 7, 7, 'T007', 'CRITICAL', 100, 'DISCHARGED', '2026-02-28 13:46:35'),
(6, 7, 28, 'T028', 'CRITICAL', 100, 'DISCHARGED', '2026-03-09 20:56:12'),
(7, 4, 3, 'T003', 'CRITICAL', 90, 'DISCHARGED', '2026-03-13 11:16:36'),
(8, 4, 36, 'T036', 'CRITICAL', 100, 'DISCHARGED', '2026-03-20 21:43:05'),
(9, 4, 40, 'T040', 'CRITICAL', 100, 'DISCHARGED', '2026-03-20 21:43:10'),
(10, 4, 11, 'T011', 'NON-URGENT', 4, 'DISCHARGED', '2026-03-23 12:56:18');

-- --------------------------------------------------------

--
-- Table structure for table `hospitals`
--

CREATE TABLE `hospitals` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL,
  `location` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `hospitals`
--

INSERT INTO `hospitals` (`id`, `name`, `location`, `created_at`) VALUES
(5, 'chennai', 'chennai', '2026-02-25 13:00:25'),
(6, 'Dr. Arjun Rao Hospital', NULL, '2026-02-27 13:55:37');

-- --------------------------------------------------------

--
-- Table structure for table `notifications`
--

CREATE TABLE `notifications` (
  `id` int(11) NOT NULL,
  `sender_id` int(11) NOT NULL,
  `receiver_id` int(11) NOT NULL,
  `patient_id` int(11) DEFAULT NULL,
  `type` varchar(50) DEFAULT NULL,
  `message` varchar(500) DEFAULT NULL,
  `status` varchar(20) DEFAULT 'UNREAD',
  `action` varchar(20) DEFAULT 'PENDING',
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `notifications`
--

INSERT INTO `notifications` (`id`, `sender_id`, `receiver_id`, `patient_id`, `type`, `message`, `status`, `action`, `created_at`) VALUES
(1, 4, 5, 1, 'MEDICATION', 'Paracetamol 500mg', 'READ', 'PENDING', '2026-02-26 22:15:30'),
(2, 4, 5, 4, 'MEDICATION', 'Paracetamol 500mg', 'READ', 'PENDING', '2026-02-26 22:16:25'),
(3, 2, 7, 22, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'EXPIRED', '2026-02-27 14:49:33'),
(4, 2, 7, 22, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-02-27 14:55:21'),
(5, 4, 5, 3, 'MEDICATION', 'ca', 'READ', 'PENDING', '2026-02-27 18:42:40'),
(6, 4, 5, 4, 'MEDICATION', 'cc', 'READ', 'PENDING', '2026-02-27 19:42:00'),
(7, 4, 5, 4, 'TEST', 'CTL', 'READ', 'PENDING', '2026-02-27 19:42:12'),
(8, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'EXPIRED', '2026-02-28 12:10:32'),
(9, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'EXPIRED', '2026-02-28 12:11:12'),
(10, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 12:43:37'),
(11, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 12:44:21'),
(12, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 13:03:32'),
(13, 2, 7, 17, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 13:04:20'),
(14, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 13:04:40'),
(15, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 13:05:30'),
(16, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-02-28 13:14:43'),
(17, 2, 7, 7, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-02-28 13:40:05'),
(18, 2, 7, 14, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-02-28 13:43:25'),
(19, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:43:54'),
(20, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:02'),
(21, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:15'),
(22, 7, 2, 17, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:26'),
(23, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:32'),
(24, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:42'),
(25, 7, 2, 7, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-02-28 13:44:55'),
(26, 2, 7, 15, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-02-28 13:47:38'),
(27, 4, 5, 3, 'MEDICATION', 'zbsj', 'READ', 'PENDING', '2026-02-28 14:13:07'),
(28, 7, 5, 15, 'MEDICATION', 'gh', 'READ', 'PENDING', '2026-03-02 08:26:30'),
(29, 7, 5, 15, 'ASSESSMENT', 'update vitals asking for malli(pt Id:15)', 'READ', 'PENDING', '2026-03-02 08:37:53'),
(30, 5, 4, 3, 'VITALS_UPDATE', '🩺 Vitals Updated by Paramedic #5 | Patient: puskanth (ID: 3) | BP: 10/10 mmHg | HR: 10 bpm | Temp: 10°C | SpO₂: 10% | RR: 10 br/min', 'READ', 'PENDING', '2026-03-09 18:26:41'),
(31, 4, 5, 3, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-09 18:38:27'),
(32, 4, 5, 3, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-09 18:39:46'),
(33, 4, 5, 3, 'MEDICATION', 'abcd', 'READ', 'PENDING', '2026-03-09 18:39:51'),
(34, 7, 5, 22, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-09 18:40:44'),
(35, 5, 7, 22, 'VITALS_UPDATE', '🩺 Vitals Updated by Paramedic #5 | Patient: Vellaturi Srinivas Chowdary (ID: 22) | BP: 0/35 mmHg | HR: 88 bpm | Temp: 99°C | SpO₂: 65% | RR: 55 br/min', 'READ', 'PENDING', '2026-03-09 18:41:34'),
(36, 4, 5, 3, 'TEST', 'asdf', 'READ', 'PENDING', '2026-03-09 19:09:19'),
(37, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:18:33'),
(38, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:28:17'),
(39, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:34:49'),
(40, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-09 19:38:15'),
(41, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:40:01'),
(42, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:40:27'),
(43, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:47:07'),
(44, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:47:16'),
(45, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:47:43'),
(46, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:48:17'),
(47, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:48:25'),
(48, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:55:00'),
(49, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:55:46'),
(50, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:57:20'),
(51, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:57:52'),
(52, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 19:57:58'),
(53, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 20:01:42'),
(54, 2, 7, 27, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-09 20:06:21'),
(55, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:13:41'),
(56, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:13:57'),
(57, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:14:06'),
(58, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:14:14'),
(59, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:14:24'),
(60, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:14:49'),
(61, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:25:45'),
(62, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:25:51'),
(63, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:25:54'),
(64, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:04'),
(65, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:06'),
(66, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:08'),
(67, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:10'),
(68, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:11'),
(69, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:26:22'),
(70, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:27:32'),
(71, 7, 2, 27, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-09 20:27:35'),
(72, 2, 7, 15, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-09 20:34:54'),
(73, 2, 7, 28, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-09 20:55:40'),
(74, 4, 5, 3, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-11 13:49:35'),
(75, 6, 6, NULL, 'ESCALATION', 'All doctors are busy! 1 critical cases waiting.', 'UNREAD', 'PENDING', '2026-03-12 10:31:40'),
(76, 5, 4, 3, 'VITALS_UPDATE', '🩺 Vitals Updated by Paramedic #5 | Patient: puskanth (ID: 3) | BP: 10/10 mmHg | HR: 10 bpm | Temp: 10°C | SpO₂: 10% | RR: 10 br/min', 'READ', 'PENDING', '2026-03-12 13:30:57'),
(77, 2, 7, 32, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-13 09:17:51'),
(78, 6, 3, 37, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-13 14:38:09'),
(79, 3, 6, 37, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-13 14:38:29'),
(80, 6, 3, 37, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-13 14:41:55'),
(81, 3, 6, 37, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-13 14:42:30'),
(82, 6, 9, 37, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'EXPIRED', '2026-03-20 09:58:39'),
(83, 6, 4, 37, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-20 09:59:15'),
(84, 4, 6, 37, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-20 09:59:39'),
(85, 6, 4, 37, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-20 10:11:07'),
(86, 4, 6, 37, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-20 10:11:25'),
(87, 6, 3, 60, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-20 10:30:13'),
(88, 3, 6, 60, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-20 10:49:14'),
(89, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-20 13:54:33'),
(90, 2, 7, 33, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-20 13:58:38'),
(91, 7, 2, 33, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-20 13:58:56'),
(92, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-20 14:22:10'),
(93, 4, 5, 4, 'MEDICATION', 'paracetamol ', 'READ', 'PENDING', '2026-03-20 14:22:19'),
(94, 4, 5, 4, 'TEST', 'Blood test ', 'READ', 'PENDING', '2026-03-20 14:22:27'),
(95, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-20 21:22:48'),
(96, 4, 5, 4, 'MEDICATION', 'cm', 'READ', 'PENDING', '2026-03-20 21:22:52'),
(97, 4, 5, 4, 'TEST', 'sk', 'READ', 'PENDING', '2026-03-20 21:22:56'),
(98, 4, 5, 4, 'MEDICATION', 'paracetamol \ndolo 650', 'READ', 'PENDING', '2026-03-21 19:49:46'),
(99, 4, 5, 4, 'TEST', 'MRI', 'READ', 'PENDING', '2026-03-21 19:49:56'),
(100, 2, 7, 47, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-21 20:37:53'),
(101, 7, 2, 47, 'REJECTION', 'Doctor rejected the case assignment', 'READ', 'PENDING', '2026-03-21 20:38:02'),
(102, 4, 5, 4, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-21 21:04:30'),
(103, 2, 7, 47, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-22 14:33:37'),
(104, 4, 5, 62, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:62)', 'READ', 'PENDING', '2026-03-22 14:40:40'),
(105, 4, 5, 62, 'MEDICATION', 'sh', 'READ', 'PENDING', '2026-03-22 14:40:49'),
(106, 4, 5, 62, 'TEST', 'sh', 'READ', 'PENDING', '2026-03-22 14:40:52'),
(107, 2, 7, 71, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'ACCEPTED', '2026-03-22 14:47:22'),
(108, 4, 5, 4, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-22 14:50:47'),
(109, 4, 5, 4, 'MEDICATION', 'qw', 'READ', 'PENDING', '2026-03-22 14:51:52'),
(110, 4, 5, 4, 'TEST', 'qwe', 'READ', 'PENDING', '2026-03-22 14:51:58'),
(111, 5, 4, 4, 'VITALS_UPDATE', '🩺 Vitals Updated by Paramedic #5 | Patient: Vellaturi Srinivas Chowdary (ID: 4) | BP: 80/50 mmHg | HR: 22 bpm | Temp: 32°C | SpO₂: 99% | RR: 20 br/min', 'READ', 'PENDING', '2026-03-22 14:53:40'),
(112, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-23 10:56:11'),
(113, 4, 5, 4, 'MEDICATION', 'ab', 'READ', 'PENDING', '2026-03-23 10:57:22'),
(114, 4, 5, 4, 'TEST', 'bs', 'READ', 'PENDING', '2026-03-23 10:57:25'),
(115, 4, 5, 4, 'MEDICATION', 'cl', 'READ', 'PENDING', '2026-03-23 12:15:30'),
(116, 4, 5, 4, 'TEST', 'do', 'READ', 'PENDING', '2026-03-23 12:15:34'),
(117, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-23 12:15:35'),
(118, 4, 5, 4, 'ASSESSMENT', 'Doctor requested updated vitals', 'READ', 'PENDING', '2026-03-23 12:49:46'),
(119, 4, 5, 4, 'MEDICATION', 'asd', 'READ', 'PENDING', '2026-03-23 12:49:55'),
(120, 4, 5, 4, 'TEST', 'asd', 'READ', 'PENDING', '2026-03-23 12:50:01'),
(121, 5, 4, 4, 'VITALS_UPDATE', '🩺 Vitals Updated by Paramedic #5 | Patient: Vellaturi Srinivas Chowdary (ID: 4) | BP: 120/80 mmHg | HR: 90 bpm | Temp: 36°C | SpO₂: 92% | RR: 22 br/min', 'UNREAD', 'PENDING', '2026-03-23 12:50:35'),
(122, 4, 5, 4, 'ASSESSMENT', 'update vitals asking for Vellaturi Srinivas Chowdary(pt Id:4)', 'READ', 'PENDING', '2026-03-23 12:51:24'),
(123, 2, 7, 61, 'CASE_ASSIGNMENT', 'Admin wants to assign this case to you', 'READ', 'REJECTED', '2026-03-24 08:26:22'),
(124, 7, 2, 61, 'REJECTION', 'Doctor rejected the case assignment', 'UNREAD', 'PENDING', '2026-03-24 08:26:36');

-- --------------------------------------------------------

--
-- Table structure for table `patients`
--

CREATE TABLE `patients` (
  `id` int(11) NOT NULL,
  `full_name` varchar(255) DEFAULT NULL,
  `age` int(11) DEFAULT NULL,
  `gender` varchar(50) DEFAULT NULL,
  `phone` varchar(50) DEFAULT NULL,
  `address` text DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `chief_complaint` text DEFAULT NULL,
  `systolic` int(11) DEFAULT NULL,
  `diastolic` int(11) DEFAULT NULL,
  `heart_rate` int(11) DEFAULT NULL,
  `temperature` float DEFAULT NULL,
  `spo2` int(11) DEFAULT NULL,
  `respiratory_rate` int(11) DEFAULT NULL,
  `avpu` varchar(50) DEFAULT NULL,
  `symptoms` text DEFAULT NULL,
  `trauma_types` text DEFAULT NULL,
  `medical_conditions` text DEFAULT NULL,
  `case_type` varchar(50) DEFAULT NULL,
  `ai_risk_score` float DEFAULT NULL,
  `hospital_id` int(11) DEFAULT NULL,
  `assigned_doctor_id` int(11) DEFAULT NULL,
  `paramedic_id` int(11) NOT NULL,
  `status` varchar(20) DEFAULT 'WAITING',
  `medications` text DEFAULT NULL,
  `allergies` text DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `patients`
--

INSERT INTO `patients` (`id`, `full_name`, `age`, `gender`, `phone`, `address`, `email`, `chief_complaint`, `systolic`, `diastolic`, `heart_rate`, `temperature`, `spo2`, `respiratory_rate`, `avpu`, `symptoms`, `trauma_types`, `medical_conditions`, `case_type`, `ai_risk_score`, `hospital_id`, `assigned_doctor_id`, `paramedic_id`, `status`, `medications`, `allergies`, `created_at`) VALUES
(1, 'Vellaturi Srinivas Chowdary', 23, 'Male', '596', '', 'srinivasvellaturi611772010576561@gmail.com', NULL, 0, 0, 0, 0, 0, 0, 'Alert', '[]', '[]', '[]', 'CRITICAL', 90, 5, 4, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(2, 'dig', 23, 'Male', '2319', 'gsh', 'tic1772083119912@gmail.com', NULL, 23, 35, 99, 98, 63, 86, 'Alert', '[]', '[]', '[]', 'CRITICAL', 95, 5, 4, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(3, 'puskanth', 23, 'Other', '23988', 'dh', 'p1772083901478@gmail.com', NULL, 10, 10, 10, 10, 10, 10, 'Alert', '[]', '[]', '[]', 'CRITICAL', 90, 5, 4, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(4, 'Vellaturi Srinivas Chowdary', 0, 'Male', '9880040441', 'did', 'vellaturisrinivaschowdary0541.sse1772088919801@saveetha.com', NULL, 120, 80, 90, 36, 92, 22, 'Alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(5, 'gs', 23, 'Other', '5385', 'gh', 'hd1772090966043@gmial.com', NULL, 99, 99, 99, 99, 99, 99, 'Alert', '[]', '[]', '[]', 'NON-URGENT', 0, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(6, 'subodh', 41, 'Male', '9880040441', 'rgbv', 'ramesh1772098568617@gmail.com', NULL, 23, 23, 22, 22, 11, 22, 'Alert', '[]', '[]', '[]', 'CRITICAL', 95, 5, 4, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(7, 'sri', 65, 'Male', '0000', '', 'ramesh1772162726985@gmail.com', NULL, 90, 60, 132, 36, 82, 32, 'Pain', '[]', '[]', '[]', 'CRITICAL', 100, 5, 7, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(8, 's', 36, 'Male', '..', '', 'srinivasvellaturi611772162915747@gmail.com', NULL, 110, 70, 110, 36, 92, 26, 'Alert', '[]', '[]', '[]', 'NON-URGENT', 16, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(9, 'sr', 23, 'Male', '00', '', 'srinivasvellaturi611772163148087@gmail.com', NULL, 115, 70, 105, 39, 93, 25, 'Pain', '[]', '[]', '[]', 'NON-URGENT', 38, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(10, 'srini', 48, 'Male', '2', '', 'ramesh1772163316742@gmail.com', NULL, 95, 60, 118, 37.5, 92, 26, 'Alert', '[]', '[]', '[]', 'NON-URGENT', 1, 5, 3, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(11, 'sv', 23, 'Male', '9880040441', 'fh', 'srinivasvellaturi611772163400194@gmail.com', NULL, 105, 70, 112, 39.5, 96, 22, 'Alert', '[]', '[]', '[]', 'NON-URGENT', 4, 5, 4, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(12, 'Ramesh Kumar', 52, 'Male', '9876543210', 'Chennai, Tamil Nadu', 'ramesh.urgent1@test.com', 'Breathing difficulty', 95, 65, 115, 37.8, 93, 24, 'Alert', '[\"breathing difficulty\", \"dizziness\"]', '[]', '[]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(13, 'Test Urgent', 60, 'Male', '9999999999', 'Chennai', 'urgent.real@test.com', 'Severe breathing difficulty', 92, 60, 125, 39.5, 90, 28, 'Alert', '[\"breathing difficulty\", \"fever\"]', '[]', '[]', 'NON-URGENT', 11, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(14, 'malli sulli', 23, 'Other', '.00', '', 'mallisulli1772176491739@gmail.com', NULL, 85, 55, 148, 39.8, 78, 34, 'Pain', '[\"Shortness of Breath\", \"Chest Pain\", \"Confusion/Disorientation\", \"Trauma\", \"Trauma: Blunt Force Trauma\"]', '[]', '[\"Heart Disease\"]', 'CRITICAL', 100, 5, 7, 5, 'COMPLETED', NULL, NULL, '2026-03-04 14:11:22'),
(15, 'malli', 72, 'Male', '59', '', 'malli1772177372340@gmail.com', 'egh', 92, 60, 110, 38.5, 91, 24, 'Unresponsive', '[\"Loss of Consciousness\", \"Severe Headache\"]', '[]', '[\"Stroke History\"]', 'CRITICAL', 100, 5, 7, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(16, 'mall', 55, 'Male', '9494', '', 'mall1772177504124@gmail.com', 'gift', 96, 65, 118, 38.9, 93, 26, 'Alert', '[\"Shortness of Breath\", \"Cough\"]', '[]', '[\"COPD\"]', 'URGENT', 60, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(17, 'Ramesh Kumar', 70, 'Male', '9876543210', 'Chennai, India', 'ramesh70@test.com', NULL, 88, 54, 140, 39.5, 79, 32, 'Alert', '[\"Shortness of Breath\"]', '[\"Blunt Force Trauma\"]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(18, 'mall', 55, 'Male', '9494', '', 'mall1772177979896@gmail.com', 'gift', 96, 65, 118, 38.9, 93, 26, 'Alert', '[\"Shortness of Breath\", \"Cough\"]', '[]', '[\"COPD\"]', 'URGENT', 60, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(19, 'ghee', 88, 'Male', '555', '', 'rub1772178085500@test.com', 'vv', 99, 99, 99, 99, 99, 99, 'Verbal', '[]', '[]', '[]', 'URGENT', 60, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(20, 'srini', 23, 'Male', '569', 'vvh', 'srinivasvellaturi611772179903683@gmail.com', 'gh', 66, 39, 56, 99, 63, 36, 'Alert', '[\"Chest Pain\"]', '[]', '[\"Diabetes\"]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(21, 'sheje', 26, 'Male', '69', '', 'svsjs1772180267912@test.com', 'vbb', 56, 36, 8866, 88, 66, 6, 'Alert', '[\"Chest Pain\"]', '[]', '[\"Diabetes\"]', 'CRITICAL', 95, 5, 4, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(22, 'Vellaturi Srinivas Chowdary', 69, 'Female', '99', '', 'hhd1772183081280@test.com', 'fh', 0, 35, 88, 99, 65, 55, 'Alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 7, 5, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(23, 'sbnr', 626, 'Female', '5659', '', 'hjen1772184672283@test.com', 'th', 99, 98, 36, 80, 96, 82, 'Alert', '[]', '[]', '[]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(24, 'srini', 52, 'Male', '5959', '', 'shsd1772195963679@test.com', 'breathing difficulty', 0, 0, 0, 0, 0, 0, 'Alert', '[\"Shortness of Breath\", \"Dizziness\"]', '[]', '[]', 'URGENT', 60, 6, 7, 8, 'IN_TREATMENT', NULL, NULL, '2026-03-04 14:11:22'),
(25, 'Test Urgent', 60, 'Male', '9999999999', 'Chennai', 'urgent.real1@test.com', 'Severe breathing difficulty', 92, 60, 125, 39.5, 90, 28, 'Alert', '[\"breathing difficulty\", \"fever\"]', '[]', '[]', 'URGENT', 60, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(26, 'ctg', 60, 'Male', '8889', '', 'gs1772196768749@test.com', 'dt', 92, 60, 125, 39.5, 90, 28, 'Alert', '[\"Shortness of Breath\", \"Fever\"]', '[]', '[]', 'URGENT', 60, 6, NULL, 8, 'WAITING', NULL, NULL, '2026-03-04 14:11:22'),
(27, 'Vellaturi Srinivas Chowdary', 23, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi61@gmail.com', 'Gy', 3, 3, 3, 3, 3, 3, 'alert', '[]', 'null', '[]', 'CRITICAL', 100, 5, 7, 5, 'IN_TREATMENT', '', '', '2026-03-04 14:11:22'),
(28, 'Unknown', 0, 'other', '', 'N/A', 'patient_1773069715112@example.com', 'N/A', 0, 0, 0, 0, 0, 0, 'Alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 7, 5, 'COMPLETED', '', '', '2026-03-09 20:51:55'),
(29, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi6111@gmail.com', 'w', 0, 0, 0, 0, 0, 0, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-09 20:54:30'),
(30, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi610@gmail.com', 'as', 0, 0, 0, 0, 0, 0, 'alert', '[\"chest-pain\"]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-09 21:42:49'),
(31, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi6121@gmail.com', 'asd', 98, 88, 60, 35, 98, 22, 'alert', '[\"chest-pain\", \"sob\"]', '[]', '[]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', '', '', '2026-03-09 21:48:14'),
(32, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi161@gmail.com', 'sd', 0, 0, 0, 0, 0, 0, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 7, 5, 'IN_TREATMENT', '', '', '2026-03-09 21:49:10'),
(33, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi621@gmail.com', 'aa', 0, 0, 0, 0, 0, 0, 'alert', '[\"chest-pain\"]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-09 22:01:24'),
(34, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi631@gmail.com', 's', 0, 0, 0, 0, 0, 0, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-09 22:02:02'),
(35, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi6154@gmail.com', 'as', 0, 0, 0, 0, 0, 0, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-09 22:12:47'),
(36, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi61qw@gmail.com', 'as', 23, 35, 99, 98, 63, 86, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'COMPLETED', '', '', '2026-03-09 22:15:09'),
(37, 'Vellaturi Srinivas Chowdar', 23, 'Male', '595955888', 'sgeh', 'srinivasvellaturi0611773291696305@gmail.com', 'gddj', 1, 1, 1, 1, 1, 1, 'Alert', '[]', '[]', '[]', 'CRITICAL', 100, 6, 7, 8, 'IN_TREATMENT', NULL, NULL, '2026-03-12 10:31:40'),
(38, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi45861@gmail.com', 'q', 120, 80, 96, 36.9, 92, 22, 'alert', '[\"chest-pain\", \"sob\", \"dizziness\"]', '[]', '[]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', '', '', '2026-03-12 12:27:01'),
(39, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi610321@gmail.com', 'd', 90, 120, 68, 36, 98, 22, 'alert', '[]', '[]', '[]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', '', '', '2026-03-12 13:10:26'),
(40, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellatusri61@gmail.com', 'x', 0, 0, 0, 0, 0, 0, 'unconscious', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'COMPLETED', '', '', '2026-03-12 13:16:09'),
(41, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'sriniavasvellaturi61@gmail.com', 'a', 0, 0, 0, 0, 0, 0, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-12 13:18:54'),
(42, 'Vellaturi Srinivas Chowdary', 22, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvellaturi6021@gmail.com', 'q', 1, 1, 1, 1, 1, 1, 'alert', '[]', '[]', '[]', 'CRITICAL', 100, 5, 4, 5, 'IN_TREATMENT', '', '', '2026-03-12 13:21:25'),
(43, 'Ravi Kumar', 45, 'male', '0123456789', 'N/A', 'ravi@example.com', 'Severe abdominal pain and dizziness', 95, 65, 118, 38.5, 93, 24, 'verbal', '[\"abdominal-pain\", \"dizziness\", \"nausea\"]', '[]', '[\"Diabetes\"]', 'URGENT', 60, 5, NULL, 5, 'WAITING', 'Metformin', '', '2026-03-12 13:24:49'),
(44, 'Vellaturi Srinivas Chowdary', 41, 'Male', '9880040441', '', 'srinivasvellaturi6jb11773380741167@gmail.com', 'no symptoms', 80, 120, 92, 36, 92, 22, 'Alert', '[]', '[]', '[\"Diabetes\"]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', NULL, NULL, '2026-03-13 11:15:43'),
(45, 'Ravi Kumar', 68, 'Male', '9876543210', 'Chennai', 'ravi1@test.com', 'Severe chest pain', 85, 60, 130, 102, 88, 32, 'pain', '[\"Chest Pain\", \"Shortness of Breath\", \"Confusion\"]', '[\"Blunt Force Trauma\"]', '[\"Diabetes\", \"Heart Disease\"]', 'CRITICAL', 0, 5, 4, 5, 'IN_TREATMENT', '[]', '[\"Penicillin\"]', '2026-03-19 11:02:21'),
(46, 'Vellaturi Srinivas Chowdary', 80, 'Male', '9880040441', 'm', 'srinivasvellaturhi611773898525490@gmail.com', 'j', 95, 60, 110, 100, 92, 24, 'Verbal', '[\"Fatigue\"]', '[]', '[\"Hypertension\"]', 'NON-URGENT', 0, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-19 11:05:30'),
(47, 'Vellaturi Srinivas Chowdary', 90, 'Male', '56985698', 'cm', 'srinivasvellatuvbri611773898627751@gmail.com', 'm', 0, 0, 0, 0, 0, 0, 'Unresponsive', '[]', '[]', '[]', 'CRITICAL', 0, 5, 7, 5, 'IN_TREATMENT', '[]', '[]', '2026-03-19 11:07:12'),
(48, 'arun kumar', 30, 'Male', '9876543214', 'xh', 'srinivasvvjellaturi611773906557186@gmail.com', 'Mild Cough', 120, 80, 75, 98.5, 99, 16, 'Alert', '[\"Cough\"]', '[]', '[]', 'NON-URGENT', 88, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:19:21'),
(49, 'arun kumar', 30, 'Male', '9876543214', 'xh', 'srinivasvvjellaturi611773906789873@gmail.com', 'Mild Cough', 120, 80, 75, 98.5, 99, 16, 'Alert', '[\"Cough\"]', '[]', '[]', 'NON-URGENT', 88, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:23:14'),
(50, 'arun kumar', 30, 'Male', '9876543214', 'xh', 'srinivasvvjellaturi611773906981302@gmail.com', 'Mild Cough', 120, 80, 75, 98.5, 99, 16, 'Alert', '[\"Cough\"]', '[]', '[]', 'NON-URGENT', 88, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:26:26'),
(51, 'Vellaturi Srinivas Chowdary', 80, 'Male', '1234567890', '', 'srinivasvlellaturi611773908217525@gmail.com', 'weakness', 95, 60, 110, 100, 92, 24, 'Verbal', '[\"Fatigue\"]', '[]', '[\"Hypertension\"]', 'URGENT', 92, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:47:02'),
(52, 'dhdj', 25, 'Male', '1234567890', '', 'srinivasvdidellaturi611773908622505@gmail.com', 'mild cough', 120, 80, 72, 98.4, 99, 16, 'Alert', '[\"Cough\"]', '[]', '[]', 'NON-URGENT', 8, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:53:47'),
(53, 'crk', 55, 'Male', '1234567890', '', 'srinivasvgaellaturi611773908712229@gmail.com', 'chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 3, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:55:16'),
(54, 'nBz', 55, 'Male', '5649', '', 'srinivasvelbfxclaturi611773908936396@gmail.com', 'chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 51.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:59:00'),
(55, 'nBz', 55, 'Male', '5649', '', 'srinivasvelbfxclaturi611773908947773@gmail.com', 'chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 51.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:59:12'),
(56, 'nBz', 55, 'Male', '5649', '', 'srinivasvelbfxclaturi611773908974134@gmail.com', 'chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 51.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:59:38'),
(57, 'nBz', 55, 'Male', '5649', '', 'srinivasvelbfxclaturi611773908982430@gmail.com', 'chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 51.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 13:59:47'),
(58, 'dhdj', 55, 'Male', '5', '', 'srinivasvevnllaturi611773909739664@gmail.com', 'Chest discomfort', 140, 90, 105, 99.5, 94, 22, 'Alert', '[\"Chest Pain\", \"Dizziness\"]', '[]', '[\"Hypertension\"]', 'URGENT', 51.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 14:12:24'),
(59, 'bssn', 65, 'Female', '7989', '', 'srinivasggbvellaturi611773909844970@gmail.com', 'Breathing difficulty', 135, 85, 110, 101, 92, 26, 'Verbal', '[\"Shortness of Breath\", \"Fatigue\"]', '[]', '[\"COPD\"]', 'URGENT', 53, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 14:14:09'),
(60, 'bdd', 70, 'Male', '45464', '', 'srinivcnasvellaturi611773910003473@gmail.com', 'severe chest pa', 85, 60, 130, 102, 88, 32, 'Pain', '[\"Chest Pain\", \"Shortness of Breath\", \"Confusion/Disorientation\", \"Trauma\"]', '[\"Blunt Force Trauma\"]', '[\"Diabetes\", \"Heart Disease\"]', 'CRITICAL', 99.5, 6, NULL, 8, 'WAITING', '[]', '[]', '2026-03-19 14:16:48'),
(61, 'Vellaturi Srinivas Chowdary', 68, 'male', '09880040441', 'Houseno:65, 3rd Cross Street,\nSantro city, chembarampakkam', 'srinivasvsdfellaturi61@gmail.com', 'Severe chest pain', 85, 60, 130, 102, 88, 32, 'painful', '[\"chest-pain\", \"sob\", \"confusion\", \"trauma\"]', '[\"Blunt Force Trauma\"]', '[\"Diabetes\", \"Heart Disease\"]', 'CRITICAL', 99.5, 5, NULL, 5, 'WAITING', '[]', '[\"pencillin\"]', '2026-03-19 14:46:53'),
(62, 'Vellaturi Srinivas Chowdary', 23, 'Male', '1234567890', 'm', 'srinivasvechjllaturi611773975295857@gmail.com', 'k', 120, 80, 99, 36, 99, 22, 'Alert', '[]', '[]', '[]', 'CRITICAL', 89.5, 5, 4, 5, 'IN_TREATMENT', '[]', '[]', '2026-03-20 08:24:58'),
(63, 'Vellaturi Srinivas Chowdary', 23, 'Male', '5569984233', '', 'srinivasvellbnaturi611773975920740@gmail.com', 'vb', 0, 0, 0, 0, 0, 0, 'Alert', '[]', '[]', '[]', 'CRITICAL', 89.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-20 08:35:23'),
(64, 'Vellaturi Srinivas Chowdary', 23, 'Male', '5291015846', 'g', 'srinivasvvjellaturi611773976750743@gmail.com', 'k', 0, 0, 0, 0, 0, 0, 'Alert', '[]', '[]', '[]', 'CRITICAL', 89.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-20 08:49:13'),
(65, 'string', 0, 'string', 'string', 'string', 'user@example.com', 'string', 0, 0, 0, 0, 0, 0, 'string', '[\"string\"]', '[\"string\"]', '[\"string\"]', 'CRITICAL', 90.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-20 09:13:14'),
(66, 'string', 0, 'male', '0123456789', 'string', 'user1234@example.com', 'mild fever', 120, 80, 68, 36.9, 99, 16, 'alert', '[\"fever\"]', '[\"\"]', '[\"\"]', 'NON-URGENT', 15.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-20 09:15:03'),
(71, 'srinibas', 23, 'Male', '1234567890', '', 'srinivasgvellaturi611773995661838@gmail.com', 'mild cough', 80, 120, 96, 36, 99, 22, 'Alert', '[\"Cough\"]', '[]', '[]', 'CRITICAL', 88, 5, 7, 5, 'IN_TREATMENT', '[]', '[]', '2026-03-20 14:04:24'),
(72, 'sathish', 23, 'Male', '1234567890', 'test', 'srinivasgvellaturi611773995942838@gmail.com', 'test', 170, 190, 150, 36, 120, 36, 'Pain', '[\"Chest Pain\", \"Cough\", \"Loss of Consciousness\"]', '[]', '[\"Diabetes\", \"Heart Disease\"]', 'CRITICAL', 94, 5, 17, 5, 'IN_TREATMENT', '[]', '[]', '2026-03-20 14:09:05'),
(73, 'Vellaturi Srinivas Chowdary', 41, 'Male', '9880040441', '', 'srinivaghsvellaturi611774110709917@gmail.com', 'fever', 80, 120, 96, 36, 99, 16, 'Alert', '[\"Fever\"]', '[]', '[]', 'CRITICAL', 90.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-21 22:01:54'),
(74, 'Vellaturi Srinivas Chowdary', 23, 'Male', '1234567890', '', 'srinivasvellturi611774110785635@gmail.com', 'fever', 120, 80, 68, 36, 99, 16, 'Alert', '[\"Fever\"]', '[]', '[]', 'NON-URGENT', 14.5, 5, NULL, 5, 'WAITING', '[]', '[]', '2026-03-21 22:03:09');

-- --------------------------------------------------------

--
-- Table structure for table `patient_action_logs`
--

CREATE TABLE `patient_action_logs` (
  `id` int(11) NOT NULL,
  `patient_id` int(11) NOT NULL,
  `doctor_id` int(11) NOT NULL,
  `action_type` varchar(50) NOT NULL,
  `notes` text DEFAULT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `patient_action_logs`
--

INSERT INTO `patient_action_logs` (`id`, `patient_id`, `doctor_id`, `action_type`, `notes`, `created_at`) VALUES
(1, 1, 4, 'MEDICATION', 'Paracetamol 500mg', '2026-02-26 22:15:30'),
(2, 4, 4, 'MEDICATION', 'Paracetamol 500mg', '2026-02-26 22:16:25'),
(3, 4, 4, 'MEDICATION', 'cc', '2026-02-27 19:42:00'),
(4, 4, 4, 'TEST', 'CTL', '2026-02-27 19:42:12'),
(5, 14, 7, 'DISCHARGE', NULL, '2026-02-28 13:46:28'),
(6, 7, 7, 'DISCHARGE', NULL, '2026-02-28 13:46:35'),
(7, 3, 4, 'MEDICATION', 'zbsj', '2026-02-28 14:13:07'),
(8, 15, 7, 'MEDICATION', 'gh', '2026-03-02 08:26:30'),
(9, 3, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-09 18:38:27'),
(10, 3, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-09 18:39:46'),
(11, 3, 4, 'MEDICATION', 'abcd', '2026-03-09 18:39:51'),
(12, 22, 7, 'BEGIN_ASSESSMENT', NULL, '2026-03-09 18:40:44'),
(13, 3, 4, 'TEST', 'asdf', '2026-03-09 19:09:19'),
(14, 28, 7, 'DISCHARGE', NULL, '2026-03-09 20:56:12'),
(15, 3, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-11 13:49:35'),
(16, 3, 4, 'DISCHARGE', NULL, '2026-03-13 11:16:36'),
(17, 4, 4, 'MEDICATION', 'paracetamol ', '2026-03-20 14:22:19'),
(18, 4, 4, 'TEST', 'Blood test ', '2026-03-20 14:22:27'),
(21, 36, 4, 'DISCHARGE', NULL, '2026-03-20 21:43:05'),
(22, 40, 4, 'DISCHARGE', NULL, '2026-03-20 21:43:10'),
(23, 4, 4, 'MEDICATION', 'paracetamol \ndolo 650', '2026-03-21 19:49:46'),
(24, 4, 4, 'TEST', 'MRI', '2026-03-21 19:49:56'),
(25, 4, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-21 21:04:30'),
(26, 62, 4, 'MEDICATION', 'sh', '2026-03-22 14:40:49'),
(27, 62, 4, 'TEST', 'sh', '2026-03-22 14:40:52'),
(28, 4, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-22 14:50:47'),
(29, 4, 4, 'MEDICATION', 'qw', '2026-03-22 14:51:52'),
(30, 4, 4, 'TEST', 'qwe', '2026-03-22 14:51:58'),
(31, 4, 4, 'MEDICATION', 'ab', '2026-03-23 10:57:22'),
(32, 4, 4, 'TEST', 'bs', '2026-03-23 10:57:25'),
(33, 4, 4, 'MEDICATION', 'cl', '2026-03-23 12:15:30'),
(34, 4, 4, 'TEST', 'do', '2026-03-23 12:15:34'),
(35, 4, 4, 'BEGIN_ASSESSMENT', NULL, '2026-03-23 12:49:46'),
(36, 4, 4, 'MEDICATION', 'asd', '2026-03-23 12:49:55'),
(37, 4, 4, 'TEST', 'asd', '2026-03-23 12:50:01'),
(38, 11, 4, 'DISCHARGE', NULL, '2026-03-23 12:56:18');

-- --------------------------------------------------------

--
-- Table structure for table `patient_vitals`
--

CREATE TABLE `patient_vitals` (
  `id` int(11) NOT NULL,
  `patient_id` int(11) NOT NULL,
  `systolic` int(11) DEFAULT NULL,
  `diastolic` int(11) DEFAULT NULL,
  `heart_rate` int(11) DEFAULT NULL,
  `temperature` float DEFAULT NULL,
  `spo2` int(11) DEFAULT NULL,
  `respiratory_rate` int(11) DEFAULT NULL,
  `recorded_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `patient_vitals`
--

INSERT INTO `patient_vitals` (`id`, `patient_id`, `systolic`, `diastolic`, `heart_rate`, `temperature`, `spo2`, `respiratory_rate`, `recorded_at`) VALUES
(1, 1, 0, 0, 0, 0, 0, 0, '2026-02-26 21:53:42'),
(2, 1, 0, 0, 0, 0, 0, 0, '2026-02-26 21:54:14'),
(3, 1, 1, 0, 0, 0, 0, 0, '2026-02-26 21:54:42'),
(4, 1, 0, 0, 0, 0, 0, 0, '2026-02-26 22:18:43'),
(5, 4, 0, 0, 0, 0, 0, 0, '2026-02-27 19:42:48'),
(6, 3, 0, 0, 0, 0, 0, 0, '2026-02-27 19:52:08'),
(7, 4, 0, 0, 0, 0, 0, 0, '2026-02-27 22:35:50'),
(8, 5, 99, 99, 99, 99, 99, 99, '2026-02-28 13:33:14'),
(9, 3, 35, 32, 56, 36, 92, 22, '2026-02-28 14:12:03'),
(10, 4, 25, 33, 36, 36, 92, 23, '2026-03-02 08:50:46'),
(11, 3, 35, 25, 56, 86, 32, 55, '2026-03-02 10:47:20'),
(12, 3, 36, 25, 86, 80, 35, 66, '2026-03-02 10:52:10'),
(13, 3, 0, 0, 0, 0, 0, 0, '2026-03-02 10:59:13'),
(14, 3, 10, 10, 10, 10, 10, 10, '2026-03-09 17:56:37'),
(15, 3, 10, 10, 10, 10, 10, 10, '2026-03-09 18:16:35'),
(16, 3, 10, 10, 10, 10, 10, 10, '2026-03-09 18:26:41'),
(17, 22, 0, 35, 88, 99, 65, 55, '2026-03-09 18:41:34'),
(18, 3, 10, 10, 10, 10, 10, 10, '2026-03-12 13:30:57'),
(19, 24, 0, 0, 0, 0, 0, 0, '2026-03-20 12:18:00'),
(20, 4, 120, 150, 120, 36, 110, 22, '2026-03-20 14:12:42'),
(21, 4, 99, 99, 99, 36, 96, 22, '2026-03-20 21:18:56'),
(22, 4, 0, 0, 0, 0, 0, 0, '2026-03-21 19:48:02'),
(23, 62, 120, 80, 99, 36, 99, 22, '2026-03-22 14:41:38'),
(24, 4, 80, 50, 22, 32, 99, 20, '2026-03-22 14:53:40'),
(25, 4, 120, 80, 99, 36, 99, 22, '2026-03-23 10:56:47'),
(26, 4, 120, 80, 90, 36, 92, 22, '2026-03-23 12:16:59'),
(62, 4, 120, 80, 90, 36, 92, 22, '2026-03-23 12:50:35');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(255) DEFAULT NULL,
  `email` varchar(255) DEFAULT NULL,
  `role` varchar(50) DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `phone` varchar(50) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `license_number` varchar(100) DEFAULT NULL,
  `department` varchar(100) DEFAULT NULL,
  `joined_date` datetime DEFAULT current_timestamp(),
  `profile_photo` varchar(255) DEFAULT NULL,
  `hospital_id` int(11) NOT NULL,
  `status` varchar(20) DEFAULT 'ACTIVE',
  `is_approved` tinyint(1) DEFAULT 0,
  `latitude` float DEFAULT NULL,
  `longitude` float DEFAULT NULL,
  `device_token` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `email`, `role`, `password`, `phone`, `address`, `license_number`, `department`, `joined_date`, `profile_photo`, `hospital_id`, `status`, `is_approved`, `latitude`, `longitude`, `device_token`) VALUES
(2, 'Admin two', 'admin2@example.com', 'admin', 'admin123', '9876543211', '', NULL, NULL, '2026-02-25 07:30:25', NULL, 5, 'ACTIVE', 0, 13.0434, 80.0528, NULL),
(3, 'puskanth', 'puskanth@gmail.com', 'doctor', '12345678', '+919880040441', '', 'Jan', 'cc f', '2026-02-25 07:36:04', '/uploads/7fbea035-a2d9-4a48-bd4b-d3d1c5f7a4b9_temp_profile_image.jpg', 5, 'ACTIVE', 0, 13.0265, 80.0159, NULL),
(4, 'Vellaturi Srinivas Chowdary', 'srinivasvellaturi61@gmail.com', 'doctor', 's@1234567', '+919880040441', '', 'chn v', 'ycb', '2026-02-25 08:51:21', '/uploads/860ff750-2992-4231-87e2-9f9f8f80a424_temp_profile_image.jpg', 5, 'ACTIVE', 0, 13.0284, 80.0157, NULL),
(5, 'Ramesh', 'ramesh@gmail.com', 'paramedic', 'Ramesh@123', '123469798', '', 'xx', NULL, '2026-02-25 09:07:09', '/uploads/0ff0e904-83be-4bbd-9a3e-ad39e410faa0_IMG_20240830_105521313_BURST001~2 (1).jpg', 5, 'ACTIVE', 0, NULL, NULL, NULL),
(6, 'Dr. Arjun Rao', 'arjun.admin2@test.com', 'admin', 'Admin@123', '9876543211', NULL, 'ADM002', 'Administration', '2026-02-27 00:00:00', NULL, 6, 'ACTIVE', 0, NULL, NULL, NULL),
(7, 'Vellaturi Srinivas Chowdary', 'srinivasvellaturi6@gmail.com', 'doctor', 's@1234567', '9880040441', '', 'bdn', 'xbn', '2026-02-27 08:27:43', '/uploads/87169abb-e119-4e01-859a-5dbde78a570f_temp_profile_image.jpg', 6, 'ACTIVE', 0, 13.0283, 80.0159, NULL),
(8, 'Ramesh', 'ramesh1@gmail.com', 'paramedic', 'Ramesh@123', '1234567890', NULL, 'gh', NULL, '2026-02-27 08:29:29', NULL, 6, 'ACTIVE', 0, NULL, NULL, NULL),
(9, 'Vellaturi Srinivas Chowdary', 'srinivasvellaturi1@gmail.com', 'doctor', 's@123456', '9880040441', NULL, 'ad', 'swfw', '2026-03-09 03:25:12', NULL, 5, 'ACTIVE', 0, 13.028, 80.0158, NULL),
(10, 'Vellaturi Srinivas Chowdary', 'srinivasvellaturi@gmail.com', 'doctor', 's@1234567', '+919880040441', NULL, 'asdfg', 'swfw', '2026-03-09 11:27:17', NULL, 5, 'ACTIVE', 0, NULL, NULL, NULL),
(15, 'srinivas', 'srinivasvellaturi6231@gmail.com', 'doctor', 'S@123456', '1234567890', NULL, 'D052', 'Dental', '2026-03-20 07:52:56', NULL, 5, 'ACTIVE', 0, NULL, NULL, NULL),
(16, 'sathish', 'sathish1@gmail.com', 'doctor', 'Sa@123456', '1234567890', NULL, 'DM069', 'Dentist', '2026-03-20 07:55:24', NULL, 5, 'ACTIVE', 0, 13.0265, 80.016, NULL),
(17, 'TEST', 'test@gmail.com', 'doctor', 'User\"123', '0123456789', NULL, 'md123', 'cardiology', '2026-03-20 09:06:05', NULL, 5, 'BUSY', 0, NULL, NULL, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `doctor_actions`
--
ALTER TABLE `doctor_actions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `idx_doctor_actions_doctor` (`doctor_id`),
  ADD KEY `idx_doctor_actions_patient` (`patient_id`);

--
-- Indexes for table `doctor_patient_history`
--
ALTER TABLE `doctor_patient_history`
  ADD PRIMARY KEY (`id`),
  ADD KEY `doctor_id` (`doctor_id`),
  ADD KEY `patient_id` (`patient_id`);

--
-- Indexes for table `hospitals`
--
ALTER TABLE `hospitals`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `notifications`
--
ALTER TABLE `notifications`
  ADD PRIMARY KEY (`id`),
  ADD KEY `sender_id` (`sender_id`),
  ADD KEY `receiver_id` (`receiver_id`),
  ADD KEY `patient_id` (`patient_id`);

--
-- Indexes for table `patients`
--
ALTER TABLE `patients`
  ADD PRIMARY KEY (`id`),
  ADD KEY `hospital_id` (`hospital_id`),
  ADD KEY `assigned_doctor_id` (`assigned_doctor_id`),
  ADD KEY `paramedic_id` (`paramedic_id`);

--
-- Indexes for table `patient_action_logs`
--
ALTER TABLE `patient_action_logs`
  ADD PRIMARY KEY (`id`),
  ADD KEY `patient_id` (`patient_id`),
  ADD KEY `doctor_id` (`doctor_id`),
  ADD KEY `ix_patient_action_logs_id` (`id`);

--
-- Indexes for table `patient_vitals`
--
ALTER TABLE `patient_vitals`
  ADD PRIMARY KEY (`id`),
  ADD KEY `patient_id` (`patient_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `email` (`email`),
  ADD KEY `hospital_id` (`hospital_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `doctor_actions`
--
ALTER TABLE `doctor_actions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `doctor_patient_history`
--
ALTER TABLE `doctor_patient_history`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `hospitals`
--
ALTER TABLE `hospitals`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `notifications`
--
ALTER TABLE `notifications`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=125;

--
-- AUTO_INCREMENT for table `patients`
--
ALTER TABLE `patients`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=80;

--
-- AUTO_INCREMENT for table `patient_action_logs`
--
ALTER TABLE `patient_action_logs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=39;

--
-- AUTO_INCREMENT for table `patient_vitals`
--
ALTER TABLE `patient_vitals`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=63;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=21;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `doctor_actions`
--
ALTER TABLE `doctor_actions`
  ADD CONSTRAINT `doctor_actions_ibfk_1` FOREIGN KEY (`doctor_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `doctor_actions_ibfk_2` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`),
  ADD CONSTRAINT `fk_doctor` FOREIGN KEY (`doctor_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `fk_patient` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`);

--
-- Constraints for table `doctor_patient_history`
--
ALTER TABLE `doctor_patient_history`
  ADD CONSTRAINT `doctor_patient_history_ibfk_1` FOREIGN KEY (`doctor_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `doctor_patient_history_ibfk_2` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`);

--
-- Constraints for table `notifications`
--
ALTER TABLE `notifications`
  ADD CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`sender_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `notifications_ibfk_2` FOREIGN KEY (`receiver_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `notifications_ibfk_3` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`);

--
-- Constraints for table `patients`
--
ALTER TABLE `patients`
  ADD CONSTRAINT `patients_ibfk_1` FOREIGN KEY (`hospital_id`) REFERENCES `hospitals` (`id`),
  ADD CONSTRAINT `patients_ibfk_2` FOREIGN KEY (`assigned_doctor_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `patients_ibfk_3` FOREIGN KEY (`paramedic_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `patient_action_logs`
--
ALTER TABLE `patient_action_logs`
  ADD CONSTRAINT `patient_action_logs_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`),
  ADD CONSTRAINT `patient_action_logs_ibfk_2` FOREIGN KEY (`doctor_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `patient_vitals`
--
ALTER TABLE `patient_vitals`
  ADD CONSTRAINT `patient_vitals_ibfk_1` FOREIGN KEY (`patient_id`) REFERENCES `patients` (`id`);

--
-- Constraints for table `users`
--
ALTER TABLE `users`
  ADD CONSTRAINT `users_ibfk_1` FOREIGN KEY (`hospital_id`) REFERENCES `hospitals` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
