<?php

declare(strict_types=1);

// Exercise the deployed HTTP entry point from an expanded candidate archive.
$address = '127.0.0.1:18765';
$server = proc_open(
    [PHP_BINARY, '-S', $address, '-t', '/app/public', '/app/public/index.php'],
    [0 => ['file', '/dev/null', 'r'], 1 => ['file', '/tmp/server.stdout', 'a'], 2 => ['file', '/tmp/server.stderr', 'a']],
    $pipes,
    '/app'
);
if (!is_resource($server)) {
    throw new RuntimeException('Could not start packaged PHP runtime');
}
try {
    $ready = false;
    for ($attempt = 0; $attempt < 100; ++$attempt) {
        $socket = @stream_socket_client('tcp://'.$address, $errno, $errstr, 0.1);
        if (is_resource($socket)) {
            fclose($socket);
            $ready = true;
            break;
        }
        if (!proc_get_status($server)['running']) {
            break;
        }
        usleep(50000);
    }
    if (!$ready) {
        throw new RuntimeException('Packaged HTTP server did not start');
    }
    $cases = [
        ['/internal/health', 403, 'FORBIDDEN', 'Access is denied.'],
        ['/absent', 404, 'RESOURCE_NOT_FOUND', 'Resource not found.'],
        ['/__test/health', 404, 'RESOURCE_NOT_FOUND', 'Resource not found.'],
    ];
    foreach ($cases as $index => [$path, $expectedStatus, $code, $message]) {
        $id = sprintf('00000001-0000-4000-8000-%012d', $index + 1);
        $context = stream_context_create(['http' => [
            'header' => "Accept: application/json\r\nX-Correlation-Id: ".$id,
            'ignore_errors' => true, 'follow_location' => 0, 'timeout' => 10.0,
        ]]);
        $body = file_get_contents('http://'.$address.$path, false, $context);
        $headers = $http_response_header ?? [];
        if ($body === false || !preg_match('/^HTTP\/1\.[01] (\d{3})\b/', array_shift($headers) ?? '', $match)) {
            throw new RuntimeException('No HTTP result for '.$path);
        }
        $status = (int) $match[1];
        $fields = [];
        foreach ($headers as $line) {
            $parts = explode(':', $line, 2);
            if (count($parts) === 2) {
                $fields[strtolower($parts[0])][] = trim($parts[1]);
            }
        }
        $data = json_decode($body, true, flags: JSON_THROW_ON_ERROR);
        $expected = ['code' => $code, 'message' => $message, 'detail' => null,
            'correlation_id' => $id, 'retryable' => false];
        if ($status !== $expectedStatus || !is_array($data)
            || count($data) !== count($expected)
            || ($fields['x-correlation-id'] ?? []) !== [$id]
            || strtolower(explode(';', $fields['content-type'][0] ?? '')[0]) !== 'application/problem+json') {
            throw new RuntimeException('Packaged error boundary mismatch for '.$path.' (HTTP '.$status.')');
        }
        foreach ($expected as $key => $value) {
            if (!array_key_exists($key, $data) || $data[$key] !== $value) {
                throw new RuntimeException('Incorrect problem field for '.$path);
            }
        }
        echo json_encode(['path' => $path, 'status' => $status, 'code' => $code,
            'problem_contract' => 'PASS', 'body_sha256' => hash('sha256', $body)], JSON_THROW_ON_ERROR)."\n";
    }
} finally {
    proc_terminate($server);
    proc_close($server);
}
