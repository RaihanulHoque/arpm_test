<?php

$data = json_decode(file_get_contents('php://stdin'), true);
$file = $data['tool_input']['file_path'] ?? null;

if (! $file) {
    exit(0);
}

$normalized = str_replace('\\', '/', $file);

if (preg_match('#/app/.*\.php$#i', $normalized) && is_file($file)) {
    passthru('python tools/generate_docs.py');
}
