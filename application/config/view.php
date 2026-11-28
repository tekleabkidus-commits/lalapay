<?php

declare(strict_types=1);

// Laravel's response factory resolves the view service even for JSON exceptions.
return ['paths' => [], 'compiled' => storage_path('framework/views')];
