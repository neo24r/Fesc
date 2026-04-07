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
    <title>ProFesC - Ver Perfiles de Profesores</title>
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
        <h1 class="text-center mb-4">Perfiles de Profesores</h1>

        <!-- Lista de profesores -->
        <div class="row">
            <?php foreach ($profesores as $profesor): ?>
            <div class="col-md-4 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <img src="<?php echo $profesor['foto']; ?>" alt="Foto del profesor" class="img-fluid rounded-circle mb-3" style="width: 100px;">
                        <h5 class="card-title"><?php echo $profesor['nombre'] . ' ' . $profesor['apellido']; ?></h5>
                        <p class="card-text"><strong>Materia:</strong> <?php echo $profesor['materia']; ?></p>
                        <p class="card-text"><?php echo $profesor['descripcion']; ?></p>
                        <a href="ver_detalles.php?id=<?php echo $profesor['id']; ?>" class="btn btn-primary">Ver Detalles</a>
                    </div>
                </div>
            </div>
            <?php endforeach; ?>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>