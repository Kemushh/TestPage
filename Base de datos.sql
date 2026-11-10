USE master;
GO

-- ==========================================
-- 0. REINICIO AUTOMATICO: ELIMINA LA BASE DE DATOS SI YA EXISTE
-- ==========================================
IF DB_ID('PlataformaStreamingDB') IS NOT NULL
BEGIN
    ALTER DATABASE PlataformaStreamingDB SET SINGLE_USER WITH ROLLBACK IMMEDIATE;
    DROP DATABASE PlataformaStreamingDB;
END
GO

CREATE DATABASE PlataformaStreamingDB;
GO

USE PlataformaStreamingDB;
GO

-- ==========================================
-- 1. CREACION DE TABLAS (UNA SOLA LLAVE PRIMARIA POR TABLA)
-- ==========================================

CREATE TABLE PlanesSuscripcion (
    PlanID INT IDENTITY(1,1) PRIMARY KEY,
    NombrePlan NVARCHAR(50) NOT NULL,
    PrecioMensual DECIMAL(6,2) NOT NULL,
    PantallasSimultaneas INT NOT NULL,
    CalidadVideo NVARCHAR(20) NOT NULL
);

CREATE TABLE Usuarios (
    UsuarioID INT IDENTITY(1,1) PRIMARY KEY,
    Nombre NVARCHAR(60) NOT NULL,
    Apellido NVARCHAR(60) NOT NULL,
    CorreoElectronico NVARCHAR(120) NOT NULL,
    ContrasenaHash NVARCHAR(255) NOT NULL,
    Pais NVARCHAR(50) NOT NULL,
    FechaRegistro DATE NOT NULL DEFAULT GETDATE(),
    Activo BIT NOT NULL DEFAULT 1,
    PlanID INT NOT NULL
);

CREATE TABLE Perfiles (
    PerfilID INT IDENTITY(1,1) PRIMARY KEY,
    UsuarioID INT NOT NULL,
    NombrePerfil NVARCHAR(50) NOT NULL,
    EsPerfilInfantil BIT NOT NULL DEFAULT 0,
    IdiomaPreferido NVARCHAR(30) NOT NULL DEFAULT 'Español'
);

CREATE TABLE Generos (
    GeneroID INT IDENTITY(1,1) PRIMARY KEY,
    NombreGenero NVARCHAR(50) NOT NULL,
    Descripcion NVARCHAR(200) NULL
);

CREATE TABLE Peliculas (
    PeliculaID INT IDENTITY(1,1) PRIMARY KEY,
    Titulo NVARCHAR(150) NOT NULL,
    Sinopsis NVARCHAR(500) NULL,
    AnioEstreno INT NOT NULL,
    DuracionMinutos INT NOT NULL,
    ClasificacionEdad NVARCHAR(10) NOT NULL,
    Director NVARCHAR(100) NOT NULL
);

CREATE TABLE Series (
    SerieID INT IDENTITY(1,1) PRIMARY KEY,
    Titulo NVARCHAR(150) NOT NULL,
    Sinopsis NVARCHAR(500) NULL,
    AnioInicio INT NOT NULL,
    AnioFin INT NULL,
    ClasificacionEdad NVARCHAR(10) NOT NULL,
    Creador NVARCHAR(100) NOT NULL
);

CREATE TABLE Episodios (
    EpisodioID INT IDENTITY(1,1) PRIMARY KEY,
    SerieID INT NOT NULL,
    NumeroTemporada INT NOT NULL,
    NumeroEpisodio INT NOT NULL,
    Titulo NVARCHAR(150) NOT NULL,
    DuracionMinutos INT NOT NULL,
    FechaEstreno DATE NOT NULL
);

CREATE TABLE PeliculasGeneros (
    PeliculaGeneroID INT IDENTITY(1,1) PRIMARY KEY,
    PeliculaID INT NOT NULL,
    GeneroID INT NOT NULL
);

CREATE TABLE SeriesGeneros (
    SerieGeneroID INT IDENTITY(1,1) PRIMARY KEY,
    SerieID INT NOT NULL,
    GeneroID INT NOT NULL
);

