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

// Obtener el nombre del alumno
$alumno_id = $_SESSION['usuario'];
$stmt = $conn->prepare("SELECT nombre, apellido FROM alumnos WHERE id = ?");
$stmt->bind_param("i", $alumno_id);
$stmt->execute();
$result = $stmt->get_result();
$alumno = $result->fetch_assoc();
$stmt->close();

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
    <title>ProFesC - Panel del Alumno</title>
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
        <h1 class="text-center mb-4">Bienvenido, <?php echo $alumno['nombre'] . ' ' . $alumno['apellido']; ?></h1>

        <!-- Tarjetas de acceso rápido -->
        <div class="row">
            <div class="col-md-6 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <h5 class="card-title">Calificar y Comentar</h5>
                        <p class="card-text">Califica y deja comentarios sobre tus profesores.</p>
                        <a href="calificar_comentar.php" class="btn btn-primary">Ir a Calificar</a>
                    </div>
                </div>
            </div>
            <div class="col-md-6 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <h5 class="card-title">Ver Perfiles</h5>
                        <p class="card-text">Consulta los perfiles de los profesores.</p>
                        <a href="ver_perfiles.php" class="btn btn-primary">Ir a Perfiles</a>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>