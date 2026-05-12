USE [Soundcraft]
GO
 
-- SP 1: Insertar un artista
CREATE PROCEDURE [dbo].[usp_InsertarArtista]
    @idArtista INT,
    @nombreArtisticoArtista NVARCHAR(30),
    @paisOrigenArtista NVARCHAR(25),
    @fechaRegistroArtista DATETIME,
    @estadoArtista NVARCHAR(25),
    @Discografia_idDiscografia INT
AS
BEGIN
    INSERT INTO Catalogo.Artista (
        idArtista,
        nombreArtisticoArtista,
        paisOrigenArtista,
        fechaRegistroArtista,
        estadoArtista,
        Discografia_idDiscografia
    )
    VALUES (
        @idArtista,
        @nombreArtisticoArtista,
        @paisOrigenArtista,
        @fechaRegistroArtista,
        @estadoArtista,
        @Discografia_idDiscografia
    );
    PRINT 'Artista insertado con exito.';
END
GO
 
-- SP 2: Consultar todos los artistas
CREATE PROCEDURE [dbo].[usp_ConsultarArtistas]
AS
BEGIN
    SELECT idArtista, nombreArtisticoArtista, paisOrigenArtista, fechaRegistroArtista,
        estadoArtista, Discografia_idDiscografia
    FROM Catalogo.Artista
    ORDER BY idArtista;
END
GO
 
-- SP 3: Actualizar pais de origen y estado de un artista
CREATE PROCEDURE [dbo].[usp_ActualizarArtista]
    @idArtista INT,
    @paisOrigenArtista NVARCHAR(25),
    @estadoArtista NVARCHAR(25)
AS
BEGIN
    UPDATE Catalogo.Artista
    SET paisOrigenArtista   = @paisOrigenArtista,
        estadoArtista       = @estadoArtista
    WHERE idArtista = @idArtista;
    PRINT 'Artista actualizado con exito.';
END
GO
 
-- SP 4: Eliminar un artista por ID
CREATE OR ALTER PROCEDURE [dbo].[usp_EliminarArtista]
    @idArtista INT
AS
BEGIN
    DELETE FROM Catalogo.Artista
    WHERE idArtista = @idArtista;
    PRINT 'Artista eliminado con exito.';
END
GO

GRANT EXECUTE ON [dbo].[usp_InsertarArtista]   TO [MateoCueva];
GRANT EXECUTE ON [dbo].[usp_ConsultarArtistas] TO [MateoCueva];
GRANT EXECUTE ON [dbo].[usp_ActualizarArtista] TO [MateoCueva];
GRANT EXECUTE ON [dbo].[usp_EliminarArtista]   TO [MateoCueva];

GRANT SELECT, INSERT, UPDATE, DELETE ON Catalogo.Artista TO [MateoCueva];
GO

SELECT * FROM Catalogo.Artista
