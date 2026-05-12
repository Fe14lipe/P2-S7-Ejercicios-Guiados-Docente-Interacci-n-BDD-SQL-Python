USE SoundWave;
GO

-- =======================================================
-- PROCEDIMIENTOS ALMACENADOS PARA LA TABLA Discografica
-- =======================================================

-- Procedimiento para CREAR (Insertar)
CREATE OR ALTER PROCEDURE SP_InsertarDiscografica
    @nombre VARCHAR(100),
    @pais VARCHAR(50),
    @fechaFundacion DATE
AS
BEGIN
    INSERT INTO Discografica (nombre, pais, fechaFundacion)
    VALUES (@nombre, @pais, @fechaFundacion);
END;
GO

-- Procedimiento para LEER (Consultar todos)
CREATE OR ALTER PROCEDURE SP_ConsultarDiscograficas
AS
BEGIN
    SELECT discograficaId, nombre, pais, fechaFundacion
    FROM Discografica;
END;
GO

-- Procedimiento para ACTUALIZAR
CREATE OR ALTER PROCEDURE SP_ActualizarDiscografica
    @nombreActual VARCHAR(100),
    @nuevoNombre VARCHAR(100),
    @pais VARCHAR(50),
    @fechaFundacion DATE
AS
BEGIN
    UPDATE Discografica
    SET nombre = @nuevoNombre,
        pais = @pais,
        fechaFundacion = @fechaFundacion
    WHERE LOWER(nombre) = LOWER(@nombreActual);
END;
GO

-- Procedimiento para ELIMINAR
CREATE OR ALTER PROCEDURE SP_EliminarDiscografica
    @nombre VARCHAR(100)
AS
BEGIN
    DELETE FROM Discografica
    WHERE LOWER(nombre) = LOWER(@nombre);
END;
GO
