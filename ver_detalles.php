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

// Obtener el ID del profesor desde la URL
$profesor_id = $_GET['id'] ?? null;

if (!$profesor_id) {
    header('Location: ver_perfiles.php');
    exit();
}

// Obtener los datos del profesor
$stmt = $conn->prepare("SELECT * FROM profesores WHERE id = ?");
$stmt->bind_param("i", $profesor_id);
$stmt->execute();
$result = $stmt->get_result();
$profesor = $result->fetch_assoc();
$stmt->close();

if (!$profesor) {
    header('Location: ver_perfiles.php');
    exit();
}

// Obtener las calificaciones y comentarios del profesor
$query = "
    SELECT c.calificacion, c.comentario, a.nombre AS alumno_nombre, a.apellido AS alumno_apellido
    FROM calificaciones c
    JOIN alumnos a ON c.alumno_id = a.id
    WHERE c.profesor_id = ?
    ORDER BY c.id DESC
";
$stmt = $conn->prepare($query);
$stmt->bind_param("i", $profesor_id);
$stmt->execute();
$result = $stmt->get_result();
$calificaciones = $result->fetch_all(MYSQLI_ASSOC);
$stmt->close();

$conn->close();
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ProFesC - Detalles del Profesor</title>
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
        <h1 class="text-center mb-4">Detalles del Profesor</h1>

        <!-- Información del profesor -->
        <div class="card shadow mb-4">
            <div class="card-body text-center">
                <img src="<?php echo $profesor['foto']; ?>" alt="Foto del profesor" class="img-fluid rounded-circle mb-3" style="width: 150px;">
                <h2 class="card-title"><?php echo $profesor['nombre'] . ' ' . $profesor['apellido']; ?></h2>
                <p class="card-text"><strong>Materia:</strong> <?php echo $profesor['materia']; ?></p>
                <p class="card-text"><?php echo $profesor['descripcion']; ?></p>
            </div>
        </div>

        <!-- Calificaciones y comentarios -->
        <div class="card shadow">
            <div class="card-body">
                <h3 class="card-title mb-4">Calificaciones y Comentarios</h3>
                <?php if (count($calificaciones) > 0): ?>
                    <?php foreach ($calificaciones as $calificacion): ?>
                        <div class="mb-3">
                            <p><strong><?php echo $calificacion['alumno_nombre'] . ' ' . $calificacion['alumno_apellido']; ?></strong></p>
                            <p>Calificación: <?php echo $calificacion['calificacion']; ?>/5</p>
                            <p>Comentario: <?php echo $calificacion['comentario']; ?></p>
                            <hr>
                        </div>
                    <?php endforeach; ?>
                <?php else: ?>
                    <p>No hay calificaciones o comentarios para este profesor.</p>
                <?php endif; ?>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>