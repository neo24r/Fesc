<?php
session_start();

// Verificar si el usuario es un alumno
if (!isset($_SESSION['usuario']) || $_SESSION['usuario'] === 'admin') {
    header('Location: index.php');
    exit();
}

// Conectar a la base de datos
$conn = new mysqli('localhost', 'root', '', 'profesc');
if ($conn->connect_error) {
    die("Error de conexión: " . $conn->connect_error);
}

// Obtener el ID del alumno
$alumno_id = $_SESSION['usuario'];

// Procesar el formulario de calificación y comentario
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $profesor_id = $_POST['profesor_id'];
    $calificacion = $_POST['calificacion'];
    $comentario = $_POST['comentario'];

    // Insertar la calificación y el comentario en la base de datos
    $stmt = $conn->prepare("INSERT INTO calificaciones (alumno_id, profesor_id, calificacion, comentario) VALUES (?, ?, ?, ?)");
    $stmt->bind_param("iiis", $alumno_id, $profesor_id, $calificacion, $comentario);
    if ($stmt->execute()) {
        $mensaje = "Calificación y comentario enviados correctamente.";
    } else {
        $error = "Error al enviar la calificación y el comentario: " . $stmt->error;
    }
    $stmt->close();
}

// Obtener la lista de profesores
$result = $conn->query("SELECT * FROM profesores");
$profesores = $result->fetch_all(MYSQLI_ASSOC);
$conn->close();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ProFesC - Calificar y Comentar</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Estilos personalizados -->
    <link rel="stylesheet" href="../css/estilos.css">
</head>
<body class="bg-light">
    <!-- Barra de navegación -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <div class="container">
            <a class="navbar-brand" href="alumno.php">ProFesC</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item">
                        <a class="nav-link" href="alumno.php">Inicio</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="calificar_comentar.php">Calificar y Comentar</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="ver_perfiles.php">Ver Perfiles</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="logout.php">Cerrar Sesión</a>
                    </li>
                </ul>
            </div>
        </div>
    </nav>

    <!-- Contenido principal -->
    <div class="container mt-5">
        <h1 class="text-center mb-4">Calificar y Comentar</h1>

        <!-- Mensajes de éxito o error -->
        <?php if (isset($mensaje)): ?>
            <div class="alert alert-success"><?php echo $mensaje; ?></div>
        <?php endif; ?>
        <?php if (isset($error)): ?>
            <div class="alert alert-danger"><?php echo $error; ?></div>
        <?php endif; ?>

        <!-- Formulario para calificar y comentar -->
        <div class="card shadow">
            <div class="card-body">
                <form method="POST">
                    <div class="mb-3">
                        <label for="profesor_id" class="form-label">Seleccionar Profesor</label>
                        <select class="form-select" id="profesor_id" name="profesor_id" required>
                            <?php foreach ($profesores as $profesor): ?>
                            <option value="<?php echo $profesor['id']; ?>"><?php echo $profesor['nombre'] . ' ' . $profesor['apellido']; ?></option>
                            <?php endforeach; ?>
                        </select>
                    </div>
                    <div class="mb-3">
                        <label for="calificacion" class="form-label">Calificación (1-5)</label>
                        <input type="number" class="form-control" id="calificacion" name="calificacion" min="1" max="5" required>
                    </div>
                    <div class="mb-3">
                        <label for="comentario" class="form-label">Comentario</label>
                        <textarea class="form-control" id="comentario" name="comentario" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Enviar</button>
                </form>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>