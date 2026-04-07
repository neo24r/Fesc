<?php
session_start();

// Verificar si el usuario es administrador
if (!isset($_SESSION['usuario']) || $_SESSION['usuario'] !== 'admin') {
    header('Location: index.php');
    exit();
}
?>
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ProFesC - Panel de Administrador</title>
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Bootstrap Icons -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
    <!-- Estilos personalizados -->
    <link rel="stylesheet" href="css/estilos.css">
    <!-- Fuente de Google -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    <style>
        /* Estilos para modo oscuro */
        body.dark-mode {
            background-color: #121212;
            color: #f8f9fa;
        }
        
        body.dark-mode .navbar-dark.bg-primary {
            background-color: #0d6efd !important;
        }
        
        body.dark-mode .card {
            background-color: #1e1e1e;
            color: #f8f9fa;
            border-color: #444;
        }
        
        body.dark-mode .card-title {
            color: #f8f9fa;
        }
        
        body.dark-mode .card-text {
            color: #adb5bd;
        }
        
        body.dark-mode .btn-primary {
            background-color: #0d6efd;
            border-color: #0d6efd;
        }
        
        /* Botón modo oscuro */
        #darkModeToggle {
            position: fixed;
            bottom: 20px;
            right: 20px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            background: #333;
            color: white;
            border: none;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            z-index: 1000;
            box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        }
        
        body.dark-mode #darkModeToggle {
            background: #f8f9fa;
            color: #333;
        }
    </style>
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
        <h1 class="text-center mb-4">Panel de Administrador</h1>
        <div class="row">
            <!-- Tarjeta para gestionar profesores -->
            <div class="col-md-4 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <h5 class="card-title">Gestionar Profesores</h5>
                        <p class="card-text">Añade, edita o elimina profesores.</p>
                        <a href="gestion_profesores.php" class="btn btn-primary">Ir a Profesores</a>
                    </div>
                </div>
            </div>

            <!-- Tarjeta para gestionar alumnos -->
            <div class="col-md-4 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <h5 class="card-title">Gestionar Alumnos</h5>
                        <p class="card-text">Administra la información de los alumnos.</p>
                        <a href="gestion_alumnos.php" class="btn btn-primary">Ir a Alumnos</a>
                    </div>
                </div>
            </div>

            <!-- Tarjeta para revisar reportes -->
            <div class="col-md-4 mb-4">
                <div class="card h-100 shadow">
                    <div class="card-body text-center">
                        <h5 class="card-title">Revisar Reportes</h5>
                        <p class="card-text">Revisa y gestiona los reportes enviados.</p>
                        <a href="revisar_reportes.php" class="btn btn-primary">Ir a Reportes</a>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <!-- Botón modo oscuro -->
    <button id="darkModeToggle">
        <i class="bi bi-moon-fill"></i>
    </button>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
    
    <script>
        // Función para aplicar modo oscuro
        function toggleDarkMode(enable) {
            document.body.classList.toggle('dark-mode', enable);
            const icon = document.querySelector('#darkModeToggle i');
            if (enable) {
                icon.classList.replace('bi-moon-fill', 'bi-sun-fill');
            } else {
                icon.classList.replace('bi-sun-fill', 'bi-moon-fill');
            }
        }
        
        // Cargar preferencia al iniciar
        const darkModeEnabled = localStorage.getItem('darkMode') === 'true';
        toggleDarkMode(darkModeEnabled);
        
        // Evento click del botón
        document.getElementById('darkModeToggle').addEventListener('click', function() {
            const newMode = !document.body.classList.contains('dark-mode');
            toggleDarkMode(newMode);
            localStorage.setItem('darkMode', newMode);
        });
    </script>
</body>
</html>