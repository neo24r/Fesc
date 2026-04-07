<?php
session_start();

// Verificar si el usuario es administrador
if (!isset($_SESSION['usuario']) || $_SESSION['usuario'] !== 'admin') {
    header('Location: index.php');
    exit();
}

// Conectar a la base de datos
$conn = new mysqli('localhost', 'root', '', 'profesc');
if ($conn->connect_error) {
    die("Error de conexión: " . $conn->connect_error);
}

// Procesar el formulario para añadir un profesor
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['agregar_profesor'])) {
    $nombre = $_POST['nombre'];
    $apellido = $_POST['apellido'];
    $materia = $_POST['materia'];
    $descripcion = $_POST['descripcion'];
    $foto = $_POST['foto'];

    $stmt = $conn->prepare("INSERT INTO profesores (nombre, apellido, materia, descripcion, foto) VALUES (?, ?, ?, ?, ?)");
    $stmt->bind_param("sssss", $nombre, $apellido, $materia, $descripcion, $foto);
    if ($stmt->execute()) {
        $mensaje = "Profesor añadido correctamente.";
    } else {
        $error = "Error al añadir el profesor: " . $stmt->error;
    }
    $stmt->close();
}

// Procesar la eliminación de un profesor
if (isset($_GET['eliminar'])) {
    $id = $_GET['eliminar'];
    $stmt = $conn->prepare("DELETE FROM profesores WHERE id = ?");
    $stmt->bind_param("i", $id);
    if ($stmt->execute()) {
        $mensaje = "Profesor eliminado correctamente.";
    } else {
        $error = "Error al eliminar el profesor: " . $stmt->error;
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
    <title>ProFesC - Gestionar Profesores</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Estilos personalizados -->
    <link rel="stylesheet" href="../css/estilos.css">
</head>
<body class="bg-light">
    <!-- Barra de navegación -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <div class="container">
            <a class="navbar-brand" href="admin.php">ProFesC</a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item">
                        <a class="nav-link" href="admin.php">Inicio</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="gestion_profesores.php">Profesores</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="gestion_alumnos.php">Alumnos</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="revisar_reportes.php">Reportes</a>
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
        <h1 class="text-center mb-4">Gestionar Profesores</h1>

        <!-- Mensajes de éxito o error -->
        <?php if (isset($mensaje)): ?>
            <div class="alert alert-success"><?php echo $mensaje; ?></div>
        <?php endif; ?>
        <?php if (isset($error)): ?>
            <div class="alert alert-danger"><?php echo $error; ?></div>
        <?php endif; ?>

        <!-- Formulario para añadir un profesor -->
        <div class="card shadow mb-4">
            <div class="card-body">
                <h5 class="card-title">Añadir Nuevo Profesor</h5>
                <form method="POST">
                    <div class="mb-3">
                        <label for="nombre" class="form-label">Nombre</label>
                        <input type="text" class="form-control" id="nombre" name="nombre" required>
                    </div>
                    <div class="mb-3">
                        <label for="apellido" class="form-label">Apellido</label>
                        <input type="text" class="form-control" id="apellido" name="apellido" required>
                    </div>
                    <div class="mb-3">
                        <label for="materia" class="form-label">Materia</label>
                        <input type="text" class="form-control" id="materia" name="materia" required>
                    </div>
                    <div class="mb-3">
                        <label for="descripcion" class="form-label">Descripción</label>
                        <textarea class="form-control" id="descripcion" name="descripcion" required></textarea>
                    </div>
                    <div class="mb-3">
                        <label for="foto" class="form-label">Foto (URL)</label>
                        <input type="text" class="form-control" id="foto" name="foto">
                    </div>
                    <button type="submit" name="agregar_profesor" class="btn btn-primary">Añadir Profesor</button>
                </form>
            </div>
        </div>

        <!-- Lista de profesores -->
        <div class="card shadow">
            <div class="card-body">
                <h5 class="card-title">Lista de Profesores</h5>
                <table class="table">
                    <thead>
                        <tr>
                            <th>Nombre</th>
                            <th>Apellido</th>
                            <th>Materia</th>
                            <th>Descripción</th>
                            <th>Foto</th>
                            <th>Acciones</th>
                        </tr>
                    </thead>
                    <tbody>
                        <?php foreach ($profesores as $profesor): ?>
                        <tr>
                            <td><?php echo $profesor['nombre']; ?></td>
                            <td><?php echo $profesor['apellido']; ?></td>
                            <td><?php echo $profesor['materia']; ?></td>
                            <td><?php echo $profesor['descripcion']; ?></td>
                            <td><img src="<?php echo $profesor['foto']; ?>" alt="Foto" width="50"></td>
                            <td>
                                <a href="editar_profesor.php?id=<?php echo $profesor['id']; ?>" class="btn btn-warning btn-sm">Editar</a>
                                <a href="gestion_profesores.php?eliminar=<?php echo $profesor['id']; ?>" class="btn btn-danger btn-sm" onclick="return confirm('¿Estás seguro de eliminar este profesor?')">Eliminar</a>
                            </td>
                        </tr>
                        <?php endforeach; ?>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>