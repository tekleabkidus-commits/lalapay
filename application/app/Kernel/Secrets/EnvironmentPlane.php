<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

enum EnvironmentPlane: string
{
    case Local = 'local';
    case Ci = 'ci';
    case Staging = 'staging';
    case Production = 'production';
}

