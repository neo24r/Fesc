<?php
session_start();

// Verificar si el usuario ya está logueado
if (isset($_SESSION['usuario'])) {
    if ($_SESSION['usuario'] === 'admin') {
        header('Location: admin.php');
    } else {
        header('Location: alumno.php');
    }
    exit();
}

// Procesar el formulario de inicio de sesión
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $usuario = $_POST['usuario'];
    $contrasena = $_POST['contrasena'];

    // Verificar credenciales del administrador
    if ($usuario === 'prueba' && $contrasena === '1234') {
        $_SESSION['usuario'] = 'admin';
        header('Location: admin.php');
        exit();
    }

    // Verificar credenciales de alumnos en la base de datos
    $conn = new mysqli('localhost', 'root', '', 'profesc');
    if ($conn->connect_error) {
        die("Error de conexión: " . $conn->connect_error);
    }

    $stmt = $conn->prepare("SELECT id, nombre, apellido FROM alumnos WHERE usuario = ? AND contrasena = ?");
    $stmt->bind_param("ss", $usuario, $contrasena);
    $stmt->execute();
    $result = $stmt->get_result();

    if ($result->num_rows > 0) {
        $row = $result->fetch_assoc();
        $_SESSION['usuario'] = $row['id'];
        $_SESSION['nombre'] = $row['nombre'] . ' ' . $row['apellido'];
        header('Location: alumno.php');
        exit();
    } else {
        $error = "Usuario o contraseña incorrectos.";
    }

    $stmt->close();
    $conn->close();
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ProFesC - Inicio de Sesión</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Estilos personalizados -->
    <link rel="stylesheet" href="css/estilos.css">
    <!-- Fuente de Google (opcional) -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
</head>
<body class="bg-light">
    <div class="container d-flex justify-content-center align-items-center vh-100">
        <div class="card shadow-lg p-4" style="width: 100%; max-width: 400px;">
            <!-- Logo y nombre de la página -->
            <div class="text-center mb-4">
                <img src="img/logo.png" alt="Logo ProFesC" class="mb-3" style="width: 80px;">
                <h1 class="h3 font-weight-bold">ProFesC</h1>
                <p class="text-muted">Califica y comenta a tus profesores</p>
            </div>

            <!-- Mensaje de error -->
            <?php if (isset($error)): ?>
                <div class="alert alert-danger"><?php echo $error; ?></div>
            <?php endif; ?>

            <!-- Formulario de inicio de sesión -->
            <form method="POST">
                <div class="mb-3">
                    <label for="usuario" class="form-label">Usuario</label>
                    <input type="text" class="form-control" id="usuario" name="usuario" required>
                </div>
                <div class="mb-3">
                    <label for="contrasena" class="form-label">Contraseña</label>
                    <input type="password" class="form-control" id="contrasena" name="contrasena" required>
                </div>
                <button type="submit" class="btn btn-primary w-100">Iniciar Sesión</button>
            </form>

            <!-- Enlace de registro (opcional) -->
            <div class="text-center mt-3">
                <p class="text-muted">¿No tienes una cuenta? <a href="#" class="text-primary">Regístrate</a></p>
            </div>
        </div>
    </div>
    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>