CREATE TABLE HistorialReproduccion (
    HistorialID INT IDENTITY(1,1) PRIMARY KEY,
    PerfilID INT NOT NULL,
    PeliculaID INT NULL,
    EpisodioID INT NULL,
    FechaVisualizacion DATETIME NOT NULL DEFAULT GETDATE(),
    MinutosVistos INT NOT NULL,
    Completado BIT NOT NULL DEFAULT 0,
    Dispositivo NVARCHAR(50) NOT NULL
);

CREATE TABLE Calificaciones (
    CalificacionID INT IDENTITY(1,1) PRIMARY KEY,
    PerfilID INT NOT NULL,
    PeliculaID INT NULL,
    SerieID INT NULL,
    Estrellas INT NOT NULL,
    Comentario NVARCHAR(300) NULL,
    FechaCalificacion DATE NOT NULL DEFAULT GETDATE()
);
GO

-- ==========================================
-- 2. RELACIONES ENTRE TABLAS (LLAVES FORANEAS)
-- ==========================================

ALTER TABLE Calificaciones
ADD CONSTRAINT FK_Calificaciones_Perfiles
FOREIGN KEY (PerfilID) REFERENCES Perfiles(PerfilID);

ALTER TABLE Calificaciones
ADD CONSTRAINT FK_Calificaciones_Peliculas
FOREIGN KEY (PeliculaID) REFERENCES Peliculas(PeliculaID);

ALTER TABLE Calificaciones
ADD CONSTRAINT FK_Calificaciones_Series
FOREIGN KEY (SerieID) REFERENCES Series(SerieID);
GO

-- ==========================================
-- 3. INSERCION DE DATOS REALES
-- ==========================================

-- 1. Planes de Suscripcion
INSERT INTO PlanesSuscripcion (NombrePlan, PrecioMensual, PantallasSimultaneas, CalidadVideo) VALUES
('Básico con Anuncios', 99.00, 1, 'HD'),
('Estándar', 199.00, 2, 'Full HD'),
('Premium', 299.00, 4, '4K UHD');

-- 2. Usuarios
INSERT INTO Usuarios (Nombre, Apellido, CorreoElectronico, ContrasenaHash, Pais, FechaRegistro, Activo, PlanID) VALUES
('Carlos', 'Mendoza', 'carlos.mendoza@correo.com', 'HASH_88912A', 'México', '2025-01-15', 1, 3),
('Elena', 'Rojas', 'elena.rojas@correo.com', 'HASH_77412B', 'México', '2025-03-22', 1, 2),
('David', 'Torres', 'david.torres@correo.com', 'HASH_99201C', 'España', '2025-06-10', 1, 1),
('Sofía', 'Herrera', 'sofia.h@correo.com', 'HASH_33109D', 'Colombia', '2025-08-05', 1, 3),
('Marco', 'Vargas', 'marco.v@correo.com', 'HASH_55821E', 'Argentina', '2025-11-19', 0, 2);

-- 3. Perfiles
INSERT INTO Perfiles (UsuarioID, NombrePerfil, EsPerfilInfantil, IdiomaPreferido) VALUES
(1, 'Carlos_Main', 0, 'Español'),
(1, 'Carlitos_Jr', 1, 'Español'),
(2, 'Elena', 0, 'English'),
(3, 'David', 0, 'Español'),
(4, 'Sofi', 0, 'Español'),
(4, 'Laura_Roomie', 0, 'Japanese'),
(5, 'Marco', 0, 'Español');

-- 4. Generos
INSERT INTO Generos (NombreGenero, Descripcion) VALUES
('Ciencia Ficción', 'Tecnología futurista, viajes espaciales y realidades alternativas'),
('Acción', 'Secuencias de alta energía, combates y operaciones tácticas'),
('Drama', 'Historias emocionales centradas en conflictos humanos profundos'),
('Terror', 'Suspenso, fenómenos paranormales y miedo psicológico'),
('Animación', 'Películas y series animadas en distintos estilos visuales'),
('Suspenso', 'Misterio, tensión constante y giros inesperados en la trama'),
('Comedia', 'Historias ligeras y satíricas diseñadas para hacer reír al público');

