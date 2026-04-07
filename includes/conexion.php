<?php
$conn = new mysqli('localhost', 'root', '', 'profesc');

if ($conn->connect_error) {
    die("Error de conexión: " . $conn->connect_error);
}
?>