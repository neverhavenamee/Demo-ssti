<?php
require_once __DIR__ . '/vendor/autoload.php';

use Twig\Loader\FilesystemLoader;
use Twig\Environment;

$loader = new FilesystemLoader(__DIR__ . '/templates');
$twig = new Environment($loader, [
    'autoescape' => false,
    'debug' => true
]);

$request_uri = strtok($_SERVER["REQUEST_URI"], '?');

if ($request_uri === '/preview') {
    $name = $_GET['name'] ?? 'Guest';

    $template_string = "<h2>Here is your preview:</h2><p>Hello, " . $name . "!</p>";

    $template = $twig->createTemplate($template_string);
    echo $template->render();

} else {
    echo $twig->render('index.html.twig');
}