-- 5. Peliculas (Nombres originales en inglés y datos reales verificados)
INSERT INTO Peliculas (Titulo, Sinopsis, AnioEstreno, DuracionMinutos, ClasificacionEdad, Director) VALUES
('Interstellar', 'Un grupo de exploradores viaja a través de un agujero de gusano en el espacio para asegurar la supervivencia de la humanidad.', 2014, 169, 'PG-13', 'Christopher Nolan'),
('Zero Dark Thirty', 'Crónica de la década de búsqueda internacional para localizar al líder terrorista Osama bin Laden.', 2012, 157, 'R', 'Kathryn Bigelow'),
('Spirited Away', 'Una niña de diez años se adentra en un mundo misterioso gobernado por dioses, brujas y espíritus.', 2001, 125, 'PG', 'Hayao Miyazaki'),
('The Conjuring', 'Investigadores paranormales ayudan a una familia aterrorizada por una presencia oscura en su granja.', 2013, 112, 'R', 'James Wan'),
('Blade Runner 2049', 'Un joven blade runner descubre un secreto oculto que podría sumergir lo que queda de la sociedad en el caos.', 2017, 164, 'R', 'Denis Villeneuve'),
('Jojo Rabbit', 'Un niño alemán solitario descubre que su madre soltera esconde a una joven judía en su ático durante la Segunda Guerra Mundial.', 2019, 108, 'PG-13', 'Taika Waititi');

-- 6. Series (Nombres originales en inglés y datos reales verificados)
INSERT INTO Series (Titulo, Sinopsis, AnioInicio, AnioFin, ClasificacionEdad, Creador) VALUES
('Dark', 'La desaparición de dos niños en un pueblo alemán expone las relaciones fracturadas de cuatro familias y un misterio de viajes en el tiempo.', 2017, 2020, 'TV-MA', 'Baran bo Odar'),
('Silicon Valley', 'La historia de un grupo de programadores que intenta triunfar con una nueva empresa en el competitivo mundo de la tecnología.', 2014, 2019, 'TV-MA', 'Mike Judge'),
('House of the Dragon', 'Historia de la guerra civil interna de la Casa Targaryen doscientos años antes de la caída del Trono de Hierro.', 2022, NULL, 'TV-MA', 'Ryan Condal'),
('Arcane', 'En medio del conflicto entre las ciudades gemelas de Piltover y Zaun, dos hermanas luchan en bandos opuestos de una guerra tecnológica.', 2021, 2024, 'TV-14', 'Christian Linke');

-- 7. Episodios (Nombres originales en inglés, duraciones y fechas de estreno reales)
INSERT INTO Episodios (SerieID, NumeroTemporada, NumeroEpisodio, Titulo, DuracionMinutos, FechaEstreno) VALUES
-- Dark (Season 1)
(1, 1, 1, 'Secrets', 51, '2017-12-01'),
(1, 1, 2, 'Lies', 44, '2017-12-01'),
(1, 1, 3, 'Past and Present', 45, '2017-12-01'),
-- Silicon Valley (Season 1)
(2, 1, 1, 'Minimum Viable Product', 29, '2014-04-06'),
(2, 1, 2, 'The Cap Table', 28, '2014-04-13'),
-- House of the Dragon (Season 1)
(3, 1, 1, 'The Heirs of the Dragon', 66, '2022-08-21'),
(3, 1, 2, 'The Rogue Prince', 54, '2022-08-28'),
-- Arcane (Season 1)
(4, 1, 1, 'Welcome to the Playground', 43, '2021-11-06'),
(4, 1, 2, 'Some Mysteries Are Better Left Unsolved', 40, '2021-11-06');

-- 8. PeliculasGeneros
INSERT INTO PeliculasGeneros (PeliculaID, GeneroID) VALUES
(1, 1), (1, 3), -- Interstellar: Ciencia Ficción, Drama
(2, 2), (2, 6), -- Zero Dark Thirty: Acción, Suspenso
(3, 5),         -- Spirited Away: Animación
(4, 4), (4, 6), -- The Conjuring: Terror, Suspenso
(5, 1), (5, 2), -- Blade Runner 2049: Ciencia Ficción, Acción
(6, 7), (6, 3); -- Jojo Rabbit: Comedia, Drama

