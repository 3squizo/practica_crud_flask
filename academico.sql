-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 29-11-2026 a las 16:11:10
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `academico`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `carreras`
--

CREATE TABLE `carreras` (
  `id` int(11) NOT NULL,
  `nombre` varchar(100) NOT NULL,
  `descripcion` varchar(250) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `carreras`
--

INSERT INTO `carreras` (`id`, `nombre`, `descripcion`) VALUES
(2, 'Estadistica', 'De la facultad de ciencias puras y naturales'),
(9, 'Informática', 'Carrera de la Facultad de Ciencias Puras y Naturales, UMSA'),
(10, 'Matemática', 'Carrera de la Facultad de Ciencias Puras y Naturales, UMSA');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `estudiantes`
--

CREATE TABLE `estudiantes` (
  `id` int(11) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `apellido` varchar(80) NOT NULL,
  `correo` varchar(120) NOT NULL,
  `carrera_Id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `estudiantes`
--

INSERT INTO `estudiantes` (`id`, `nombre`, `apellido`, `correo`, `carrera_Id`) VALUES
(1, 'Juan', 'Marcos', 'estudianteJuan@example.com', 2),
(2, 'Luis', 'Mamani', 'luis.mamani@umsa.bo', 9),
(3, 'Ana', 'Quispe', 'ana.quispe@umsa.bo', 9),
(4, 'Carlos', 'Choque', 'carlos.choque@umsa.bo', 9),
(5, 'María', 'Condori', 'maria.condori@umsa.bo', 9),
(6, 'Jorge', 'Flores', 'jorge.flores@umsa.bo', 9),
(7, 'Daniela', 'Huanca', 'daniela.huanca@umsa.bo', 9),
(8, 'Marco', 'Limachi', 'marco.limachi@umsa.bo', 9),
(9, 'Paola', 'Ticona', 'paola.ticona@umsa.bo', 10),
(10, 'Rodrigo', 'Apaza', 'rodrigo.apaza@umsa.bo', 10),
(11, 'Gabriela', 'Gutiérrez', 'gabriela.gutierrez@umsa.bo', 10),
(12, 'Fernando', 'Rojas', 'fernando.rojas@umsa.bo', 10),
(13, 'Lucía', 'Vargas', 'lucia.vargas@umsa.bo', 10),
(14, 'Diego', 'Aliaga', 'diego.aliaga@umsa.bo', 2),
(15, 'Valeria', 'Copa', 'valeria.copa@umsa.bo', 2),
(16, 'Andrés', 'Villca', 'andres.villca@umsa.bo', 2);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `carreras`
--
ALTER TABLE `carreras`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `nombre` (`nombre`);

--
-- Indices de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `correo` (`correo`),
  ADD KEY `carrera_Id` (`carrera_Id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `carreras`
--
ALTER TABLE `carreras`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `estudiantes`
--
ALTER TABLE `estudiantes`
  ADD CONSTRAINT `estudiantes_ibfk_1` FOREIGN KEY (`carrera_Id`) REFERENCES `carreras` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
