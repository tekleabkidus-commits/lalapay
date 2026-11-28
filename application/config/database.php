<?php

declare(strict_types=1);

return [
    'default' => 'app_rw',
    // E0.03/04 must supply a use-time connector and actual separate identities.
    'connections' => [],
    'migrations' => ['table' => 'migrations', 'update_date_on_publish' => true],
    'redis' => [],
];