-- 9. SeriesGeneros
INSERT INTO SeriesGeneros (SerieID, GeneroID) VALUES
(1, 1), (1, 6), (1, 3), -- Dark: Ciencia Ficción, Suspenso, Drama
(2, 7),                 -- Silicon Valley: Comedia
(3, 2), (3, 3),         -- House of the Dragon: Acción, Drama
(4, 5), (4, 2);         -- Arcane: Animación, Acción

-- 10. HistorialReproduccion (Minutos ajustados a las duraciones reales)
INSERT INTO HistorialReproduccion (PerfilID, PeliculaID, EpisodioID, FechaVisualizacion, MinutosVistos, Completado, Dispositivo) VALUES
(1, 1, NULL, '2026-10-01 20:15:00', 169, 1, 'Smart TV'),
(1, NULL, 1, '2026-10-02 21:00:00', 51, 1, 'Smart TV'),
(1, NULL, 2, '2026-10-02 22:00:00', 25, 0, 'Smart TV'),
(2, 3, NULL, '2026-10-03 16:30:00', 125, 1, 'Tablet'),
(3, 5, NULL, '2026-10-05 19:45:00', 164, 1, 'PC'),
(4, NULL, 4, '2026-10-06 14:10:00', 29, 1, 'Mobile'),
(5, NULL, 6, '2026-10-07 23:00:00', 66, 1, 'Smart TV'),
(6, NULL, 8, '2026-10-08 18:00:00', 43, 1, 'PC'),
(6, NULL, 9, '2026-10-08 18:50:00', 40, 1, 'PC');

-- 11. Calificaciones
INSERT INTO Calificaciones (PerfilID, PeliculaID, SerieID, Estrellas, Comentario) VALUES
(1, 1, NULL, 5, 'Obra maestra de la ciencia ficción.'),
(1, NULL, 1, 5, 'Trama compleja, requiere mucha atención.'),
(3, 5, NULL, 4, 'Excelente fotografía y atmósfera cyberpunk.'),
(5, NULL, 3, 5, 'Increíble nivel de producción.'),
(6, NULL, 4, 5, 'Animación impecable y excelente historia.');
GO

-- ==========================================
-- 4. CONSULTAS DE VERIFICACION (CON JOINS)
-- ==========================================

-- Consulta A: Ver Usuarios y su Plan de Suscripcion
SELECT 
    u.UsuarioID,
    u.Nombre + ' ' + u.Apellido AS NombreCompleto,
    u.Pais,
    ps.NombrePlan,
    ps.PrecioMensual,
    ps.CalidadVideo
FROM Usuarios u
INNER JOIN PlanesSuscripcion ps ON u.PlanID = ps.PlanID;

-- Consulta B: Ver Peliculas con sus Generos
SELECT 
    p.Titulo AS Pelicula,
    g.NombreGenero AS Genero,
    p.AnioEstreno,
    p.DuracionMinutos,
    p.ClasificacionEdad,
    p.Director
FROM PeliculasGeneros pg
INNER JOIN Peliculas p ON pg.PeliculaID = p.PeliculaID
INNER JOIN Generos g ON pg.GeneroID = g.GeneroID
ORDER BY p.Titulo;

-- Consulta C: Historial de Reproduccion Completo (Peliculas + Episodios de Series)
SELECT 
    pf.NombrePerfil,
    COALESCE(p.Titulo, s.Titulo + ' - S' + CAST(e.NumeroTemporada AS NVARCHAR) + 'E' + CAST(e.NumeroEpisodio AS NVARCHAR) + ': ' + e.Titulo) AS ContenidoVisto,
    hr.MinutosVistos,
    hr.Completado,
    hr.Dispositivo,
    hr.FechaVisualizacion
FROM HistorialReproduccion hr
INNER JOIN Perfiles pf ON hr.PerfilID = pf.PerfilID
LEFT JOIN Peliculas p ON hr.PeliculaID = p.PeliculaID
LEFT JOIN Episodios e ON hr.EpisodioID = e.EpisodioID
LEFT JOIN Series s ON e.SerieID = s.SerieID;
GO